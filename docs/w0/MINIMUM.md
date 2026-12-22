# The minimum, fixed before counting

Fixed on 22 December 2026, before any source of records was opened for this project. The time of the commit
that adds this file is the proof. **It may not be changed once counting has begun.**

## The two bars

### Bar 1: a map with a rain rule. Every line must pass

Count usable records dated 2014 to 2025. A near miss is a miss.

1. **Stretches:** at least **30** road stretches, each reported in at least 3 different storms, in at least 2
   different years.
2. **Deeper stretches:** at least **15** of those 30 reported in at least 5 different storms.
3. **Storms:** at least **70** different storms in all on the stretches of line 1.
4. **Held-back storms:** at least **35** of those storms in the held-back years.
5. **Years:** those storms fall in at least 8 of the 12 years, at least 4 of them held back. No single year
   supplies more than a third of the storms.
6. **Rain check, done last:** if more than 2 in 5 usable records fall on days with under 10 mm at the gauge, or
   with no usable gauge value, the gauge does not see the storms that matter, and there is no rain rule.
   Otherwise drop those records. Lines 1 to 5 must still pass.

**Held-back years: 2014, 2016, 2018, 2020, 2022, 2024.** Chosen from the number of rain days alone. Nobody
looks for a rain pattern in those years until the rule is written down.

### Bar 2: a map of records only, with no rain rule and no rain threshold. Every line must pass

1. At least **20** road stretches, each reported in at least 3 different storms, in at least 2 different years.
2. At least **20** different storms in all on those stretches.
3. Those storms fall in at least 5 different years.
4. No single storm supplies more than a quarter of the records on those stretches.

**Below bar 2 it is no-go as a public map.** A short note of what was found is then the honest result.

## What counts as one record

**One stretch in one storm.** It needs all five:

1. **Place:** a named road, junction, underpass or flyover that can be put on the map to within about 500 m from
   the source's own words. An area name, "near X" with no road, or a long road with no locator is logged as
   vague and not counted.
2. **Date:** the calendar day the water was on the road, stated by the source or plain from it. A publication
   date alone, a month or "every monsoon" does not count.
3. **Event:** the source says water stood on or covered the road. "Flood-prone", a forecast, a traffic jam, flooded
   homes or a drain complaint alone does not count. An undated official list gives no records.
4. **Source:** a public page we may read and cite, with a link that opens. If the site's terms or `robots.txt`
   keep us out, it does not count.
5. **Cause:** rain, not a burst main or another named cause.

## How to count and merge

1. Work without looking at the rain. One line for each report: place, date, link.
2. **Same place:** two names for one junction, or two points on one road within 500 m, are one stretch. If unsure,
   treat them as one.
3. **Same storm:** calendar dates with reports that follow one another with no report-free day between, anywhere in
   the city, are one storm, even over several days.
4. Any number of articles on one stretch in one storm is one record. Keep all the links.
5. **Rebuilt drains:** if a source dates drain works at a stretch, before and after are two stretches.
6. Report usable, vague and undated totals apart, by stretch and by year.
7. Freeze the count, then join the rain. A report on day D takes the gauge total from 08:30 on D to 08:30 the next
   day. If the source says the water was there before 08:30, it takes the total ending that morning. Never pick
   whichever fits better.

## Why these numbers

**The storm is what counts, not the report.** One storm that floods 20 roads is still one test of a rain rule.

- **70 storms, half held back.** In made-up cities where rain does drive flooding, this is the smallest round number
  at which a rain rule beats each baseline of the brief at least 80% of the time in three of four main cases.
  With 40 storms, it beats both baselines only 34 to 69% of the time.
- **30 stretches** give any share, such as "half are on low ground", to within about 18 points either way. More
  stretches barely help the rain test.
- **15 stretches with 5 storms** is a judgement. Below 5 storms, a sentence about rain at one stretch means little:

| Storms at one stretch | Chance that the next one comes with less rain than any before |
|---|---|
| 3 | 1 in 4 |
| 5 | 1 in 6 |
| 9 (the brief's example) | 1 in 10 |

- **3 storms, not 2, for a repeat place.** If 100 reports fell by luck over 550 roads, about 13 roads would reach
  2 storms, but only about 2 would reach 3. With 200 or more records luck grows, so the page must then show the
  luck figure beside the real one.
- **Lines 2 to 4 of bar 2** are judgements about usefulness.

The numbers come from `minimum.py` (made-up cities, fixed seed, under a minute). Its only real input is the number of
rain days per year at the city gauge, from NOAA's open [GHCNh archive](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly),
screened. How well the gauge tells the rain at a spot, when a road floods and how the press reports are
**assumptions**, named in the script.

## What even bar 1 would not support

- **"This road floods at X mm."** Only: "reports here have come with these readings at the gauge".
- **Proof that rain causes the pattern.** If newspapers simply write more when the gauge reads high, a rule can win
  without rain mattering. It did so 58% of the time in the made-up cities. The rule predicts reports, not floods.
- A road called safe, a ranking of the worst roads, a depth, a time or a forecast.
- Rain over 3 hours, as in the brief's example. These numbers are for 24-hour totals. A 3-hour rule needs its own
  check, and reports with a time of day.
- Rain in 2026. The gauge file is almost empty for that year. Records of 2026 are counted, but apart.

## How it was kept independent

The chat had already seen some counts in the flood simulator's survey, so it did not set these numbers itself. Three
agents who were told to look at no record, no list and no survey each proposed a minimum. A fourth, equally blind,
attacked the three, re-ran their calculations and fixed the final rule. All four stated that they knew no counts. The
chat checked that the script reproduces, and changed nothing in the rule.

The proposals disagreed. For bar 1 they asked for 40, 60 and 100 storms, and for 20, 30 and 50 stretches. The judge
found 40 too easy, because it fails against the "low ground" baseline, and 100 safer but not needed.

The strictest choice is the merging rule for storms. It joins back-to-back days into one, which the simulation does
not do, so the count is held to a slightly harder standard than the calculation.
