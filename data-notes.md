Project CRS: EPSG:32632 (UTM zone 32N, Khana LGA)

# Data notes

## GRID3 NGA – Operational LGA Boundaries
- Dataset name: GRID3 NGA – Operational LGA Boundaries
- Version/date: released March 2021
- Source link: https://data.grid3.org/datasets/GRID3::grid3-nga-operational-lga-boundaries/about
- Feature count: 774 (one per LGA, nationwide — matches Nigeria's official LGA count, good sanity check)
- Geometry type: Polygon (MultiPolygon)
- Key columns: lganame, lgacode, statename, statecode, source, amapcode, globalid, uniq_id, timestamp, editor
- Note: Khana appears as one row within this nationwide file (statename = Rivers). Will need to filter/select Khana specifically before clipping other layers to it in Week 3.
- CRS as downloaded: EPSG:4326 (WGS 84) — will need reprojecting before any area/distance calculations.

## OSM Waterways (lines) — Khana LGA, via QuickOSM
- Source: OpenStreetMap, extracted via QuickOSM (key: waterway) for Khana LGA extent
- Extracted: 5 September 2026
- Feature count: 76
- Geometry type: Line
- Key columns: full_id, osm_id, osm_type, waterway (river/stream), tunnel, layer, name, GNS:dsg_string, GNS:dsg_code, GNS:id
- Gaps noticed: most features have a NULL name — only a handful of named waterways (e.g. Imo River, River Uyin, Afa Creek). Most streams/rivers in this area are mapped but not individually labelled, so any analysis using waterway names will only cover a small fraction of the actual network.

## GRID3 NGA – Settlement Extents v4.1
- Dataset name: GRID3 NGA – Settlement Extents v4.1
- Version/date: August 2026
- Source link: https://data.grid3.org/datasets/GRID3::grid3-nga-settlement-extents-v4-1/about
- Feature count: 2,546,560 (nationwide, not yet clipped to Khana LGA)
- Geometry type: Polygon (MultiPolygon)
- Key columns: block_id, country, iso3, block_area_sqm, block_perimeter, building_count, building_area_min, building_area_max, building_area_sum, building_area_median
- Note: this is building-block level data rather than one row per named settlement — each polygon represents a cluster of buildings, with stats on how many buildings and how much building area it contains. Useful for identifying built-up areas, but does not carry settlement names directly.
- CRS as downloaded: EPSG:3857 (Web Mercator) — will need reprojecting to a proper UTM zone (32631 or 32632) before any distance/area analysis, per Week 3.

## OSM Waterways (points) — Khana LGA, via QuickOSM
- Source: OpenStreetMap, extracted via QuickOSM (key: waterway) for Khana LGA extent
- Extracted: 5 September 2026
- Feature count: 4
- Geometry type: Point
- Key columns: full_id, osm_id, osm_type, ford
- Note: these are river/stream fords (ford=yes) — road crossings over waterways with no bridge — not water points or springs as initially expected. Very small sample size (4), so likely under-mapped in this area; not enough to draw conclusions about ford locations generally, but worth flagging as points that may flood or become impassable first.

## Rasters (Week 12)

- data/raw/n04_e007_1arc_v3.tif: SRTM 1 Arc-Second Global elevation, tile N04E007, version 3, from USGS EarthExplorer, downloaded 2026-11-21. GeoTIFF, int16, EPSG:4326, 3601 x 3601, about 30 m cells, nodata -32767. Not committed.
- data/raw/landsat/LC09_L2SP_188057_20241219_20241220_02_T1_SR_B3.TIF, _SR_B4.TIF, _SR_B5.TIF and _QA_PIXEL.TIF: Landsat 9 Collection 2 Level-2 surface reflectance and quality band, acquired 2024-12-19, land cloud cover 10.89 percent, from USGS EarthExplorer. Not committed.
- data/processed/khana_ndvi.tif and khana_ndwi.tif: made by my_index.py from those bands, cut to the Khana outline and cloud masked. Not committed.
- data/raw/dem.tif and the Landsat bands for scene LC09_L2SP_191055_20260115_20260117_02_T1: the Ibadan North teaching rasters from the starter data. Not committed.
- Other Landsat files in data/raw/landsat (scenes from 23 January 2026 and 31 July 2025) were downloaded while choosing a scene and are not used. Not committed.

## Oil spill records — Nigerian Oil Spill Monitor (Month 3)
- Source: Nigerian Oil Spill Monitor (oilspillmonitor.ng), run by NOSDRA, read from its live API by month-03/week-11/get_spills.py
- Retrieved: 2026-11-11
- File: data/raw/khana_spills_api.csv
- Record count: 6 (3 matched Khana by LGA name, 3 more kept because they fall inside the Khana coordinate box)
- Key columns: id, status, company, incidentnumber, incidentdate, contaminant, estimatedquantity, cause, sitelocationname, latitude, longitude, lga, statesaffected, matched_by_lga_name
- Note: incident dates run from 1994 to 2026, so a spill and a flood in the same place did not necessarily happen at the same time. The public record is incomplete. Three of the six points fall outside the Khana cells, and two of those name Oyigbo and Tai LGAs.

## Flood extents — UNOSAT (Month 3)
- Source: UNOSAT satellite-detected flood extents for Nigeria, from the Humanitarian Data Exchange (HDX)
- Event FL20221019NGA: October 2022 flood
- Event FL20240902NGA: 2024 flood, newest window 9 to 13 November 2024
- Resolution: 375 m (VIIRS), so coarse, and the confidence of the 2024 layer is marked "to be evaluated"
- Clipped to Khana by month-03/week-11/prepare_flood.py: data/processed/khana_flood_2022.gpkg (6.82 km2, 1.3 percent of Khana, 25.9 percent cloud) and data/processed/khana_flood_2024.gpkg (17.95 km2, 3.4 percent, 0.3 percent cloud)
- Note: the flood shows exposure on one date in each year, not how often a place floods.

## 5 km cells and cell statistics (Weeks 11 and 12)
- data/processed/khana_cells_spills_floods.gpkg (and .csv): 32 cells made by month-03/week-11/my_count.py as a 5 km grid over the Khana outline, EPSG:32632; edge cells are smaller than 25 km2. Columns: cell_id, cell_km2, spill_count, flood_2022_pct, flooded_2022, flood_2024_pct, flooded_2024, spill_and_flood.
- month-03/week-12/khana_cell_zonal_stats.csv: one row per cell from my_zonal.py. Columns: cell_id, mean_elevation_m, mean_ndvi, mean_ndwi, spill_count, flood_2022_pct, flood_2024_pct.

## Inputs read by the Week 14 pipeline
- data/processed/khana_cells_spills_floods.gpkg (polygons)
- data/raw/khana_spills_api.csv (points from a coordinate CSV)
- data/waterways_lines_utm32.gpkg (OSM waterway lines clipped to Khana: 49 lines, from the 76 extracted)
- month-03/week-12/khana_cell_zonal_stats.csv (table joined by cell name)
- data/raw/n04_e007_1arc_v3.tif (elevation raster, not committed)
- data/processed/khana_ndvi.tif (NDVI raster, not committed)