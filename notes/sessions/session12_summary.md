# Session 12 Summary: Batch Extraction & Confidence Flagging

- **Total processed records:** 1,239 (`historical_unified_seed_v1.csv`)
- **Moderate-certainty records audited:** 25 (missing month/day, broad/missing locality, or missing coordinates)
- **Quarantined records (`ambiguous_quarantine`):** 3 (`1402`, `1403`, `1430`; 0 non-quarantined `generic_locality + missing_coordinates` leaks)
- **Direct health/disease keyword matches:** 0 (all populated `attr_4` entries contain reliability/status codes).

## Confidence Tier Distribution

| confidence_tier | count | share |
|---|---:|---:|
| `high_certainty` | 1211 | 97.74% |
| `moderate_certainty` | 25 | 2.02% |
| `ambiguous_quarantine` | 3 | 0.24% |

## Attribute 4 (`attr_4_health_disease_status`) Breakdown

| value | count |
|---|---:|
| `rel/status=5` | 448 |
| `rel/status=4` | 328 |
| `rel/status=3` | 202 |
| `rel/status=2` | 175 |
| `rel/status=1` | 70 |
| `rel/status=historical_1800_1936` | 12 |
| `rel/status=post_1936_preserved_specimen` | 4 |

## Next Step

- Exclude `ambiguous_quarantine` records (`1402`, `1403`, `1430`) and filter `moderate_certainty` records lacking coordinates (`No location given`) or low reliability (`rel/status=1`) as needed before constructing the $X_{s,t}$ spatio-temporal matrix.