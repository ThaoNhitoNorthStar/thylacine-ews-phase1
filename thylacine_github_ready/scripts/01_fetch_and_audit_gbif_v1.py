from pathlib import Path
import requests
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent if "__file__" in globals() else Path.cwd()
raw_dir = base_dir / "data" / "raw"
interim_dir = base_dir / "data" / "interim"
raw_dir.mkdir(parents=True, exist_ok=True)
interim_dir.mkdir(parents=True, exist_ok=True)

with requests.Session() as session:
    match_res = session.get(
        "https://api.gbif.org/v1/species/match",
        params={"name": "Thylacinus cynocephalus"},
        timeout=30,
    ).json()
    taxon_key = match_res["usageKey"]
    print(f"Taxon key: {taxon_key} | Name: {match_res.get('scientificName')}")

    records = []
    offset = 0
    limit = 300
    while True:
        res = session.get(
            "https://api.gbif.org/v1/occurrence/search",
            params={"taxonKey": taxon_key, "limit": limit, "offset": offset},
            timeout=30,
        ).json()
        batch = res.get("results", [])
        records.extend(batch)
        if res.get("endOfRecords", True) or not batch:
            break
        offset += limit

df_raw = pd.DataFrame(records)
raw_file = raw_dir / "gbif_thylacinus_occurrences_raw_v1.csv"
df_raw.to_csv(raw_file, index=False)
print(f"Total raw rows: {len(df_raw)} | Saved: {raw_file.name}")

cols = [
    "gbifID", "scientificName", "year", "eventDate",
    "decimalLatitude", "decimalLongitude", "countryCode",
    "stateProvince", "locality", "basisOfRecord", "institutionCode",
]
df = df_raw[[c for c in cols if c in df_raw.columns]].copy()
if "year" in df.columns:
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

df_geo = df.dropna(subset=["decimalLatitude", "decimalLongitude"]).copy()
in_tasmania = (
    df_geo["decimalLatitude"].between(-44.0, -39.5)
    & df_geo["decimalLongitude"].between(143.5, 149.0)
)
df_clean = df_geo[in_tasmania].copy()

interim_v1 = interim_dir / "gbif_thylacinus_tasmania_filtered_v1.csv"
df_clean.to_csv(interim_v1, index=False)
print(f"Inside Tasmania box: {len(df_clean)} | Saved: {interim_v1.name}")
