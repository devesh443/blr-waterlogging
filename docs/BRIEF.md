# Project brief: where Bengaluru's roads waterlog, and in how much rain

A separate project from the flood simulator. It starts after the simulator's Bengaluru
survey (Chat 6) has delivered stages S2 and S3, because those answer this brief's first
question.

## What it is

A public map of the road stretches in Bengaluru that waterlog, built from dated records
of past waterlogging and from rainfall. For each stretch it says three things:

1. Where it is, and the evidence: every record, with its date and a link to its source.
2. How often it has been reported, and in which years.
3. How much rain it has taken, as far as the records can tell, with the uncertainty.

Example of the claim it aims to support: "This stretch of Hosur Road was reported
waterlogged on 9 dates between 2017 and 2025. Every one followed more than X mm of rain
in 3 hours at the nearest open gauge. It was not reported on Y dates with that much rain."

## What it is not

- **Not a depth map.** No water depth on any road, and no time of flooding. Depth needs
  drain sizes and street-level ground heights, and neither is openly published.
- **Not a forecast and not a warning.** It describes the past. It never sends alerts.
  A false alarm that causes panic can be an offence under India's Disaster Management Act.
- **Not a physics simulation.** That is the flood simulator's job. This project is
  records and statistics.
- **Not about blame.** It states facts about places. It makes no claim about which
  agency, contractor or official is at fault.

## Why it is separate from the flood simulator

The simulator's hard part is physics. This project's hard part is evidence: finding
enough dated, located records, and being honest about what they can show. It shares no
code path with the solver. It does reuse three things: the rainfall sources and terrain
the survey found, the map page's approach, and the working rules.

## What is already known

From the flood simulator's survey, `docs/research/bengaluru/SURVEY.md` in the
`flood-sim` repo. Read it first; every statement there has its source.

- **Open rain is thin.** Two official gauges report every 3 hours. About 100 city gauges
  report every 15 minutes, but that record is not public.
- **One gauge cannot stand for the city.** On one storm the city station recorded about
  40 mm while a state alert gave 137 mm in the south-west.
- **Satellite rain did badly.** The two open satellite records tested missed most of the
  rain in four storms out of five.
- **The open gauge file has errors.** About 100 values exceed the city's 24-hour record,
  and one airport feed shows no rain in any row. Screen every value.
- **Drain lines exist as open map data; drain sizes do not.**
- **Open terrain** is 15 m to 30 m. It can show valleys and low areas, not streets.

## The question that decides everything: are there enough records?

Nobody has counted yet. Stage W0 does only that, and ends in go or no-go.

A record is: a place, a date, and a source we may cite. Candidate kinds of source, each
to be checked, not assumed:

- official lists of flood-prone locations, and official reports after a storm;
- court, audit and legislature documents;
- published papers;
- news reports that name places and dates;
- traffic advisories from official accounts, only if the platform's terms allow reading
  them the way we would.

Before counting, write down the minimum that makes the project worth doing: how many
stretches, with how many dated events each, over how many years, and why that is enough
to say anything about rainfall. Fix that number first. Then count.

## The traps

These decide whether the result is honest. Each needs a written rule before any analysis.

- **No report does not mean no water.** Busy roads and recent years get more reports.
  A stretch with no record may flood unseen. The map must say "reported", never "safe".
- **Reports are not independent.** Ten articles about one evening are one event.
- **Places are vague.** "Near Silk Board" is not a point. Record how precisely each
  place is known, and never sharpen it by guessing.
- **Rain at the gauge is not rain at the spot.** Carry that uncertainty into every
  result. If it swamps the answer, say so.
- **Things change.** A drain rebuilt in 2023 changes what the stretch can take. Keep
  dates of known works where a source gives them, and never pool across them silently.
- **Checking on what you fitted.** Any rule found in the records is tested on years
  that were held back, chosen before looking.

## Stages

| Stage | What | Done when |
|---|---|---|
| W0 Feasibility | Count usable records by kind of source, stretch and year | A written go or no-go against the minimum fixed beforehand |
| W1 Records | The dataset: one row per event at a stretch, with source, date, place and how precisely each is known | Every row traces to a link; duplicates merged by a written rule; a second pass by an independent checker agrees on a sample |
| W2 Rain | For each event and each non-event date, rain at the open gauges, screened | Every value traces to a file; the screening rules are written and tested |
| W3 Analysis | How often each stretch is reported at each level of rain, with uncertainty | Checked on held-back years against two simple baselines; results reported as they are |
| W4 Context | For each stretch, what open terrain says about why water collects there | Labelled as context, never as proof |
| W5 Map | A public page: stretches, evidence, rain, uncertainty | Every page carries "Research prototype. Not an official warning." |

The two baselines for W3: "a stretch floods as often as it has before, whatever the
rain", and "low ground floods, high ground does not". If the rain rule does not beat
both on the held-back years, the map shows the records and no rain rule.

## Rules

Take the flood simulator's `CLAUDE.md` as the base. The ones that matter most here:

- **Sources.** Open licences for any data that is copied. Single published facts may be
  cited with credit, with no copied text, tables or pictures. Record every source, its
  licence and how it was used.
- **Public pages only.** Never log in to, test or probe a government system. Open only
  addresses found on a page or in search results, never guessed ones. Do not collect
  from a site whose terms forbid it.
- **No personal data.** No names, faces, vehicle numbers or account names. A record
  keeps the place, the date and the link, nothing about who reported it.
- **No contact with agencies by a chat.** If data needs a request, the chat drafts it
  and the owner sends it.
- **Every number has a test or a cited source.** No invented thresholds.
- **Nothing in the running product may call an AI model.** AI may help find and read
  sources; every record it proposes is checked against the source by a second pass.
- **Report results as they are.** If the records cannot support a rain rule, say so.
- **Never put a password, token or key** in the repository, a log or a pull request.
- **Languages:** Python for the data and analysis, TypeScript for the page.

## Decisions for the owner before starting

1. The name, and whether the repository is private or public.
2. The span of years to cover.
3. Whether to ask the state disaster monitoring centre for 15-minute rain. It would
   change W2 and W3 more than anything else. The request can name the storms once W1
   exists.
4. Whether one chat does everything, or three share it: records, rain and analysis,
   and the map. One chat is enough for W0.

## First session for the chat that starts this

1. Read this brief and the survey it points to, including its stages S2 and S3.
2. Write down the minimum number of records that makes the project worth doing, with
   the reasoning, before opening any source of records.
3. List the candidate sources, read each one's terms, and say which may be used.
4. Count. Report the count against the minimum, and recommend go or no-go.
