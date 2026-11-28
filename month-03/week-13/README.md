# Week 13: Batch processing and automation

## What this folder contains

- paths_demo.py: finding files in a folder with pathlib
- batch_convert.py: converts every facility CSV in data/raw/lga_facilities into a GeoPackage of points, logs each file, and writes batch_summary.csv and batch_run.log
- my_batch.py: reprojects every GeoPackage in data/batch_input to EPSG:32632 and summarises each one, writing my_batch_summary.csv and my_batch_run.log

## How to run it

From the repository root:
`uv run month-03/week-13/batch_convert.py`
`uv run month-03/week-13/my_batch.py`

## batch_convert.py: what broke and what the log said

On the first run, egbeda.csv failed and the other five files converted (29, 28, 21, 17 and 10 points). The log said: `ERROR Failed on egbeda.csv: missing columns: ['latitude', 'longitude']`. The Egbeda file uses the headings facility, lat and lon where the others use name, latitude and longitude. The batch carried on past the failure and finished all six files. On the second run, five files were skipped because their outputs already existed, and Egbeda failed again with the same message.

I fixed it in code: csv_to_points now renames lat, lon and facility to latitude, longitude and name, so the raw file stays exactly as it was supplied. On the third run the log said `INFO Converted egbeda.csv: 15 points` and the other five were skipped. batch_summary.csv describes only the latest run, and batch_run.log keeps every run.

## my_batch.py: what broke and what the log said

my_batch.py reprojects every GeoPackage in data/batch_input from EPSG:4326 to EPSG:32632. The input folder holds three real Khana layers (study_area.gpkg with 1 MultiPolygon, waterways_lines_clipped.gpkg with 49 MultiLineString features, waterways_points_clipped.gpkg with 2 Point features) and two files I broke on purpose:

- broken_layer.gpkg is a text file with a .gpkg name. The log said: `ERROR Failed on broken_layer.gpkg: ... not recognized as being in a supported file format.`
- no_crs_layer.gpkg is a real GeoPackage saved without a coordinate system. My script raises its own error, and the log said: `ERROR Failed on no_crs_layer.gpkg: layer has no CRS, so it cannot be reprojected safely`.

Both failures were recorded as failed in my_batch_summary.csv, and the three good layers were reprojected. On the second run the three finished layers were skipped, and the two bad files failed again.