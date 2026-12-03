"""Month 3 pipeline: from raw data to analysis-ready indicators for Khana cells.

Run from the root of the repository:
    uv run month-03/week-14/pipeline.py
"""
import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import cell_tools as ct

# ---------- settings: Khana input files, CRS and output folder ----------
CELLS = Path("data/processed/khana_cells_spills_floods.gpkg")
SPILLS_CSV = Path("data/raw/khana_spills_api.csv")
WATERWAYS = Path("data/waterways_lines_utm32.gpkg")
FLOOD_TABLE = Path("month-03/week-12/khana_cell_zonal_stats.csv")
DEM = Path("data/raw/n04_e007_1arc_v3.tif")
NDVI = Path("data/processed/khana_ndvi.tif")
WORKING_CRS = "EPSG:32632"
OUT_DIR = Path("month-03/week-14/outputs")
# ---------------------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")


def load():
    """Read every input and report how many rows each one has."""
    cells = ct.load_layer(CELLS)[["cell_id", "geometry"]]
    spills = ct.load_points_from_csv(SPILLS_CSV)
    waterways = ct.load_layer(WATERWAYS)
    flood_table = pd.read_csv(FLOOD_TABLE)
    log.info("Loaded %d cells, %d spills, %d waterway lines, %d flood rows",
             len(cells), len(spills), len(waterways), len(flood_table))
    return cells, spills, waterways, flood_table


def prepare(cells, spills, waterways):
    """Put all three vector layers in the working CRS with valid geometry."""
    cells = ct.prepare(cells, WORKING_CRS)
    spills = ct.prepare(spills, WORKING_CRS)
    waterways = ct.prepare(waterways, WORKING_CRS)
    log.info("Reprojected everything to %s", WORKING_CRS)
    return cells, spills, waterways


def analyse(cells, spills, waterways, flood_table):
    """Add one indicator column at a time, then join the flood table."""
    cells["area_km2"] = (cells.area / 1_000_000).round(2)
    cells = ct.count_points(cells, spills, "cell_id", "spill_count")
    cells = ct.nearest_distance_km(cells, waterways, "nearest_waterway_km")
    cells = ct.zonal_mean(cells, DEM, "mean_elev_m", decimals=1)
    cells = ct.zonal_mean(cells, NDVI, "mean_ndvi", decimals=3)

    cells["cell_name"] = cells["cell_id"].apply(ct.make_cell_name).apply(ct.clean_name)
    flood_table["cell_name"] = (
        flood_table["cell_id"].apply(ct.make_cell_name).apply(ct.clean_name)
    )
    cells = cells.merge(
        flood_table[["cell_name", "flood_2022_pct", "flood_2024_pct"]],
        on="cell_name", how="left",
    )
    matched = cells["flood_2024_pct"].notna().sum()
    if matched < len(cells):
        log.warning("Flood table matched only %d of %d cells",
                    matched, len(cells))
    log.info("Analysis complete")
    return cells


def check(cells, spills):
    """Test results against things that must be true, and warn if not."""
    counted = cells["spill_count"].sum()
    if counted != len(spills):
        outside = len(spills) - counted
        log.warning("%d spills fall outside every cell", outside)
    else:
        log.info("Check passed: all %d spills counted once", counted)

    pct = pd.concat([cells["flood_2022_pct"], cells["flood_2024_pct"]])
    if ((pct < 0) | (pct > 100)).any():
        log.warning("Some flood percentages are outside 0 to 100")
    else:
        log.info("Check passed: every flood percentage is between 0 and 100")

        empty = cells[cells[["mean_elev_m", "mean_ndvi"]].isna().any(axis=1)]
    if len(empty) > 0:
        log.warning("%d cell(s) have no raster value (too small or outside the raster): %s",
                    len(empty), empty["cell_name"].tolist())
    else:
        log.info("Check passed: every cell has an elevation and an NDVI value")


def export(cells, spills, waterways):
    """Write the dataset, a table and a map into the outputs folder."""
    cells.to_file(OUT_DIR / "cell_indicators.gpkg", layer="cell_indicators")
    table = cells.drop(columns="geometry")
    table.to_csv(OUT_DIR / "cell_indicators.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 8))
    cells.plot(ax=ax, column="flood_2024_pct", cmap="YlOrRd", legend=True,
               edgecolor="#037E8E",
               legend_kwds={"label": "% of cell flooded (Nov 2024)"})
    waterways.plot(ax=ax, color="#1F5FBF", linewidth=0.8, label="Waterways")
    spills.plot(ax=ax, color="#0B1F33", markersize=25, label="Oil spills")
    ax.legend(loc="lower left")
    ax.set_title("Khana: flood exposure, waterways and oil spills by 5 km cell")
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "khana_cells_map.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    log.info("Wrote outputs to %s", OUT_DIR)


def main():
    """Run the five stages in order: this is the table of contents."""
    start = time.perf_counter()
    cells, spills, waterways, flood_table = load()
    cells, spills, waterways = prepare(cells, spills, waterways)
    cells = analyse(cells, spills, waterways, flood_table)
    check(cells, spills)
    export(cells, spills, waterways)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)


if __name__ == "__main__":
    main()