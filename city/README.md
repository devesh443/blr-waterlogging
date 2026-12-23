# Bengaluru in 3D

A browser page that shows the city in 3D from open data. **Research prototype. Not an official warning.** It shows no
floods, no depth and no forecast, and it holds no waterlogging record. It is context for the map to come (stages W4 and W5).

## What is in it

| Layer | Source | Licence | Count in the 35 by 35 km box |
|---|---|---|---|
| Building outlines | [Overture Maps](https://docs.overturemaps.org/attribution/), 2026-12-16.0: OpenStreetMap, Google, Microsoft | ODbL | 1,368,090 |
| Building heights | [Google Open Buildings 2.5D Temporal](https://sites.research.google/gr/open-buildings/temporal/), 2023 | CC BY 4.0 | 1,192,509 |
| Roads, metro, drains, lakes, land, names | Overture Maps, from OpenStreetMap | ODbL | 350,000 lines |
| Trees | [Canopy height map, Meta and WRI](https://registry.opendata.aws/dataforgood-fb-forests/) | CC BY 4.0 | 750,000 |
| Ground | [GEDTM30](https://zenodo.org/records/25388087), 30 m | CC BY 4.0 | |

The packed map files are a derived database. They are offered under the ODbL. They are not in this repository.

## How good are the heights?

Checked against buildings whose floors are mapped on OpenStreetMap, at 3.1 m a floor (`data/check_heights.py`):

| Mapped floors | Buildings | Expected, about | Satellite, median |
|---|---|---|---|
| 2 | 3,435 | 6 m | 5.9 m |
| 4 | 2,071 | 12 m | 10.0 m |
| 10 to 14 | 909 | 37 m | 38.5 m |
| 20 to 29 | 357 | 73 m | 65.5 m |
| 30 or more | 157 | 106 m | 65.5 m |

So the tallest towers read low; some may be newer than the 2023 pictures. Where a height or a floor count is mapped, the page uses
it. That is 1% of buildings. For 12%, with no satellite height, it guesses from the eight or nine nearest buildings. The page says which, for each
building.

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
