# The count, frozen before any rain was looked at

Frozen on 22 December 2026. `MINIMUM.md` has the bars, `COUNTING.md` the rulings, both committed earlier.

## How it was done

1. Ten readers searched the permitted sites, by year and by site: about 850 pages.
2. Three other readers opened each page again and judged every place on it, with a map.
3. Spots were given one name by hand, and dates were merged into storms, by script (`w0/count.py`).
4. Four more readers read a random 74 pages **blind**, without seeing what had been recorded.

The row files stay out of this public repository, because many rows come from sites whose terms the owner has still to
rule on (class B). The owner has the list. SHA-256 of the three frozen files:

```
7c802b1367b50cf91c03f517140bbf8306b525aa0a3b1a0ece9efd4fbde771f8
93347c19ade8dc95fedcbedec4f2e75357fa17d1fded86a8e9ef312a1c1a2ecf
b337f3becb1033243599b35d7e21b22f3f425cdb05449bd8a95aadc708deddd7
```

## Against the bars, 2014 to 2025

"By hand" follows the minimum's wording. "By distance" joins any two points within 500 m. The harsher answer stands.

| | Bar 1 needs | Bar 2 needs | A and B, by hand | A and B, by distance | A only, by hand | A only, by distance |
|---|---|---|---|---|---|---|
| Spots with 3 or more storms, in 2 or more years | 30 | 20 | 35 | 35 | 18 | 22 |
| Of those, with 5 or more storms | 15 | - | 16 | 17 | 6 | 7 |
| Storms on those spots | 70 | 20 | 64 | 66 | 29 | 31 |
| Of those, in held-back years | 35 | - | 31 | 31 | 14 | 15 |
| Years with such storms | 8 | 5 | 11 | 11 | 5 | 6 |
| Held-back years among them | 4 | - | 6 | 6 | 2 | 3 |
| Largest share of storms from one year | 33% | - | 27% | 26% | 38% | 35% |
| Largest share of records from one storm | - | 25% | 7% | 7% | 8% | 9% |
| **Bar 1,** before the rain check |  |  | **fail** | **fail** | **fail** | **fail** |
| **Bar 2** |  |  | **pass** | **pass** | **fail** | **pass** |

**With both classes, bar 2 is passed and bar 1 is missed. With class A alone, bar 2 is missed by the harsher count.**

In all: 315 records at 113 spots in 77 storms with both classes, and 158 records at 82 spots in 41 storms with class A alone.

## By year, both classes

A row is one place on one page. A record is one spot in one storm.

| Year | Usable rows | Vague place | No date | Fails for another reason | Records | Storms | Records, A only |
|---|---|---|---|---|---|---|---|
| 2014 (held back) | 1 | 2 | 0 | 0 | **1** | 1 | 1 |
| 2015 | 1 | 14 | 0 | 1 | **1** | 1 | 1 |
| 2016 (held back) | 1 | 16 | 0 | 3 | **1** | 1 | 0 |
| 2017 | 7 | 58 | 4 | 9 | **7** | 7 | 1 |
| 2018 (held back) | 1 | 9 | 1 | 8 | **1** | 1 | 0 |
| 2019 | 1 | 4 | 0 | 5 | **1** | 1 | 1 |
| 2020 (held back) | 3 | 31 | 3 | 9 | **3** | 1 | 0 |
| 2021 | 8 | 43 | 7 | 27 | **4** | 4 | 1 |
| 2022 (held back) | 85 | 195 | 20 | 27 | **52** | 11 | 12 |
| 2023 | 103 | 109 | 13 | 27 | **66** | 17 | 46 |
| 2024 (held back) | 185 | 225 | 13 | 57 | **119** | 18 | 69 |
| 2025 | 112 | 162 | 40 | 47 | **59** | 14 | 26 |
| 2026 | 146 | 140 | 29 | 17 | **93** | 15 | 43 |

**2014 to 2021 is almost empty.** That is where the closed sites and the state's reports would matter, not proof of fewer
floods. 2026 is counted apart, as the minimum says.

## By spot, 3 or more storms, 2014 to 2025

"Reported in", never "flooded only in". This is not a ranking of the worst roads.

| Spot | Storms | By year | Storms, A only |
|---|---|---|---|
| Shivananda Circle and underpass | **22** | 2017: 2, 2020: 1, 2022: 6, 2023: 6, 2024: 5, 2025: 2 | 6 |
| Okalipuram underpass | **20** | 2018: 1, 2020: 1, 2022: 6, 2023: 4, 2024: 7, 2025: 1 | 6 |
| Hebbal flyover | **13** | 2020: 1, 2023: 1, 2024: 10, 2025: 1 | 10 |
| Silk Board junction | **11** | 2016: 1, 2022: 3, 2023: 1, 2024: 3, 2025: 3 | 5 |
| Anil Kumble Circle, MG Road | **9** | 2021: 1, 2022: 1, 2023: 2, 2024: 4, 2025: 1 | 4 |
| Panathur railway underpass | **9** | 2023: 4, 2024: 3, 2025: 2 | 6 |
| Anand Rao Circle and underpass | **8** | 2014: 1, 2022: 5, 2023: 1, 2025: 1 | 2 |
| Nagawara junction and flyover | **8** | 2022: 1, 2023: 1, 2024: 6 | 4 |
| KR Circle and underpass | **7** | 2022: 2, 2023: 2, 2024: 1, 2025: 2 | 3 |
| Mekhri Circle | **6** | 2022: 2, 2023: 1, 2024: 1, 2025: 2 | 4 |
| Kogilu Cross | **5** | 2021: 1, 2023: 1, 2024: 1, 2025: 2 | 2 |
| Nayandahalli junction | **5** | 2017: 1, 2022: 2, 2023: 1, 2025: 1 | 3 |
| Outer Ring Road at Ecospace | **5** | 2022: 2, 2023: 1, 2024: 1, 2025: 1 | 3 |
| Outer Ring Road at Kasturi Nagar | **5** | 2023: 3, 2024: 1, 2025: 1 | 5 |
| Town Hall and Corporation Circle | **5** | 2022: 3, 2025: 2 | 2 |
| Windsor Manor underpass | **5** | 2022: 1, 2023: 1, 2024: 3 | 3 |
| Ballari Road at Hunasamaranahalli | **4** | 2024: 3, 2025: 1 | 3 |
| Ballari Road, Sanjaynagar Cross to CBI flyover | **4** | 2024: 4 | 2 |
| Bhadrappa Layout / Devinagar railway underpass | **4** | 2023: 1, 2024: 3 | 3 |
| Cantonment railway underpass | **4** | 2023: 2, 2024: 2 | 3 |
| Hosur Road at Rupena Agrahara | **4** | 2023: 1, 2024: 1, 2025: 2 | 4 |
| Hosur Road at Veerasandra | **4** | 2015: 1, 2024: 1, 2025: 2 | 1 |
| Mysuru Road at Gali Anjaneya temple | **4** | 2022: 1, 2023: 1, 2024: 2 | 2 |
| Nrupathunga Road | **4** | 2022: 1, 2023: 3 | 0 |
| Sultanpet Main Road | **4** | 2022: 2, 2024: 2 | 1 |
| Cauvery Junction underpass (Magic Box) | **3** | 2023: 1, 2024: 2 | 0 |
| Domlur flyover | **3** | 2024: 1, 2025: 2 | 1 |
| Kalyan Nagar, Outer Ring Road | **3** | 2023: 1, 2024: 1, 2025: 1 | 2 |
| Kodigehalli railway underpass | **3** | 2021: 1, 2024: 2 | 2 |
| Kuvempu Circle, Outer Ring Road | **3** | 2023: 1, 2025: 2 | 1 |
| Madiwala underpass (Ayyappa temple) | **3** | 2024: 2, 2025: 1 | 2 |
| Mysuru Road at KR Market | **3** | 2024: 2, 2025: 1 | 1 |
| SJP Road | **3** | 2024: 2, 2025: 1 | 2 |
| Sakra Hospital Road | **3** | 2023: 1, 2024: 2 | 3 |
| Sankey Road underpass (Seven Ministers Quarters) | **3** | 2017: 1, 2023: 1, 2024: 1 | 2 |
| Varthur Kodi junction | **3** | 2023: 1, 2024: 1, 2025: 1 | 2 |

Another 26 spots have 2 storms and 51 have 1.

## How far to trust it

- **Blind check:** of 90 sampled rows, 73 (81%) were confirmed on place, day and water. Of the other 17, the blind
  reader doubted the exact day in 8, the exact place in 7 and the water on the road in 2. No reader found a report
  that was plainly false. The blind readers had no map, so some of the 7 were settled by the map before.
- **If one row in five is wrong:** dropping a random 19% of rows, or of pages, 1,000 times, bar 2 was passed every time
  (usually 30 spots, rarely under 26). Bar 1 was never passed.
- **Without police lines of the form "X towards Y":** 29 spots, 60 storms. Bar 2 still passes.
- **Without the largest site** (Asianet's Kannada edition): 24 spots, 46 storms. **Without all of Asianet:** 22 spots, 40
  storms. Bar 2 still passes, narrowly.
- **Without rows marked as agency text:** 33 spots. Bar 2 still passes.
- **Most records rest on one site.** Only 76 of the 315 are reported by two or more.
- **Luck.** There are more than 200 records, so the minimum asks for this figure: if they fell evenly by chance over 550 roads,
  about 11 roads would reach 3 storms. The count has 35. Chance is not even in truth: busy roads get more reports. So a spot with
  exactly 3 storms says little. Those with 5 or more are far beyond luck.
- **Completeness.** Two separate searches overlapped enough to suggest that nearly all pages on the permitted sites were found
  for 2022, about nine in ten for 2024, and about three in four for 2023 and 2025. This says nothing about the closed sites.
- **Repairs.** No drain work at these spots had a date good enough to split a record before 2026. Undated works
  are known at some, such as Panathur and Okalipuram.
