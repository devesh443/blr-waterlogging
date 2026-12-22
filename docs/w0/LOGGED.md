# Logged: what it does, what it does not, and what would be new

[Logged](https://github.com/achyuta0001/Logged) was read on 22 December 2026 as published on GitHub (last change
24 October 2026). Its code, data and page text were read. Its tests were not run and its map was not seen drawn.

## What it is

A live 3D flood model and travel adviser for Bengaluru Urban. News records are a side layer: 126 spots, 213 dated
report rows, about 97 articles.

## Point by point

| What our brief asks for | Logged | Notes |
|---|---|---|
| Evidence for each record | Partly | Every report has a date and a link. The page shows only the newest three. The date is mostly the article's, not the flood's |
| How often reported, in which years | Partly | A count, and the first and last year. Not each year |
| How much rain it took, with uncertainty | **No** | One figure per *type* of place (underpass, junction, road), in the model's own rain. The page words it as the level that has waterlogged "this spot before" |
| Rainy days with no report | **No** | Not shown. Its test report says openly that most waterlogging goes unreported |
| How precisely each place is known | **No** | Vague names are filtered out, but nothing marks precision |
| Written rule for merging | Partly | Merges reports within 2 days *per spot*. Has no city-wide storm, so one evening at ten places looks like ten events |
| Dates of drain works | **No** | |
| Test on years held back | **No** | Holds back alternate days. 14 of its 31 test days sit next to a training day. It catches 53% of reported spot-days, and 3% of its flags had a report |
| Two simple baselines | **No** | |
| Context from open terrain | **Yes** | Far beyond our plan |
| Speaks only of the past | **No** | It gives live levels, depths and travel advice, and says it is not an official warning |

A student project, [WaterLoggingLog](https://github.com/Varnika2306/WaterLoggingLog), already did a held-back period
and simple baselines, but for **wards**, using complaints.

## Can we use its records?

**Not as they are.**

- 190 of the 213 reports link to two news sites that ask AI readers to stay out, so we cannot check them.
- Of the 18 reports we could open, 7 met our rules, and 4 were plainly wrong or misleading.
- If all 190 were right, they would add at most 73 records at 39 places in 27 storms (2014 to 2025).

Errors we could verify in its data:

| Where | What |
|---|---|
| KR Circle, 26 May 2023 | A follow-up article counted as a flood. The flood was on 21 May |
| HBR Layout, 18 May 2022 | The source says 17 May |
| Nine articles | Each filed under two or more dates |
| Mekhri Circle, Electronic City flyover, Marathahalli bridge | Each appears as two spots |
| NC Colony | About 4.6 km from the road its source names |

The owner could offer these corrections to Logged's author. We have not contacted anyone.

## What would be new here

Not new: a map of news-reported spots with dates, links and counts. Not new: terrain, or the remark that "unreported is
not dry".

New, as far as we could find:

1. **The day the water was on the road,** kept apart from the day of the article.
2. **How precisely each place is known.**
3. **Counting by storm,** city-wide, not by article or by spot.
4. **Gauge rain beside each past report,** with its uncertainty, next to rainy days with no report.
5. **Dated drain works,** never pooled across.
6. **For road spots, a test on whole held-back years** against both baselines.
7. **A page that speaks only of the past.**

**If only the records map is built, points 4 and 6 shrink or go.** What is left is a cleaner, checked record. Useful, but a
smaller step than the brief hoped for.
