from pathlib import Path
import numpy as np
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent if "__file__" in globals() else Path.cwd()
interim_dir = base_dir / "data" / "interim"
interim_v1 = interim_dir / "gbif_thylacinus_tasmania_filtered_v1.csv"

df = pd.read_csv(interim_v1, low_memory=False)
year_series = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
basis_series = df["basisOfRecord"].fillna("").astype(str).str.upper()

conditions = [
    year_series.isna(),
    year_series < 1800,
    year_series.between(1800, 1936, inclusive="both"),
    basis_series == "PRESERVED_SPECIMEN",
]
choices = [
    "missing_year",
    "invalid_or_pre1800_date",
    "historical_1800_1936",
    "post_1936_preserved_specimen",
]

df["temporal_flag"] = np.select(conditions, choices, default="post_1936_observation")
print("Temporal flag counts:", df["temporal_flag"].value_counts(dropna=False).to_dict())

interim_v2 = interim_dir / "gbif_thylacinus_tasmania_flagged_v2.csv"
df.to_csv(interim_v2, index=False)
print(f"Saved flagged file: {interim_v2.name}")
