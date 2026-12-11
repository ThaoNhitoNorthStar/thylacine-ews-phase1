import zipfile
from pathlib import Path
import requests
import pandas as pd
import geopandas as gpd
from shapely.geometry import box
import rasterio
from rasterio.mask import mask

base_dir = Path(__file__).resolve().parent.parent if "__file__" in globals() else Path.cwd()
raw_dir = base_dir / "data" / "raw"
interim_dir = base_dir / "data" / "interim"
raw_dir.mkdir(parents=True, exist_ok=True)
interim_dir.mkdir(parents=True, exist_ok=True)

headers = {"User-Agent": "Mozilla/5.0 (Research Project; Thylacine-EWS-Phase1)"}

boundary_file = interim_dir / "tasmania_boundary_adm1_v1.geojson"
if boundary_file.exists():
    tas_gdf = gpd.read_file(boundary_file).to_crs("EPSG:4326")
else:
    tas_bbox_gdf = gpd.GeoDataFrame(
        {"region_name": ["Tasmania_BBox"]},
        geometry=[box(143.5, -44.0, 149.0, -39.5)],
        crs="EPSG:4326",
    )
    tas_gdf = None
    try:
        meta_url = "https://www.geoboundaries.org/api/current/gbOpen/AUS/ADM1/"
        meta = requests.get(meta_url, headers=headers, timeout=30).json()
        gj_url = meta.get("gjDownloadURL") or meta.get("simplifiedGeometryGeoJSON")
        if gj_url:
            gdf_aus = gpd.read_file(gj_url)
            name_cols = [c for c in gdf_aus.columns if "name" in c.lower() or "shape" in c.lower()]
            for col in name_cols:
                sub = gdf_aus[gdf_aus[col].astype(str).str.contains("Tasmania", case=False, na=False)]
                if len(sub) > 0:
                    tas_gdf = sub.to_crs("EPSG:4326")[["geometry"]].copy()
                    tas_gdf["region_name"] = "Tasmania"
                    break
    except Exception as exc:
        print(f"Boundary API fallback triggered: {exc}")
    if tas_gdf is None or len(tas_gdf) == 0:
        tas_gdf = tas_bbox_gdf
    tas_gdf.to_file(boundary_file, driver="GeoJSON")

worldclim_sources = [
    {
        "dataset": "worldclim_2.1_bio_2.5m",
        "url": "https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_2.5m_bio.zip",
        "zip_path": raw_dir / "worldclim_v2.1_bio_2.5m_raw_v1.zip",
    },
    {
        "dataset": "worldclim_2.1_elev_2.5m",
        "url": "https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_2.5m_elev.zip",
        "zip_path": raw_dir / "worldclim_v2.1_elev_2.5m_raw_v1.zip",
    },
]

source_records = []
extract_root = interim_dir / "worldclim_2.5m_extracted"
extract_root.mkdir(parents=True, exist_ok=True)

with requests.Session() as session:
    session.headers.update(headers)
    for item in worldclim_sources:
        status = "downloaded"
        try:
            resp = session.get(item["url"], stream=True, timeout=180)
            resp.raise_for_status()
            with open(item["zip_path"], "wb") as f:
                for chunk in resp.iter_content(chunk_size=1024 * 256):
                    if chunk:
                        f.write(chunk)
            with zipfile.ZipFile(item["zip_path"], "r") as zf:
                zf.extractall(extract_root / item["dataset"])
            print(f"Downloaded and extracted: {item['dataset']}")
        except Exception as exc:
            status = f"failed: {exc}"
            print(f"Download issue for {item['dataset']}: {exc}")
        source_records.append({
            "source_id": item["dataset"],
            "provider": "WorldClim v2.1",
            "period_or_version": "1970-2000 climatology (v2.1, 2.5 arc-min)",
            "url": item["url"],
            "local_raw_file": str(item["zip_path"]),
            "status": status,
        })

clipped_dir = interim_dir / "tasmania_worldclim_2.5m_clipped"
clipped_dir.mkdir(parents=True, exist_ok=True)
geometries = [geom.__geo_interface__ for geom in tas_gdf.geometry]

tif_files = list(extract_root.rglob("*.tif"))
clipped_count = 0
for tif_path in tif_files:
    out_tif = clipped_dir / f"tas_{tif_path.name}"
    try:
        with rasterio.open(tif_path) as src:
            out_img, out_transform = mask(src, geometries, crop=True)
            out_meta = src.meta.copy()
            out_meta.update({
                "driver": "GTiff",
                "height": out_img.shape[1],
                "width": out_img.shape[2],
                "transform": out_transform,
            })
        with rasterio.open(out_tif, "w", **out_meta) as dst:
            dst.write(out_img)
        clipped_count += 1
    except Exception as exc:
        print(f"Clip failed for {tif_path.name}: {exc}")

print(f"Total GeoTIFFs found: {len(tif_files)} | Clipped to Tasmania: {clipped_count}")
pd.DataFrame(source_records).to_csv(interim_dir / "climate_spatial_sources_log_v1.csv", index=False)
