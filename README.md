# Khana Flood & Oil-Spill Exposure Project

**Which settlements in Khana Local Government Area, Rivers State, sit on low-lying land near watercourses — areas more exposed to oil spill spread and flooding?**

Built over twelve months with GeoDev Lab Africa, Cohort One. Khana sits at the heart of Ogoniland, an area with a long history of oil spill contamination and ongoing cleanup (UNEP's 2011 assessment, the HYPREP programme). This project screens which communities sit in terrain that makes them more exposed when spills or floodwater spread.

## Answer so far (Month 1)

Of the 1,815 settlement blocks mapped in Khana LGA, **100 (about 5.5%) sit within 200 metres of a mapped river or stream.** This is far lower than the 25–40% expected going in — see `month-1-summary.md` below for why that gap itself is a real finding, not an error. This answers the "near watercourses" half of the project question. The "low-lying land" half still needs elevation data, which is the next planned step.

## screenshot 
![Week 4 map — settlements near waterways](./week%204/Week4_Map2.png)

## How this repository is organised

| Week | What it covers | Files |
|---|---|---|
| **Week 1** | The question, the study area, and a source link for every dataset needed | [`project-brief.md`](./project-brief.md) |
| **Week 2** | What was downloaded, from where, feature counts, columns, and gaps found in each dataset | [`data-notes.md`](./data-notes.md) |
| **Week 3** | Reprojecting to the correct CRS (EPSG:32632), clipping to Khana, and the five data quality checks | [`week3-crs-notes.md`](./week3-crs-notes.md), plus the analysis-ready files: `study_area_utm32.gpkg`, `settlements_khana_utm32.gpkg`, `waterways_lines_utm32.gpkg`, `waterways_points_utm32.gpkg` |
| **Week 4** | The first real analysis: buffering waterways and finding which settlements fall inside | [`month-1-summary.md`](./week%204/month-1-summary.md), [`expectation.txt`](./week%204/Expectation.txt) (written before the result was known), the result map (PNG), and `waterways_buffer_200m.gpkg` / `settlements_near_waterways.gpkg` |

## The story, start to finish

1. **Week 1** — chose the question and confirmed every dataset it needs actually exists and is downloadable, before committing to it.
2. **Week 2** — downloaded LGA boundaries and settlement extents (GRID3) and waterway lines/points (OpenStreetMap via QuickOSM), and documented exactly what each one contains and where it falls short (e.g. most waterways have no name field, settlements are building-blocks rather than named places).
3. **Week 3** — put everything in the correct coordinate system for measuring distance in this part of Nigeria (EPSG:32632, UTM zone 32N — corrected after an initial wrong-zone attempt), clipped it all to Khana LGA, and ran five quality checks on the prepared data.
4. **Week 4** — ran the first real spatial operation: a 200 m buffer around every waterway, then selected which settlement blocks fall inside it. Checked the result four ways (map, count, hand verification, empty geometry) before trusting it.

   ## Month 2: Development environment and early Python
   
  5. **Week 5**: set up Python, VS Code and the terminal. hello.py runs.
  6. **Week 6**: set up the project with uv and added pandas. check.py prints the panda  version.
  7. **Week 7**: analyse.py reads wards.csv, converts each area and classifies each ward.
  8. **Week 8**: inspect_data.py summarises block_area_sqm and building_count in my Khana settlements-near-waterways data.
  9. **Week 9**: summary.py refactors the analysis into read_rows, clean_values and summarise, and summarise_all summarises two columns of my Khana settlements data.

## Month 2 reflection

The idea that finally clicked this month was splitting code into small functions. Moving the reading, cleaning and summarising into read_rows, clean_values and summarise made summary.py easier to follow, and I could check the refactor was correct because the output was identical to my Week 8 numbers. What is still fuzzy is how everything fits together when something goes wrong: this month I hit a few setup problems, like QGIS being blocked by Windows and geopandas not being installed, and I am still learning how to work out where a problem comes from. Running summarise_all on block_area_sqm and building_count gave a count of 100 for both columns, so neither has missing values, and the settlements near waterways vary a lot in size, with block areas from about 5,800 to 188,000 sqm and building counts from 1 to 150.

## Month 3: geospatial Python and automation

10. **Week 10**:  GeoPandas. Loaded, checked, joined and mapped my Khana settlements-near-waterways layer in code.
11. **Week 11**: CRS and spatial operations. Reprojected to EPSG:32632 and measured Khana's area (523.4 km2), waterway length (94.45 km), spills per 5 km cell and flood water from two UNOSAT layers.
12. **Week 12**: Rasters. Computed NDVI and NDWI for Khana LGA and summarised them, with mean elevation, per 5 km grid cell.
13. **Week 13**: Batch processing. my_batch.py reprojects and summarises Khana GeoPackage layers for every file in a folder and logs each run.
14. **Week 14**: Pipeline. One command builds spill, waterway, elevation, vegetation and flood indicators for the 32 cells of Khana LGA.

### Month 3 reflection

The idea that finally clicked this month was that a pipeline is the same work from Weeks 10 to 12 put in a fixed order,
with the functions in cell_tools.py and every choice in one settings block,
so I could delete the outputs folder, run one command and get identical results back.
What is still fuzzy is how to tell whether an input is good enough to trust:
my first Landsat scene was full of harmattan haze, and cell C30 is too small to cover a raster pixel, so it has no elevation or NDVI.
I also kept hitting setup problems, like Windows blocking rasterio until I restarted the laptop,
and I am still learning to tell a problem in my code from a problem with my computer.
My pipeline shows that only 3 of the 6 spill records fall inside Khana's cells, in C18 and C24,
and both of those cells also had flooding in 2024, but six records are too few to say how exposed Khana really is.