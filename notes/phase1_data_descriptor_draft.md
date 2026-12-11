# A Curated and Uncertainty-Stratified Historical Occurrence Dataset of the Thylacine (*Thylacinus cynocephalus*) in Tasmania for Early Warning Signal Modeling

## Abstract
Historical biodiversity archives are essential for reconstructing long-term population trajectories and evaluating early-warning signals (EWS) prior to extinction, yet they pose substantial data engineering challenges, including optical character recognition (OCR) noise, heterogeneous spatial-temporal precision, and record duplication across catalogs. Here, we present the Phase 1 curated occurrence dataset for the thylacine (*Thylacinus cynocephalus*) across Tasmania, synthesized from GBIF and the Tasmanian Thylacine Sighting Records Database (TTSRD) alongside clipped WorldClim v2.1 (`2.5m`) bioclimatic/elevation rasters and Tasmania ADM1 administrative boundaries. Starting from `1,239` unified seed records, deterministic normalization, uncertainty tiering, resolution flagging, quarantine isolation, and business-key collision auditing yield a `1,230`-record clean analysis dataset (`0` exact duplicates, `0` out-of-bounds coordinates or invalid years) structured for downstream construction of the spatio-temporal matrix $X_{s,t}$.

---

## 1. Data Sources & Spatial Context
* **Occurrence Archives:** Historical occurrence and sighting records were consolidated from GBIF and TTSRD into a unified seed table comprising `1,239` records across Tasmania.
* **Spatial & Environmental Layers:** WorldClim v2.1 (`2.5m`) bioclimatic and elevation rasters were clipped to the study extent and paired with Tasmania ADM1 administrative boundaries, with coordinate reference system (CRS) alignment and spatial boundary checks prior to modeling.

---

## 2. Data Curation, Uncertainty Stratification & Integrity Audit
* **Schema Normalization & 4-Attribute Extraction:** Noisy OCR fields and heterogeneous raw entries were standardized into four core analytical attributes: temporal expression (`attr_1_time`), locality and coordinates (`attr_2_locality_coord`), individual count (`attr_3_individual_count`), and source reliability or specimen/health status (`attr_4_health_disease_status`).
* **Uncertainty Tiering & Resolution Flags:** Records were stratified into `high_certainty` (`1,211`), `moderate_certainty` (`25`), and `ambiguous_quarantine` (`3`), and annotated with granular ambiguity indicators (`missing_month`, `missing_day`, `generic_locality`, `missing_coordinates`) alongside downstream resolution flags (`is_coarse_temporal`, `is_broad_spatial`).
* **Integrity & Business-Key Collision Audit:** Automated checks confirmed zero exact row duplicates, zero `record_id` collisions, zero coordinates outside `lat [-44.5, -39.0]` or `lon [143.5, 149.0]`, and zero years outside `[1750, 2026]`. An audit of `47` composite business-key collisions across `22` groups verified that all represent coarse temporal or regional resolutions (`coarse_or_broad_key`) rather than true duplicates, retaining them with explicit resolution flags while excluding `3` quarantined rows and `6` coordinate-missing rows from the default `1,230`-record analysis set.

---

## 3. Dataset Structure (`data/processed`)
* `phase1_clean_analysis_v1.csv`: Default analysis-ready table (`1,230` records) for downstream spatio-temporal matrix construction ($X_{s,t}$).
* `phase1_unified_all_flagged_v1.csv`: Full standardized table (`1,239` records) retaining all confidence tiers and ambiguity/resolution flags.
* `phase1_quarantine_records_v1.csv`: Isolated set of `3` highly ambiguous records excluded from default modeling.
* `phase1_business_key_duplicates_audit.csv`: Audit log documenting `47` business-key collision rows across `22` groups (`coarse_or_broad_key`).
* `phase1_integrity_report.md`: Summary verification report of row counts and integrity constraints.

---

## 4. Limitations & Readiness for Phase 2
* **Heterogeneous Precision & Sampling Bias:** Historical sightings and museum/archival records reflect uneven observer effort over time and space, alongside coarse dating (year-only or month-only entries) and broad regional place names. Rather than dropping coarse records by default or fabricating coordinates, Phase 1 preserves them with explicit indicators (`is_coarse_temporal`, `is_broad_spatial`) so downstream sensitivity analyses can compare all `1,230` records against stricter resolution subsets.
* **Quarantined & Coordinate-Missing Records:** Three high-ambiguity records (`ambiguous_quarantine`) and six records lacking coordinates are excluded from `phase1_clean_analysis_v1.csv` (`1,230` rows) but remain traceable in `phase1_unified_all_flagged_v1.csv` (`1,239` rows) and `phase1_quarantine_records_v1.csv`.
* **Readiness for Phase 2 & Reference Documentation:** Full column definitions, missingness rules, business-key audit details, and checksums are documented in `notes/phase1_data_documentation.md`. The curated tables and clipped spatial layers provide a verified baseline for Phase 2 spatial grid discretization ($s$), temporal step definition ($t$), spatio-temporal matrix assembly ($X_{s,t}$), and environmental covariate extraction.

---

## 5. Data Provenance & Reproducibility
* **Occurrence Sources (GBIF & TTSRD):** Historical occurrence and sighting records for *Thylacinus cynocephalus* in Tasmania were compiled from GBIF and the Tasmanian Thylacine Sighting Records Database (TTSRD). Initial ingestion, temporal resolution checks, and synthesis into the `1,239`-record unified seed table are documented in `notes/phase1_data_documentation.md` and supported by the repository scripts (`scripts/01_fetch_and_audit_gbif_v1.py`, `scripts/02_flag_temporal_gbif_v2.py`).
* **Environmental & Administrative Layers (WorldClim v2.1 & ADM1):** WorldClim v2.1 (`2.5m` resolution) bioclimatic and elevation archives were obtained from WorldClim and paired with Tasmania ADM1 administrative boundaries. Spatial clipping, coordinate reference system (CRS) verification, and boundary checks are handled via `scripts/03_fetch_climate_and_boundary_v1.py` and `scripts/04_spatial_crs_check_v1.py`.
* **Local Raw Archive Handling:** Large raw archive files (such as `data/raw/worldclim_v2.1_bio_2.5m_raw_v1.zip` and `data/raw/worldclim_v2.1_elev_2.5m_raw_v1.zip`) are kept locally under `data/raw/` and excluded from version control via `.gitignore`, while processed audit tables are provided in `data/processed/`.

---

## 6. Author Information, Licensing & File Checksums (SHA-256)
* **Author:** Nguyen Thi Thao Nhi
* **Affiliation:** Independent Researcher
* **Contact Email:** nguyenthi.thaonhi.dossier@gmail.com
* **Licensing & Usage Notes:** Curated tables and documentation are prepared for open academic sharing and reproducible research; underlying third-party records and environmental layers remain subject to their respective source terms (GBIF, TTSRD, WorldClim v2.1, and ADM1 boundary sources).
* **Processed Deliverable Checksums (SHA-256):**

| File (data/processed) | SHA-256 Checksum |
| :--- | :--- |
| `phase1_business_key_duplicates_audit.csv` | `3c3e6232e0be9d4b66c5a8f827552f85c21a28790212823a5f4faff798061162` |
| `phase1_clean_analysis_v1.csv` | `55b369f3878aaa83acd7154973f99c3b1b81d999be427e4cdce97b2bde37d947` |
| `phase1_integrity_report.md` | `5184a35e99f5360b2c2ca28c6eb1a69679470976637eabfd1c2ed0d569fc0622` |
| `phase1_quarantine_records_v1.csv` | `80ceff699ce4af2c072e7ddf8bef4e7bd10b422387f5d13cd384a1e60069a7e7` |
| `phase1_unified_all_flagged_v1.csv` | `de0ab92f2473c7fb6cded187a0daee0e71c3cc5454d289b4b7e42cc29cca11dc` |

