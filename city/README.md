# Bengaluru in 3D

A browser page that shows the city in 3D from open data. **Research prototype. Not an official warning.** It shows no
floods, no depth and no forecast, and it holds no waterlogging record. It is context for the map to come (stages W4 and W5).

## What is in it

| Layer | Source | Licence | Count in the 35 by 35 km box |
|---|---|---|---|
| Building outlines | [Overture Maps](https://docs.overturemaps.org/attribution/), 2026-12-16.0: OpenStreetMap, Google, Microsoft | ODbL | 1,348,524 |
| Building heights | [Google Open Buildings 2.5D Temporal](https://sites.research.google/gr/open-buildings/temporal/), 2023 | CC BY 4.0 | 1,177,295 |
| Roads, metro, drains, lakes, land, names | Overture Maps, from OpenStreetMap | ODbL | about 350,000 lines |
| Trees | [Canopy height map, Meta and WRI](https://registry.opendata.aws/dataforgood-fb-forests/), imagery © 2016 Maxar, accessed 23 December 2026 | CC BY 4.0 | 737,342 |
| Ground | [GEDTM30 v1.2](https://zenodo.org/records/18887460), 30 m | CC BY 4.0 | |

The packed map files are a derived database. They are offered under the ODbL. They are not in this repository.

## How good are the heights?

Good for low and middle-sized buildings. **Poor for tall towers.** The page draws the mean of the median and the 85th percentile of
the satellite estimate inside each outline. Checked with `data/check_heights.py` against floors mapped on OpenStreetMap, at 3.1 m a
floor:

| Mapped floors | Buildings | Expected, about | Drawn, median |
|---|---|---|---|
| 2 | 3,435 | 6 m | 6.3 m |
| 4 | 2,071 | 12 m | 10.8 m |
| 10 to 14 | 909 | 37 m | 41.1 m |
| 20 to 29 | 357 | 73 m | 70.0 m |
| 30 or more | 157 | 106 m | 71.5 m |

- Of the 157 buildings with 30 or more floors, 47 read under 15 m. Some may be newer than the 2023 pictures.
- For 727 buildings with a mapped height, most of them tall, the estimate is typically 10 m off, and a quarter read under half.
- Google's estimate stops near 100 m, and was tested mainly in North America, Europe and Japan
  ([method](https://arxiv.org/abs/2310.11622)).

Where a height or a floor count is mapped, the page uses that instead: 1% of buildings. For 12%, with no satellite height, it takes the
median of the nine nearest buildings that have one, and never more than 9 m. Tap a building to see which applies.

## Choices worth knowing

- Lines the source marks only as planned are left out. Lines being built, such as the Blue Line, are drawn, and the page says so.
- Buildings on land mapped as military are drawn but not named or described. Names of defence sites, hostels and staff homes are
  dropped.
- Trees that fall inside a mapped lake are dropped.

## Drawn, not known

Wall colours, windows, lights, road widths (by road class), the 3.1 m floor, and the height of flyovers (6.5 m a level) and
metro lines (11 or 15 m). These are drawing choices, not data. Do not use them in any analysis.

## Build

```bash
python3 data/build.py /path/to/working-folder
```

```bash
cd web && npm install && npm run check && npm test && npm run build
```

Then copy `out/map`, `out/*.json` and `out/ground.txt` from the working folder into `web/dist`.

Libraries: `three` draws the scene, `earcut` cuts roofs into triangles, `esbuild` bundles, `duckdb` reads Overture's files
remotely, `rasterio` reads the height pictures, `s2sphere` finds their tile names.
