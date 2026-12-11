# Thylacine Early Warning System (EWS) — Phase 1: Historical Data Curation & Spatio-Temporal Audit

[![Phase](https://img.shields.io/badge/Phase-1_Completed-success)]()
[![Records](https://img.shields.io/badge/Clean_Analysis_Set-1,230_Records-blue)]()
[![Integrity](https://img.shields.io/badge/Exact_Duplicates-0-brightgreen)]()
[![Documentation](https://img.shields.io/badge/Docs-Audit_Ready-informational)](notes/phase1_data_documentation.md)

## Overview & Scientific Motivation

Detecting early-warning signals of population decline and local extinction from historical biodiversity archives presents a fundamental data engineering challenge: observations are sparse, unevenly sampled across decades, subject to OCR artifacts, and heterogeneous in spatio-temporal precision.

This repository contains the **Phase 1 data curation, uncertainty stratification, and integrity verification pipeline** for the **Thylacine (*Thylacinus cynocephalus*) Early Warning System (EWS)** across Tasmania. Rather than discarding uncertain records blindly or imputing synthetic coordinates, Phase 1 transforms raw multi-source historical occurrences into an audit-ready, resolution-flagged dataset (`data/processed`) designed for downstream construction of the spatio-temporal matrix $X_{s,t}$ and environmental covariate modeling.

---

## Core Technical Contributions (Phase 1)

* **Multi-Source Historical Synthesis:** Consolidated occurrence records from GBIF and the Tasmanian Thylacine Sighting Records Database (TTSRD) with clipped WorldClim v2.1 (`2.5m`) bioclimatic/elevation rasters and Tasmania ADM1 administrative boundaries into a unified seed dataset (`1,239` records).
* **Deterministic Schema Normalization & 4-Attribute Extraction:** Standardized noisy OCR strings and extracted four core analytical dimensions: temporal expression (`attr_1_time`), locality/coordinates (`attr_2_locality_coord`), individual count (`attr_3_individual_count`), and source reliability/specimen status (`attr_4_health_disease_status`).
* **Explicit Uncertainty Stratification:** Partitioned records into `high_certainty` (`1,211`), `moderate_certainty` (`25`), and `ambiguous_quarantine` (`3`), paired with granular ambiguity indicators (`missing_month`, `missing_day`, `generic_locality`, `missing_coordinates`) and downstream resolution flags (`is_coarse_temporal`, `is_broad_spatial`).
* **Rigorous Integrity & Collision Auditing:** Verified zero exact row duplicates, zero `record_id` collisions, zero out-of-bounds coordinates (`lat [-44.5, -39.0]`, `lon [143.5, 149.0]`), and zero invalid years (`[1750, 2026]`). Audited `47` composite business-key collisions across `22` groups, confirming all represent coarse temporal/regional resolutions (`coarse_or_broad_key`) rather than true duplicates, and retained them with explicit resolution flags.

---

## Data Pipeline & Audit Summary

| Processing Stage | Input / Scope | Output / Outcome | Key Quality Control |
| :--- | :--- | :--- | :--- |
| **1. Raw & Spatial Ingestion** | GBIF, TTSRD, WorldClim v2.1 (`2.5m`), Tasmania ADM1 | `historical_unified_seed_v1.csv` (`1,239` rows) | CRS alignment & bounding-box clipping |
| **2. OCR & 4-Attribute Extraction** | `1,239` raw seed records | `session12_batch_extracted_flagged.csv` | Pilot-validated extraction rules & ambiguity tagging |
| **3. Integrity Audit & Clean Export** | `1,239` flagged records | `phase1_clean_analysis_v1.csv` (`1,230` rows) | Quarantine isolation (`3` rows) & coordinate-missing exclusion (`6` rows) |
| **4. Documentation & Reproducibility** | Processed tables & audit logs | `notes/phase1_data_documentation.md` | SHA-256 checksums, data dictionary & session logs |

---

## Repository Structure

```text
thylacine-ews-phase1/
├── data/
│   ├── raw/                  # Immutable raw GBIF, TTSRD, and WorldClim source archives
│   ├── interim/              # Versioned session outputs (OCR, pilot audits, clipped rasters)
│   └── processed/            # Audit-ready Phase 1 deliverables for X_{s,t} construction
│       ├── phase1_clean_analysis_v1.csv               # Default analysis set (1,230 records)
│       ├── phase1_unified_all_flagged_v1.csv          # Full standardized dataset (1,239 records)
│       ├── phase1_quarantine_records_v1.csv           # Isolated ambiguous records (3 records)
│       ├── phase1_business_key_duplicates_audit.csv   # Audit log of 47 coarse-key collision rows
│       └── phase1_integrity_report.md                 # Automated integrity verification report
├── notes/
│   ├── phase1_data_documentation.md                   # Complete data dictionary, methodology & limitations
│   ├── session_log.md                                 # Chronological engineering log
│   └── sessions/                                      # Per-session audit summaries (Sessions 09–15)
├── scripts/
│   ├── 01_fetch_and_audit_gbif_v1.py                  # GBIF ingestion & initial audit
│   ├── 02_flag_temporal_gbif_v2.py                    # Temporal resolution flagging
│   ├── 03_fetch_climate_and_boundary_v1.py            # WorldClim & Tasmania ADM1 spatial prep
│   └── 04_spatial_crs_check_v1.py                     # CRS verification & spatial overlay
└── README.md
```

---

## Reproducibility & Usage

### 1. Environment Setup

The data curation scripts use standard scientific Python libraries (`pandas`, `numpy`, `geopandas`, `rasterio`).

```bash
pip install pandas numpy geopandas rasterio
```

### 2. Loading the Clean Analysis Set for Downstream Modeling ($X_{s,t}$)

To construct the spatio-temporal matrix $X_{s,t}$ with explicit control over temporal and spatial resolution:

```python
import pandas as pd

# Load the default Phase 1 clean analysis dataset (1,230 records)
df = pd.read_csv("data/processed/phase1_clean_analysis_v1.csv")

# Example: Filter for strict high-certainty records with exact temporal resolution
strict_df = df[
    (df["confidence_tier_std"] == "high_certainty") &
    (df["is_coarse_temporal"] == 0) &
    (df["is_broad_spatial"] == 0)
]
print(f"Total clean records: {len(df):,} | Strict resolution subset: {len(strict_df):,}")
```

---

## Detailed Documentation & Roadmap

* **Full Data Documentation:** See [`notes/phase1_data_documentation.md`](notes/phase1_data_documentation.md) for the complete column-level data dictionary, missingness policies, business-key collision analysis, and dataset limitations.
* **Integrity Verification Report:** See [`data/processed/phase1_integrity_report.md`](data/processed/phase1_integrity_report.md) for exact row counts and validation checks.
* **Next Phase (Phase 2):** Discretizing Tasmania into spatial grid cells $s$, defining temporal steps $t$, constructing the spatio-temporal occurrence matrix $X_{s,t}$, and extracting environmental covariates from the clipped WorldClim layers.