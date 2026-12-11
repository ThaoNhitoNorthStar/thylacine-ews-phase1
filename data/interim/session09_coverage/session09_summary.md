# Session 09 Summary: Seed Coverage & X_{s,t} Readiness Audit

- **Dataset audited:** `historical_unified_seed_v1.csv` (1,239 rows, 12 columns; observed span: 1866–2019)
- **1840–1940 window:** 284 records (`ttsrd_sighting`: 270, `preserved_specimen`: 12, `observation`: 2); 66 / 101 years have 0 records.
- **Outside 1840–1940:** 955 records, all in `post_1940` (1941–2019; `ttsrd_sighting`: 953, `preserved_specimen`: 2); 0 missing years, 0 `pre_1840`.
- **Coordinate & duplicate audit:** 1,230 / 1,239 have lat/lon (9 missing coords), 0 outside Tasmania rough bbox, 24 exact duplicates -> **1,206** usable point records.

## Contiguous Zero-Record Intervals (1840–1940)

|   start_year |   end_year |   span_years |
|-------------:|-----------:|-------------:|
|         1840 |       1865 |           26 |
|         1867 |       1887 |           21 |
|         1889 |       1896 |            8 |
|         1898 |       1899 |            2 |
|         1902 |       1909 |            8 |
|         1921 |       1921 |            1 |

## Reliability Tier x Time Window Readiness

| reliability_tier               | window    |   usable_records |   active_years |   unique_st_proxy_cells |
|:-------------------------------|:----------|-----------------:|---------------:|------------------------:|
| all_usable (1-5 + specimen)    | 1840-1940 |              265 |             35 |                     255 |
| all_usable (1-5 + specimen)    | 1910-1940 |              259 |             30 |                     249 |
| all_usable (1-5 + specimen)    | 1910-1985 |              982 |             75 |                     954 |
| all_usable (1-5 + specimen)    | 1866-2019 |             1206 |            112 |                    1170 |
| tier_high_3plus_and_specimen   | 1840-1940 |              265 |             35 |                     255 |
| tier_high_3plus_and_specimen   | 1910-1940 |              259 |             30 |                     249 |
| tier_high_3plus_and_specimen   | 1910-1985 |              827 |             75 |                     808 |
| tier_high_3plus_and_specimen   | 1866-2019 |              969 |            110 |                     948 |
| tier_strict_4plus_and_specimen | 1840-1940 |              251 |             35 |                     241 |
| tier_strict_4plus_and_specimen | 1910-1940 |              245 |             30 |                     235 |
| tier_strict_4plus_and_specimen | 1910-1985 |              664 |             75 |                     648 |
| tier_strict_4plus_and_specimen | 1866-2019 |              768 |            109 |                     750 |
| tier_max_5_only                | 1840-1940 |              222 |             30 |                     213 |
| tier_max_5_only                | 1910-1940 |              222 |             30 |                     213 |
| tier_max_5_only                | 1910-1985 |              412 |             72 |                     402 |
| tier_max_5_only                | 1866-2019 |              433 |             84 |                     423 |