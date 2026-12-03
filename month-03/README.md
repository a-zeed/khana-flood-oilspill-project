# Month 3: Geospatial Python and automation

## The question
Which 5 km cells of Khana LGA, Rivers State, are exposed to both flooding and oil spills, and how far are they from the nearest waterway?

## What the pipeline does
One command runs five stages. `load()` reads every input and stops with a clear message if one is empty or has no CRS. `prepare()` puts everything in EPSG:32632 (UTM 32N) and repairs geometry. `analyse()` adds the indicators to each of the 32 cells: area, spill count, distance to the nearest waterway, mean elevation, mean NDVI, and flood percentage for 2022 and 2024, then joins the flood table by cell name (C00 to C31). `check()` logs a warning when a result looks wrong. `export()` writes a GeoPackage, a CSV, a map and a log.

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see data-notes.md for sources). The two rasters are not on GitHub and must be on your computer.
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|
| data/processed/khana_cells_spills_floods.gpkg | My Week 11 output (my_count.py): 5 km grid over the GRID3 Khana LGA boundary | 32 cells; only cell_id and geometry are used |
| data/raw/khana_spills_api.csv | Nigerian Oil Spill Monitor (NOSDRA) API, pulled by month-03/week-11/get_spills.py on 2026-11-11 | 6 records with latitude and longitude; 3 matched Khana by LGA name, 3 by coordinate box |
| data/waterways_lines_utm32.gpkg | OpenStreetMap waterways via QuickOSM, extracted 5 September 2026, clipped to Khana and reprojected to EPSG:32632 | 49 lines |
| month-03/week-12/khana_cell_zonal_stats.csv | My Week 12 output; the flood percentages come from UNOSAT satellite flood extents (October 2022 and November 2024) | Only the two flood columns are used, joined by cell name |
| data/raw/n04_e007_1arc_v3.tif | SRTM 1 Arc-Second Global, tile N04E007 v3, USGS EarthExplorer, downloaded 2026-11-21 | Elevation, about 30 m cells; not on GitHub |
| data/processed/khana_ndvi.tif | My Week 12 output (my_index.py) from Landsat 9 scene LC09_L2SP_188057_20241219_20241220_02_T1, USGS EarthExplorer | Acquired 19 Dec 2024, cloud masked, cut to Khana; not on GitHub |

## Outputs
| File | What it holds |
|---|---|
| month-03/week-14/outputs/cell_indicators.gpkg | The 32 cells with all indicators, for GIS |
| month-03/week-14/outputs/cell_indicators.csv | The same table without geometry |
| month-03/week-14/outputs/khana_cells_map.png | Map of 2024 flood exposure with waterways and spills |
| month-03/week-14/outputs/pipeline.log | Record of the latest run, including warnings |

## Findings
Only 3 of the 6 spill records fall inside Khana's cells, in cells C18 and C24, and both of those cells also have flooding in 2024. Twelve of the 32 cells show some flooding in 2022 and twelve show some in 2024. On average a cell centre is 2.6 km from the nearest waterway, and the furthest is 8.86 km. Mean cell elevation ranges from 8.8 m to 30.3 m and mean NDVI across cells is 0.625.

## Limitations
The spill data has only 6 records and 3 lie outside Khana, so spill counts are too small to show a pattern. Flood percentages come from one date in each year, so they show exposure on that day, not how often a cell floods. Cells are 5 km squares that ignore real boundaries, and the distance to waterways is measured from the cell centre, not from where people live. Cell C30 is a sliver of about 0.0 km2, so it has no raster values and its 100% flood figure should not be read as a finding.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline
