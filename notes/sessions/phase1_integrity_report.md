# Session 14 Integrity Report: Phase 1 Clean Dataset Export

- **Total input records:** 1,239
- **Phase 1 clean analysis set (`in_phase1_analysis_set == 1`):** 1,230 (kept all 47 business-key collision rows across 22 groups; all are `coarse_or_broad_key`)
- **Quarantined records (`ambiguous_quarantine`):** 3 (`1402`, `1403`, `1430`)
- **Coarse temporal records (`is_coarse_temporal == 1`):** 1,239
- **Broad/missing spatial records (`is_broad_spatial == 1`):** 28
- **Business-key collision rows / groups:** 47 rows across 22 groups

## Confidence Tier Counts

| confidence_tier | count |
|---|---:|
| `high_certainty` | 1211 |
| `moderate_certainty` | 25 |
| `ambiguous_quarantine` | 3 |

## Exported Artifacts (`data/processed`)

- `phase1_unified_all_flagged_v1.csv`
- `phase1_clean_analysis_v1.csv`
- `phase1_quarantine_records_v1.csv`
- `phase1_business_key_duplicates_audit.csv`
- `phase1_integrity_report.md`