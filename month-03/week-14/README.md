# Week 14: Pipeline

One command builds spill, waterway, elevation, vegetation and flood indicators for the 32 five-km cells of Khana LGA, Rivers State.

## How to run it

From the root of the repository:

```
uv run month-03/week-14/pipeline.py
```

The pipeline reads its inputs from `data/` (see `data-notes.md` in the repository root). The two rasters, the elevation tile `data/raw/n04_e007_1arc_v3.tif` and `data/processed/khana_ndvi.tif`, are not on GitHub, so they must exist on your computer before you run it.

## Files

- `cell_tools.py`: reusable functions (loading, reprojecting, counting points, nearest distance, zonal mean, name cleaning)
- `pipeline.py`: settings block and the five stages: load, prepare, analyse, check, export

## Outputs (in `outputs/`)

- `cell_indicators.gpkg`: the cells with all indicators, for GIS
- `cell_indicators.csv`: the same table without geometry
- `khana_cells_map.png`: map of 2024 flood exposure with waterways and oil spills
- `pipeline.log`: record of the latest run

## Checks

The log warns if any spill falls outside every cell, if a flood percentage is outside 0 to 100, if the flood table fails to match any cell, or if a cell has no raster value.