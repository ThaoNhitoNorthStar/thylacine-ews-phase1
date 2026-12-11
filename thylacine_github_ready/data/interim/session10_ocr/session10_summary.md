# Session 10 Summary: OCR & Text Sample Inspection (40 Samples)

- **Source dataset:** `historical_unified_seed_v1.csv` (1,239 rows; 40-row inspection sample)
- **True OCR character anomalies in sample:** 0 / 40
- **Rows with structured metadata tags (`institution=...`):** 13 / 40
- **Rows with abbreviations (`Mt`, `Rd`, `Hwy`):** 4 / 40
- **Rows with historical/niche toponyms:** 6 / 40

## Step 2 Audit Summary (40 Samples)

| audit_bucket                     | recommended_action                                                |   sample_count_out_of_40 |
|:---------------------------------|:------------------------------------------------------------------|-------------------------:|
| clean_standard_locality          | Keep as-is (trim/normalize whitespace only)                       |                       19 |
| metadata_plus_standard_locality  | Separate structured metadata tag from locality string             |                       11 |
| abbreviated_locality             | Expand/standardize abbreviation & normalize whitespace/casing     |                        4 |
| historical_or_niche_toponym      | Verify historical/regional toponym against Tasmania gazetteer     |                        4 |
| metadata_plus_historical_toponym | Extract metadata tag; verify historical toponym against gazetteer |                        2 |

## Next Step (Session 11)

- Implement batch text/locality cleaning rules across all 1,239 records: separate structured tags, standardize abbreviations/whitespace, and verify historical toponyms via gazetteer.