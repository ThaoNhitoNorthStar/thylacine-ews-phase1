# GBIF Occurrence Audit Summary (Session 03)

## 1. GBIF API Retrieval

| Step | Action | Output |
| :--- | :--- | :--- |
| Taxon lookup | Resolve taxonKey (2435474) for Thylacinus cynocephalus via GBIF species API | Taxon identifier and accepted name |
| Paginated fetch | Pull 592 occurrence records iteratively with offset and limit parameters | Unfiltered occurrence list in memory |
| Raw export | Write complete unedited table to disk without filtering | gbif_thylacinus_occurrences_raw_v1.csv |

## 2. Data Audit and Filtering

| Check / Filter | Rule Applied | Result |
| :--- | :--- | :--- |
| Completeness audit | Count rows with non-null year, valid coordinates, and countryCode values | 213 with year; 339 with coordinates; AU (456), NaN (127), ZZ (8), QA (1) |
| Coordinate filter | Drop records missing decimalLatitude or decimalLongitude | 339 georeferenced records retained |
| Tasmania box filter | Retain latitude in [-44.0, -39.5] and longitude in [143.5, 149.0] | 265 inside Tasmania box; 74 outside |
| Filtered export | Save Tasmania-bounded records and inspect raw year range (1599 to 2014) | gbif_thylacinus_tasmania_filtered_v1.csv |

## 3. Temporal Quality Flagging

| Flag Label | Condition Applied | Count & Purpose |
| :--- | :--- | :--- |
| post_1936_observation | year > 1936 and non-specimen observation | 152 — Separate disputed or late post-1936 sightings from baseline |
| missing_year | year is null or missing | 82 — Separate undated records from valid historical timelines |
| invalid_or_pre1800_date | year < 1800 (e.g., 1599-12-31 default timestamps) | 15 — Isolate clearly invalid or pre-1800 entries |
| historical_1800_1936 | 1800 <= year <= 1936 | 12 — Retain historical baseline records prior to formal extinction |
| post_1936_preserved_specimen | year > 1936 and basisOfRecord == PRESERVED_SPECIMEN | 4 — Flag late museum specimens (e.g., QVMAG) for cross-verification |
