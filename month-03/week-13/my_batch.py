"""Reproject every GeoPackage in a folder to UTM zone 32N and summarise each one.

Run from the root of your repository:
    uv run month-03/week-13/my_batch.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/batch_input")
OUTPUT_FOLDER = Path("data/processed/khana_utm32_batch")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
TARGET_CRS = "EPSG:32632"
OVERWRITE = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def read_layer(path):
    """Read one GeoPackage layer and stop with a clear message if it cannot be used."""
    layer = gpd.read_file(path)
    if layer.crs is None:
        raise ValueError("layer has no CRS, so it cannot be reprojected safely")
    if layer.empty:
        raise ValueError("layer has no features")
    return layer


def describe(layer):
    """Return the feature count and the geometry type of a layer."""
    return len(layer), layer.geom_type.iloc[0]


def process_one(path):
    out_path = OUTPUT_FOLDER / f"{path.stem}_utm32.gpkg"
    if out_path.exists() and not OVERWRITE:
        logging.info("Skipping %s, output already exists", path.name)
        return {"file": path.name, "status": "skipped", "features": None, "geometry": None, "crs_in": None}
    layer = read_layer(path)
    features, geometry = describe(layer)
    crs_in = layer.crs.to_string()
    layer.to_crs(TARGET_CRS).to_file(out_path, layer=path.stem)
    logging.info("Reprojected %s from %s: %d %s features", path.name, crs_in, features, geometry)
    return {"file": path.name, "status": "done", "features": features, "geometry": geometry, "crs_in": crs_in}


def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    results = []
    for path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(process_one(path))
        except Exception as error:
            logging.error("Failed on %s: %s", path.name, error)
            results.append({"file": path.name, "status": "failed", "features": None, "geometry": None, "crs_in": None})
    summary = pd.DataFrame(results)
    summary["features"] = summary["features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()