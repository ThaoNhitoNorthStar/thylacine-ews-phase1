# Data Source Inventory (Phase 1)

| Source / Dataset | Scope & Version | Status | Target Storage |
| :--- | :--- | :--- | :--- |
| GBIF Occurrences | *Thylacinus cynocephalus* (taxonKey 2435474), 592 raw -> 265 Tasmania box | Audited & flagged (v1/v2) | data/raw/, data/interim/ |
| Tasmania Boundary | geoBoundaries ADM1 (AUS) with bounding-box fallback, EPSG:4326 | Prepared (1 feature) | data/interim/tasmania_boundary_adm1_v1.geojson |
| WorldClim v2.1 (`bio` & `elev`) | 19 bioclimatic + 1 elevation layer, 2.5 arc-min, clipped to Tasmania | Downloaded & clipped (20 GeoTIFFs) | data/raw/, data/interim/tasmania_worldclim_2.5m_clipped/ |
| Tasmanian Bounty Records / Trove API | Historical records (planned) | Pending selection | TBD |
