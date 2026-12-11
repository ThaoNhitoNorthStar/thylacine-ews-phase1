# Spatial and CRS Alignment Check (Session 05)

## 1. Coordinate Reference System (CRS) & Containment Summary
- CRS Verified: `EPSG:4326` across occurrence points (`n=265`) and boundary geometry (`tasmania_boundary_adm1_v1 (1).geojson`).
- Boundary Containment: `265` within boundary, `0` outside boundary (`within` check).

## 2. Visual Diagnostics & Data Caveats
- Overlay Figure: `data/interim/gbif_tasmania_spatial_overlay_v1.png`.
- Grid/Rounding Pattern: Regular horizontal and vertical point alignment indicates coordinate rounding or generalization in source records.
- Boundary Caveat: Verify against shoreline and `2.5m` raster masks prior to covariate extraction.
