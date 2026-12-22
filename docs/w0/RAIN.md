# Rain at the open gauges for each dated event

Joined **after** the count was frozen (`COUNT.md`), by the rules written in `w0/join.py` before any value was seen.

## How to read it

- **City:** the India Meteorological Department's city station. **HAL:** its station at the old airport. Both from NOAA's
  open [GHCNh archive](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly) (CC0), worked
  into 24-hour totals to 08:30 and screened by `w0/rain.py`, as in the flood simulator's survey.
- **Early:** the source puts the water before 08:30, so the total ending that morning is used. Otherwise it is the total
  from 08:30 that day to 08:30 the next.
- **3 h:** the largest 3-hour step, only when all eight readings are there and agree. That is so on only
  14 of 122 lines, so the brief's example of a 3-hour figure is out of reach with this gauge.
- **Empty is not zero.** It means no usable value.
- A record appears once, on the first day it was reported.
- **A gauge is not the road.** Most of these places are kilometres from both gauges.

## What it shows

- **The gauge sees most of the storms that reach the news.** Of the 315 records of 2014 to 2025, 40 fall on days with under
  10 mm at the city gauge and 1 on a day with no value: 13%. The minimum allows 40%. This line of bar 1 is passed.
- **Without those 41 records,** bar 1 fails by more: 48 storms on 32 spots, 23 of them held back, against 70, 30 and 35.
  Bar 2 still passes. With class A alone, bar 2 fails: 15 spots, 25 storms.
- **"Morning" is unclear.** If it always meant rain of the night before, the share would be 12%, not 13%.
- **The two gauges often disagree.** They stand about 6 km apart. On the 88 event days up to 2025 with a real reading at both,
  the median gap is 12 mm. On 44 of them, half, one gauge read at least twice the other. On 4 April 2023 the city gauge
  read 0 mm while HAL read 43 mm. (HAL's values before June 2024 come from the older ISD archive, whose notice limits
  passing data on. So they are used here but not listed in the table.)
- **This is not a rain rule.** It shows reported days only. Nothing here says how many days had as much rain and no report.

## Two corrections to the flood simulator's survey

- The survey said HAL has no rain in GHCNh for 2022. In fact it has **none at all before June 2024**.
- The survey read a day without a rain value as 0 mm if the station sent other reports. For HAL that is wrong. The first
  run of this join repeated the mistake. Now silence counts as dry only in a month with at least one rain value. No figure
  for the city gauge from 2014 to 2025 changed.

## If a rain rule is ever built

The minimum held back the even years so that nobody would see a pattern in them first. This table shows reported days in
those years, because the owner asked for the rain of every event. **So the even years are no longer unseen.** A later rule
needs new test years, 2027 onwards, or records that are not in this table.

## The table

| First reported | Records | City, mm in 24 h | City, 3 h | HAL, mm in 24 h | Notes |
|---|---|---|---|---|---|
| 2014-09-26 | 1 | 6 |  |  |  |
| 2015-09-07 | 1 | 37 |  |  |  |
| 2016-07-29 | 1 | 2 |  |  | one reading contradicts another |
| 2017-05-20 | 1 | 41 |  |  | one reading contradicts another |
| 2017-09-02 | 1 | 22 |  |  | one reading contradicts another |
| 2017-09-08 | 1 | 68 |  |  |  |
| 2017-09-10, early | 1 | 66 |  |  |  |
| 2017-09-25 | 1 | 9 | 9 |  |  |
| 2017-10-05 | 1 | 77 |  |  | one reading contradicts another |
| 2017-10-13 | 1 | 34 |  |  |  |
| 2018-09-25 | 1 | 0.3 |  |  |  |
| 2019-08-07 | 1 | 3 | 2 |  |  |
| 2020-06-25 | 3 | 40 |  |  | one reading contradicts another |
| 2021-05-21 | 1 | 25 | 20 |  |  |
| 2021-11-04 | 1 | 56 |  |  | one reading contradicts another |
| 2021-11-19, early | 1 | 73 | 26 |  |  |
| 2021-11-21 | 1 | 5 |  |  |  |
| 2022-03-20 | 1 | 6 |  |  |  |
| 2022-03-21 | 4 | 8 |  |  |  |
| 2022-03-22 | 2 | 2 |  |  |  |
| 2022-04-14 | 6 | 38 |  |  |  |
| 2022-04-16 | 9 | 51 |  |  |  |
| 2022-05-17 | 7 | 115 |  |  |  |
| 2022-06-03 | 4 | 28 |  |  |  |
| 2022-08-01 | 2 | 46 |  |  |  |
| 2022-08-27 | 1 | 15 | 14 |  |  |
| 2022-08-30, early | 1 | 94 | 31 |  |  |
| 2022-09-04 | 4 | 132 |  |  |  |
| 2022-09-05 | 6 | 40 |  |  |  |
| 2022-09-05, early | 1 | 132 |  |  |  |
| 2022-10-18 | 3 | 29 |  |  |  |
| 2022-10-20 | 1 | 0.1 |  |  |  |
| 2023-04-04 | 1 | 0.0 |  |  |  |
| 2023-05-01 | 2 | 27 |  |  |  |
| 2023-05-20 | 3 | 30 |  |  |  |
| 2023-05-21 | 2 | 31 |  |  |  |
| 2023-05-23 | 4 | 26 |  |  | one reading contradicts another |
| 2023-05-30 | 4 | 65 |  |  |  |
| 2023-06-12 | 2 | 21 |  |  |  |
| 2023-06-20 | 5 | 19 |  |  | one reading contradicts another |
| 2023-07-11 | 3 | 15 | 15 |  |  |
| 2023-07-13 | 1 | 25 |  |  |  |
| 2023-08-31 | 6 | 89 |  |  |  |
| 2023-09-05 | 2 | 25 |  |  |  |
| 2023-09-18 | 7 | 22 |  |  |  |
| 2023-09-21 | 1 | 20 |  |  |  |
| 2023-10-09 | 9 | 66 | 39 |  |  |
| 2023-10-11 | 4 | 5 |  |  | one reading contradicts another |
| 2023-11-04 | 2 | 2 |  |  | one reading contradicts another |
| 2023-11-06 | 7 | 71 |  |  |  |
| 2023-11-07 | 1 | 29 | 26 |  |  |
| 2024-05-02 | 1 | 0.0 |  |  |  |
| 2024-05-03 | 2 | 17 |  |  |  |
| 2024-05-06 | 4 | 20 |  |  |  |
| 2024-05-08 | 6 | 18 |  |  |  |
| 2024-05-09 | 6 | 14 |  |  |  |
| 2024-05-10 | 1 | 2 |  |  | one reading contradicts another |
| 2024-05-18 | 1 | 30 |  |  |  |
| 2024-05-19 | 5 | 18 |  |  |  |
| 2024-06-02 | 5 | 111 |  | 48 |  |
| 2024-06-06 | 1 | 5 |  | 5 |  |
| 2024-07-08 | 9 | 22 |  | 10 | HAL: at least |
| 2024-07-15 | 2 | 9 |  | 7 |  |
| 2024-07-31 | 8 | 28 |  | 34 |  |
| 2024-08-05 | 9 | 40 |  | 29 |  |
| 2024-08-12 | 5 | 0.8 |  | 1 |  |
| 2024-08-12, early | 7 | 74 |  | 34 |  |
| 2024-08-29 | 5 | 27 |  | 36 |  |
| 2024-10-05 | 2 | 25 |  | 29 | one reading contradicts another |
| 2024-10-07 | 1 | 0.6 |  | 0.0 |  |
| 2024-10-15 | 12 | 66 | 25 | 89 |  |
| 2024-10-16 | 1 | 7 |  | 5 | one reading contradicts another; HAL: at least |
| 2024-10-20 | 1 | 62 |  | 42 |  |
| 2024-10-21 | 13 | 17 | 9 | 36 | HAL: one reading contradicts another |
| 2024-10-21, early | 5 | 62 |  | 42 |  |
| 2024-10-22, early | 3 | 17 | 9 | 36 | HAL: one reading contradicts another |
| 2024-10-23 | 2 | 14 |  | 62 |  |
| 2024-10-30 | 1 | 4 |  | 8 | one reading contradicts another |
| 2024-12-01 | 1 | 19 | 7 | 29 |  |
| 2025-03-22 | 9 | 12 |  | 9 | one reading contradicts another |
| 2025-04-03 | 2 | 4 | 4 | 39 |  |
| 2025-04-30 | 1 | 7 |  | 0.0 | HAL: no rain reported |
| 2025-05-01 | 6 | 20 |  | 13 |  |
| 2025-05-13 | 2 | 35 |  | 41 | one reading contradicts another |
| 2025-05-16 | 2 | 12 |  | 31 | HAL: at least |
| 2025-05-17 | 2 | 34 |  | 42 |  |
| 2025-05-19 | 4 | 37 |  | 47 |  |
| 2025-05-19, early | 12 | 104 |  | 78 | impossible value dropped; at least |
| 2025-05-20 | 8 | 14 |  | 6 | HAL: at least |
| 2025-07-21 | 1 | 12 |  | 14 |  |
| 2025-08-03 | 1 | 45 |  | 17 |  |
| 2025-08-10 | 3 | 16 |  | 13 | HAL: at least |
| 2025-09-01 | 1 |  |  | 0.0 | no value; HAL: no rain reported |
| 2025-09-03 | 1 | 33 |  | 16 |  |
| 2025-09-18 | 1 | 71 |  | 27 |  |
| 2025-10-03 | 2 | 0.8 |  | 1 |  |
| 2025-10-08 | 1 | 0.0 |  | 5 |  |
| 2026-04-29 | 6 | 0.0 |  |  | no rain reported |
| 2026-05-01 | 2 | 0.0 |  | 0.0 | no rain reported; HAL: no rain reported |
| 2026-05-18 | 4 | 26 |  | 0.0 | HAL: no rain reported |
| 2026-05-19, early | 1 | 26 |  | 0.0 | HAL: no rain reported |
| 2026-05-21 | 3 | 58 |  | 0.0 | HAL: no rain reported |
| 2026-05-26 | 1 | 0.0 |  | 0.0 | no rain reported; HAL: no rain reported |
| 2026-05-28 | 1 | 0.0 |  | 0.0 | no rain reported; HAL: no rain reported |
| 2026-05-29 | 7 | 0.0 |  | 0.0 | no rain reported; HAL: no rain reported |
| 2026-06-02 | 1 |  |  |  | no value |
| 2026-06-12 | 4 |  |  |  | no value |
| 2026-06-13 | 2 |  |  |  | no value |
| 2026-09-15 | 20 |  |  |  | no value |
| 2026-09-16, early | 1 |  |  |  | no value |
| 2026-09-22 | 1 |  |  |  | no value |
| 2026-09-22, early | 1 |  |  |  | no value |
| 2026-09-29 | 2 |  |  |  | no value |
| 2026-09-29, early | 1 |  |  |  | no value |
| 2026-09-30 | 4 |  |  |  | no value |
| 2026-10-01 | 1 |  |  |  | no value |
| 2026-10-05 | 14 |  |  |  | no value |
| 2026-10-06, early | 6 |  |  |  | no value |
| 2026-10-15 | 5 |  |  |  | no value |
| 2026-10-16 | 1 |  |  |  | no value |
| 2026-11-06 | 3 |  |  |  | no value |
| 2026-11-24 | 1 |  |  |  | no value |
