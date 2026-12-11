# Phase 1 Data Documentation & Summary — Thylacine EWS

## 1. Dataset Overview & Phase 1 Scope
Phase 1 of the **Thylacine Early Warning System (EWS)** standardizes, audits, and consolidates historical occurrence records of *Thylacinus cynocephalus* across Tasmania into an audit-ready dataset in `data/processed` for downstream construction of the spatio-temporal matrix $X_{s,t}$.

- **Total input records:** `1,239` records (`historical_unified_seed_v1.csv`).
- **Phase 1 clean analysis set (`phase1_clean_analysis_v1.csv`):** `1,230` records (`in_phase1_analysis_set == 1`), comprising `1,211` `high_certainty` records and `19` coordinate-bearing `moderate_certainty` records.
- **Quarantined records (`phase1_quarantine_records_v1.csv`):** `3` `ambiguous_quarantine` records (`record_id`: `1402`, `1403`, `1430`).
- **Excluded from default analysis set:** `9` records total (`3` `ambiguous_quarantine` records + `6` `moderate_certainty` records lacking coordinates under `No location given`).
- **Core integrity metrics:** `0` exact duplicate rows, `0` duplicate `record_id` values, `0` `high_certainty` rows missing core fields, `0` coordinates outside the broad Tasmania bounding box (`lat [-44.5, -39.0]`, `lon [143.5, 149.0]`), and `0` invalid years outside `[1750, 2026]`.

---

## 2. Data Provenance & Curation Pipeline
1. **Raw & Seed Integration (`data/raw` & `data/interim`):**
   - Synthesized occurrence records from GBIF (`gbif_thylacinus_occurrences_raw_v1.csv`) and the Tasmanian Thylacine Sighting Records Database (`ttsrd_open_v1.csv`), paired with clipped WorldClim v2.1 (`2.5m`) bioclimatic/elevation rasters and Tasmania ADM1 boundary geometry (`tasmania_boundary_adm1_v1.geojson`) into `historical_unified_seed_v1.csv`.
2. **OCR Cleaning, 4-Attribute Extraction & Confidence Tiering (Sessions 10–12):**
   - Normalized OCR artifacts and extracted four standardized attributes: temporal expression (`attr_1_time`), locality/coordinates (`attr_2_locality_coord`), individual count (`attr_3_individual_count`), and reliability/health status (`attr_4_health_disease_status`).
   - Assigned structured ambiguity flags (`ambiguity_flags`) and partitioned records into `high_certainty` (`1,211`), `moderate_certainty` (`25`), and `ambiguous_quarantine` (`3`).
3. **Clean Export, Resolution Flagging & Integrity Audit (Session 14):**
   - Typed and deterministically sorted numeric fields (`year_num`, `month_num`, `day_num`, `lat_num`, `lon_num`, `count_num`).
   - Added spatio-temporal resolution flags (`is_coarse_temporal`, `is_broad_spatial`), verified duplicate/bound constraints, and exported standardized tables to `data/processed`.

---

## 3. Data Dictionary (`data/processed`)

| Column / Field Group | Data Type | Description & Usage Rules |
|---|---|---|
| `record_id` | Identifier | Unique record identifier (`0` duplicates across all `1,239` records). |
| `attr_1_time` | String | Standardized temporal string (may include `??` for unknown month or day). |
| `year_num`, `month_num`, `day_num` | Numeric (nullable) | Parsed numeric year, month, and day for deterministic sorting and temporal binning. |
| `attr_2_locality_coord` | String | Normalized locality label and/or `(lat, lon)` coordinates (`Unknown locality` or `No location given` when absent). |
| `lat_num`, `lon_num` | Float (nullable) | Numeric decimal latitude and longitude; `NaN` when reliable coordinates are unavailable (no synthetic imputation). |
| `attr_3_individual_count` / `count_num` | String / Numeric | Reported individual count normalized to numeric `count_num` for aggregation. |
| `attr_4_health_disease_status` | String | Source reliability/specimen status code (`rel/status=...`, `rel/status=historical_1800_1936`, `rel/status=post_1936_preserved_specimen`; `0` direct disease keyword matches). |
| `confidence_tier_std` | Categorical String | Standardized tier: `high_certainty`, `moderate_certainty`, or `ambiguous_quarantine`. |
| `ambiguity_flags_std` | String | Pipe/comma-separated uncertainty indicators (`missing_month`, `missing_day`, `generic_locality`, `missing_locality`, `missing_coordinates`). |
| `in_phase1_analysis_set` | Integer (`0`/`1`) | `1` for the default Phase 1 analysis subset (`1,230` rows); `0` for quarantined or coordinate-missing records. |
| `is_coarse_temporal` | Integer (`0`/`1`) | `1` if year, month, or day is missing (`missing_year`, `missing_month`, `missing_day`). |
| `is_broad_spatial` | Integer (`0`/`1`) | `1` if locality is generic/missing or coordinates are absent. |

---

## 4. Missingness, Anomaly & Duplicate Handling
- **Tier-Based Missingness Policy:**
  - Records missing day/month or referencing broad regional labels (`Tasmania`, `North West`, `East`) with sufficient provenance are retained under `moderate_certainty` (`25` rows). The `19` coordinate-bearing records remain in `in_phase1_analysis_set == 1`, whereas `6` records labeled `No location given` are excluded (`in_phase1_analysis_set == 0`) to prevent arbitrary spatial assignment.
  - Records combining `Unknown locality`, missing coordinates, and coarse dates (`1402`, `1403`, `1430`) are isolated in `phase1_quarantine_records_v1.csv`.
- **Business-Key Collision Audit:**
  - Exact row duplicates (`0`) and `record_id` duplicates (`0`) are absent.
  - Evaluating a composite business key (`year_num`, `month_num`, `day_num`, `lat_num`, `lon_num`, `attr_2_locality_coord`, `count_num`) flags `47` rows across `22` collision groups. Audit inspection confirms all `22` groups represent `coarse_or_broad_key` matches (due to missing month/day or broad regional centroids with `count = 1`, often carrying distinct `rel/status` codes) rather than true duplicate entries. All `47` rows are retained in `phase1_clean_analysis_v1.csv` and documented in `phase1_business_key_duplicates_audit.csv`.

---

## 5. Limitations & Downstream Guidance ($X_{s,t}$ Matrix)
- **Heterogeneous Spatio-Temporal Resolution:** Historical observations vary from exact day-level coordinates to year-only or broad-region entries (`is_coarse_temporal == 1`, `is_broad_spatial == 1`). Grid cell size $s$ and time step $t$ (annual vs. monthly) should explicitly account for these resolution flags.
- **Historical Observation & Reporting Bias:** Record density reflects uneven historical search effort and varying reliability tiers (`rel/status=1` through `5`, including post-1936 sightings). Sensitivity analyses toggling `moderate_certainty` and `rel/status` thresholds are recommended when constructing $X_{s,t}$.
- **Absence of Direct Pathology Records:** All populated `attr_4_health_disease_status` values encode source reliability or specimen status rather than clinical disease symptoms; early-warning signals rely on spatio-temporal occurrence dynamics and environmental covariates.

---

## 6. Processed Deliverables (`data/processed`)
- `phase1_unified_all_flagged_v1.csv` — Complete standardized table (`1,239` rows) with confidence tiers, ambiguity flags, and resolution indicators.
- `phase1_clean_analysis_v1.csv` — Default analysis-ready table (`1,230` rows) for $X_{s,t}$ construction.
- `phase1_quarantine_records_v1.csv` — Isolated high-ambiguity records (`3` rows).
- `phase1_business_key_duplicates_audit.csv` — Full audit table of all `47` rows (`22` groups) sharing coarse business keys.
- `phase1_integrity_report.md` — Automated Session 14 integrity verification summary.
