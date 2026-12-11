# Climate, Environmental, and Spatial Boundary Sources (Session 04)

## 1. Spatial Boundary Layer

| Item | Detail | Output / Status |
| :--- | :--- | :--- |
| Target region | Tasmania, Australia (reference box lat [-44.0, -39.5], lon [143.5, 149.0]) | Regional spatial scope defined |
| Boundary source | geoBoundaries ADM1 (AUS) with bounding-box polygon fallback | Boundary polygon retained (1 feature) |
| Boundary output | Export Tasmania polygon layer in EPSG:4326 | data/interim/tasmania_boundary_adm1_v1.geojson |

## 2. Climate and Terrain Layers

| Dataset / Layer | Specification | Role in Project |
| :--- | :--- | :--- |
| WorldClim v2.1 (`bio`) | 19 bioclimatic variables, 2.5 arc-minute resolution (1970-2000 reference) | Baseline climate covariates (19 GeoTIFFs clipped) |
| WorldClim v2.1 (`elev`) | Elevation raster layer, 2.5 arc-minute resolution | Topographic covariate (1 GeoTIFF clipped) |
| Tasmania clipping | Crop and mask 20 GeoTIFF layers to Tasmania boundary | data/interim/tasmania_worldclim_2.5m_clipped/ |

## 3. Source Logging and Registry

| Artifact | Purpose | Path |
| :--- | :--- | :--- |
| Source registry CSV | Track dataset URL, version, local raw path, and download status | data/interim/climate_spatial_sources_log_v1.csv |
| Source summary note | Document climate, environmental, and boundary sources for auditability | notes/climate_spatial_sources_v1.md |
| Session log | Record Session 04 actions, outputs, and next step | notes/session_log.md |
