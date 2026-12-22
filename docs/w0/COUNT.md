# The count

**Research prototype. Not an official warning.** "Reported" never means "flooded only then", and no report never means no
water.

The rows were frozen on 22 December 2026 (commit a449103), before any rain was looked at. An independent review then found
errors in how they were added up. This page has the corrected figures. The bars are in `MINIMUM.md`, the rulings in
`COUNTING.md`.

## How it was done

1. Ten readers searched the permitted sites, by year and by site. They found rows on about 850 pages.
2. Three other readers opened each permitted page again and judged the places on it, with a map.
3. Spots were given one name by hand, and dates were merged into storms, by script (`w0/count.py`).
4. Four more readers read a random 74 pages **blind**, without seeing what had been recorded.
5. Three reviewers tried to break the result, one of them with their own code.

**A storm** here is one or more days in a row with a usable report somewhere in the city. **A record** is one spot in one storm.

The row files are not in this public repository. The owner has the list. SHA-256 of the three frozen files:

```
7c802b1367b50cf91c03f517140bbf8306b525aa0a3b1a0ece9efd4fbde771f8
93347c19ade8dc95fedcbedec4f2e75357fa17d1fded86a8e9ef312a1c1a2ecf
b337f3becb1033243599b35d7e21b22f3f425cdb05449bd8a95aadc708deddd7
```

## Against the bars, 2014 to 2025

Class A: no terms found against our use. Class B: the terms allow "personal" or "non-commercial" use. "By hand" follows the
minimum's wording. "By distance" joins any two points within 500 m. The harsher answer stands.

| | Bar 1 needs | Bar 2 needs | A and B, by hand | A and B, by distance | A only, by hand | A only, by distance |
|---|---|---|---|---|---|---|
| Spots with 3 or more storms, in 2 or more years | 30 | 20 | 32 | 32 | 15 | 18 |
| Of those, with 5 or more storms | 15 | - | 14 | 15 | 5 | 6 |
| Storms on those spots | 70 | 20 | 64 | 66 | 26 | 27 |
| Of those, in held-back years | 35 | - | 31 | 31 | 13 | 13 |
| Years with such storms | 8 | 5 | 11 | 11 | 5 | 5 |
| Held-back years among them | 4 | - | 6 | 6 | 2 | 2 |
| Largest share of storms from one year | 33% | - | 27% | 26% | 42% | 41% |
| Largest share of records from one storm | - | 25% | 7% | 8% | 8% | 8% |
| **Bar 1,** before the rain check |  |  | **fail** | **fail** | **fail** | **fail** |
| **Bar 2** |  |  | **pass** | **pass** | **fail** | **fail** |

In all: 302 records at 115 spots in 77 storms with both classes, and 142 records at 80 spots in 37 storms with class A alone.

**Class A with Asianet's two sites, and no other class B site: 28 spots, 52 storms. Bar 2 passes.**

## What was corrected after the freeze

The rows did not change. How they are added up did, by rules fixed before the count. The rain had been seen by then, so each
change is listed. **None raised the number of qualifying spots or storms, and most lowered it.** The answer
for each class stays the same. (Class A "by distance" went from pass to fail. By hand it had failed already.)

| Correction | Rule |
|---|---|
| newsfirstprime.com moved from class A to C. It names terms of use that cannot be found to read | `COUNTING.md`: terms that could not be read mean class C |
| Two more sites moved, urbanacres.in to C and ddnews.gov.in to B. Records of 2026 only | `COUNTING.md` |
| Three rows of one page dropped. The page has no date | `MINIMUM.md`: a date is needed |
| Four spots taken out of a wider group, because they lie over 500 m from the rest | `MINIMUM.md`: 500 m on one road |
| Storms for class A now come from all sites. A day reported only on a class B site had split one storm in two | `MINIMUM.md`: "anywhere in the city" |

At the freeze, A and B had 35 spots and 64 storms, and class A had 18 spots and 29 storms.

## By year, both classes

A row is one place on one page.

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
| 2022 (held back) | 85 | 195 | 20 | 27 | **52** | 11 | 11 |
| 2023 | 103 | 109 | 13 | 27 | **66** | 17 | 46 |
| 2024 (held back) | 175 | 222 | 16 | 55 | **117** | 18 | 66 |
| 2025 | 98 | 150 | 33 | 39 | **48** | 14 | 14 |
| 2026 | 132 | 122 | 26 | 16 | **91** | 14 | 32 |

**2014 to 2021 is almost empty.** The closed sites and the state's reports would matter there. It is not proof of fewer floods.
2026 is counted apart, as the minimum says.

## By spot, 3 or more storms, 2014 to 2025

In order of name. More storms can simply mean more reporters.

| Spot | Storms | By year | Storms, A only |
|---|---|---|---|
| Anand Rao Circle and underpass | 7 | 2014: 1, 2022: 5, 2023: 1 | 1 |
| Anil Kumble Circle, MG Road | 9 | 2021: 1, 2022: 1, 2023: 2, 2024: 4, 2025: 1 | 4 |
| Ballari Road at Hunasamaranahalli | 4 | 2024: 3, 2025: 1 | 3 |
| Ballari Road, Sanjaynagar Cross to CBI flyover *(one year only, so not in the 32)* | 4 | 2024: 4 | 2 |
| Bhadrappa Layout / Devinagar railway underpass | 4 | 2023: 1, 2024: 3 | 3 |
| Cantonment railway underpass | 4 | 2023: 2, 2024: 2 | 3 |
| Cauvery Junction underpass (Magic Box) | 3 | 2023: 1, 2024: 2 | 0 |
| Hebbal flyover | 13 | 2020: 1, 2023: 1, 2024: 10, 2025: 1 | 10 |
| Hosur Road at Rupena Agrahara | 4 | 2023: 1, 2024: 1, 2025: 2 | 4 |
| Hosur Road at Veerasandra | 4 | 2015: 1, 2024: 1, 2025: 2 | 1 |
| KR Circle and underpass | 6 | 2022: 2, 2023: 2, 2024: 1, 2025: 1 | 2 |
| Kodigehalli railway underpass | 3 | 2021: 1, 2024: 2 | 1 |
| Kogilu Cross | 4 | 2021: 1, 2023: 1, 2024: 1, 2025: 1 | 1 |
| Kuvempu Circle, Outer Ring Road | 3 | 2023: 1, 2025: 2 | 1 |
| Madiwala underpass (Ayyappa temple) | 3 | 2024: 2, 2025: 1 | 2 |
| Mekhri Circle | 5 | 2022: 2, 2023: 1, 2024: 1, 2025: 1 | 3 |
| Mysuru Road at Gali Anjaneya temple | 4 | 2022: 1, 2023: 1, 2024: 2 | 2 |
| Mysuru Road at KR Market | 3 | 2024: 2, 2025: 1 | 1 |
| Nagawara junction and flyover | 7 | 2022: 1, 2023: 1, 2024: 5 | 3 |
| Nayandahalli junction | 5 | 2017: 1, 2022: 2, 2023: 1, 2025: 1 | 2 |
| Nrupathunga Road | 4 | 2022: 1, 2023: 3 | 0 |
| Okalipuram underpass | 18 | 2018: 1, 2020: 1, 2022: 6, 2023: 4, 2024: 6 | 4 |
| Outer Ring Road at Ecospace | 5 | 2022: 2, 2023: 1, 2024: 1, 2025: 1 | 2 |
| Outer Ring Road at Kasturi Nagar | 5 | 2023: 3, 2024: 1, 2025: 1 | 5 |
| Panathur railway underpass | 9 | 2023: 4, 2024: 3, 2025: 2 | 6 |
| SJP Road | 3 | 2024: 2, 2025: 1 | 2 |
| Sakra Hospital Road | 3 | 2023: 1, 2024: 2 | 3 |
| Sankey Road underpass (Seven Ministers Quarters) | 3 | 2017: 1, 2023: 1, 2024: 1 | 2 |
| Shivananda Circle and underpass | 21 | 2017: 2, 2020: 1, 2022: 6, 2023: 6, 2024: 5, 2025: 1 | 5 |
| Silk Board junction | 11 | 2016: 1, 2022: 3, 2023: 1, 2024: 3, 2025: 3 | 5 |
| Sultanpet Main Road | 4 | 2022: 2, 2024: 2 | 1 |
| Town Hall and Corporation Circle *(one year only, so not in the 32)* | 3 | 2022: 3 | 0 |
| Varthur Kodi junction | 3 | 2023: 1, 2024: 1, 2025: 1 | 2 |
| Windsor Manor underpass | 5 | 2022: 1, 2023: 1, 2024: 3 | 3 |

Another 25 spots have 2 storms and 56 have 1.

## How far to trust it

- **Blind check:** of 90 sampled rows, 73 (81%) were confirmed on place, day and water. For the other 17, the blind reader
  doubted the exact day in 8, the exact place in 7 and the water on the road in 2. Those are doubts. None was shown to
  be false. The blind readers had no map. The two rows doubted for the water have since been dropped.
- **If one row in five is wrong:** dropping a random 19% of rows, or of pages, 1,000 times, bar 2 passed every time (usually
  27 or 28 spots, never under 21). Bar 1 never passed. This tests scattered errors, not errors that sit on one site.
- **It leans on one publisher.** Without Asianet's Kannada edition: 21 spots, and bar 2 just passes. **Without both Asianet sites: 19
  spots, and bar 2 fails.**
- **Most records rest on one site.** Only 73 of the 302 are reported by two or more.
- **Without lines of the form "X towards Y", "from X to Y" or "between X and Y":** 27 spots, 60 storms. Bar 2 passes.
- **Without rows marked as agency text:** 30 spots, 61 storms. Bar 2 passes.
- **If days with only a vague report also join storms:** 32 spots, 60 storms. The verdicts are the same.
- **Luck.** With more than 200 records, the minimum asks for this figure. If the records fell evenly by chance over 550 roads,
  about 10 roads would reach 3 storms. The count has 34, of which 32 are in two or more years. Chance is not even in truth: busy
  roads get more reports. So a spot with exactly 3 storms says little.
- **Completeness.** Two separate searches overlapped enough to suggest that nearly all pages on the permitted sites were found
  for 2022, about nine in ten for 2024, and about three in four for 2023 and 2025. This says nothing about the closed
  sites.
- **Repairs.** No drain work at these spots had a date good enough to split a record before 2026. Undated works are known at some,
  such as Panathur and Okalipuram.
- **Spot names** were matched by one reader. Some near pairs were left apart, such as Khoday Circle and Anand Rao Circle.
  Joining them would not change a verdict.
