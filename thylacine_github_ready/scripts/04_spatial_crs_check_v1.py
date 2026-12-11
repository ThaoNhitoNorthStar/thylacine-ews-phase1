from pathlib import Path
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt


def resolve_latest_artifact(prefix: str, suffix: str) -> Path:
    """Resolve the most recently modified file matching prefix and suffix."""
    candidates = sorted(
        list(Path(".").glob(f"{prefix}*{suffix}"))
        + list(Path("/content").glob(f"{prefix}*{suffix}")),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    if not candidates:
        raise FileNotFoundError(f"Missing required artifact matching '{prefix}*{suffix}'.")
    return candidates[0]


base_dir = Path(__file__).resolve().parent.parent if "__file__" in globals() else Path.cwd()
interim_dir = base_dir / "data" / "interim"
interim_dir.mkdir(parents=True, exist_ok=True)

gbif_path = resolve_latest_artifact("gbif_thylacinus_tasmania_flagged_v2", ".csv")
boundary_path = resolve_latest_artifact("tasmania_boundary_adm1_v1", ".geojson")

occurrences_df = pd.read_csv(gbif_path, low_memory=False).dropna(
    subset=["decimalLatitude", "decimalLongitude"]
).copy()

occurrences_gdf = gpd.GeoDataFrame(
    occurrences_df,
    geometry=gpd.points_from_xy(
        occurrences_df["decimalLongitude"], occurrences_df["decimalLatitude"]
    ),
    crs="EPSG:4326",
)

boundary_gdf = gpd.read_file(boundary_path)
if boundary_gdf.crs is None:
    boundary_gdf = boundary_gdf.set_crs("EPSG:4326")
elif str(boundary_gdf.crs) != "EPSG:4326":
    boundary_gdf = boundary_gdf.to_crs("EPSG:4326")

boundary_union = (
    boundary_gdf.geometry.union_all()
    if hasattr(boundary_gdf.geometry, "union_all")
    else boundary_gdf.unary_union
)

occurrences_gdf["within_boundary"] = occurrences_gdf.geometry.within(boundary_union)
print(
    f"CRS verified (EPSG:4326) | "
    f"Within boundary: {int(occurrences_gdf['within_boundary'].sum())} | "
    f"Outside boundary: {int((~occurrences_gdf['within_boundary']).sum())}"
)

if "temporal_flag" in occurrences_gdf.columns:
    print(
        occurrences_gdf.groupby(["temporal_flag", "within_boundary"])
        .size()
        .unstack(fill_value=0)
    )

fig, ax = plt.subplots(figsize=(7.5, 7.5))
boundary_gdf.plot(
    ax=ax,
    color="#f1f5f9",
    edgecolor="#334155",
    linewidth=1.2,
    label="Tasmania Spatial Domain",
)

for flag_label, group_gdf in occurrences_gdf.groupby("temporal_flag"):
    marker_style = "*" if flag_label == "historical_1800_1936" else "o"
    marker_size = 75 if flag_label == "historical_1800_1936" else 24
    group_gdf.plot(
        ax=ax,
        marker=marker_style,
        markersize=marker_size,
        alpha=0.85,
        label=f"{flag_label} (n={len(group_gdf)})",
    )

ax.set_title(
    "Spatial Alignment of Thylacinus cynocephalus Occurrences in Tasmania (EPSG:4326)"
)
ax.set_xlabel("Longitude (degrees east)")
ax.set_ylabel("Latitude (degrees north)")
ax.legend(loc="lower left", fontsize=8, frameon=True)
plt.tight_layout()
plt.savefig(interim_dir / "gbif_tasmania_spatial_overlay_v1.png", dpi=180)
plt.close(fig)
