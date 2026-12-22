# Stage W0: go or no-go

22 December 2026. **Research prototype. Not an official warning.**

## The answer

| Question | Answer |
|---|---|
| A map with a rain rule ("this road is reported after X mm")? | **No-go.** Bar 1 is missed |
| A map of the records alone, with no rain threshold? | **Go, on one condition:** the owner accepts sites that allow only "personal" or "non-commercial" use (class B) |
| The same map, from the clear sites alone (class A)? | **No-go.** 18 spots where the minimum asks for 20. A near miss is a miss |

The minimum was fixed and committed before counting (`MINIMUM.md`) and was not changed.

| 2014 to 2025 | Bar 1 needs | Bar 2 needs | Classes A and B | Class A alone |
|---|---|---|---|---|
| Spots reported in 3 or more storms, over 2 or more years | 30 | 20 | **35** | **18** |
| Of those, in 5 or more storms | 15 | | 16 | 6 |
| Storms on those spots | 70 | 20 | **64** | 29 |
| Of those, in held-back years | 35 | | **31** | 14 |
| Years with such storms | 8 | 5 | 11 | 5 |
| Largest share of records from one storm | | 25% | 7% | 8% |

After the rain check, which drops records on days with under 10 mm at the gauge, classes A and B keep 32 spots and 48 storms, 23 held
back. Bar 1 is then further off. Bar 2 still passes.

## What the records are

- **315 records at 113 spots in 77 storms,** from 252 news pages on 37 sites. `COUNT.md` has them by spot and year.
- **94% of them are from 2022 to 2025.** 2014 to 2021 has 19 records. The map would really be about four years.
- **News is nearly the only source.** Official documents we could read gave one doubtful record. `SOURCES.md` lists every
  kind.
- **More places were too vague than usable:** 868 vague rows against 508 usable ones.
- **The reading holds up, but is not perfect.** Four blind readers confirmed 73 of 90 sampled rows (81%). They doubted
  the exact day or spot of most others. With that share of rows removed at random, bar 2 passed in all of 1,000
  trials.
- **Three in four records rest on a single site.** One site, Asianet's Kannada edition, carries over a third.

## What the map could say, and could not

It could say: *"This underpass was reported waterlogged in 9 storms between 2023 and 2025. Here are the reports. It may have
flooded at other times without a report."*

It could not say how much rain it takes, that a road is safe, or which road is worst.

**Is it worth doing?** Logged already shows a map of news-reported spots with dates and links. What this one would add:
checked flood days, stated precision, counting by storm, gauge rain beside each report, and no live alerts (`LOGGED.md`). That is a
modest gain. **The larger prize is the closed records,** and asking for them costs only letters.

## What would change the answer

| If this happens | Then |
|---|---|
| The owner, or a lawyer, says class B may not be used | The records map becomes **no-go**, unless two more spots with 3 storms are found on clear sites |
| KSNDMC shares its dated reports of 2013 to 2020 | They fall in the empty years. **The likeliest way to pass bar 1.** With its gauges, a rain rule would also rest on rain near the spot |
| The traffic police share their log with true dates | Exact places for 2024 and 2025. More spots, but the same years: it does not fill 2014 to 2021 |
| A person reads the closed newspapers in a browser | Could add 2014 to 2021 without any agency. Slow. How much is not known |
| Logged's 190 closed reports are all right | They hold only 13 records from 2014 to 2021. **Not enough for bar 1** |
| The posts of the traffic police on X are bought | Could be the largest source of all. Needs an account, an agreement and money. The number of posts is not known |

`CLOSED_RECORDS.md` says who holds what.

## Limits of this stage

- This is a reading of what is open to an AI reader. Most of the city's reporting is not.
- Class A means "no terms found against it". It is not permission.
- Parliament, the national auditor, the city corporation and KSNDMC sites could not be read. A dated table may sit there.
- Spot names were matched by hand, by one reader. A stricter, automatic merge gives the same answer for A and B, but passes
  class A at 22 spots. The harsher answer was fixed beforehand as the one that stands.
- The even years were held back for a rain test. Their event rain is now printed in `RAIN.md`, so a future rule needs new
  test years.

## Recommendation

1. **Send the requests first:** the traffic police and KSNDMC.
2. **Decide on class B.** It decides whether the records map can go ahead at all.
3. **If class B is accepted, start W1 for the records map,** with no rain threshold and with the luck figure on the page.
   Rain may be shown beside a report as "the gauge read", never as a limit.
4. **Do not start a rain rule.** Come back to it if KSNDMC's reports arrive, with a new minimum fixed first.
