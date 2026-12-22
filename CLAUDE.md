# Bengaluru waterlogging records: working rules

Adapted from the rules of the flood simulator project. One Claude chat and one human owner work here.
Read this file first, then `README.md` (the brief), then `docs/LOG.md`.

## What we are building

A public map of the road stretches in Bengaluru that were **reported** waterlogged, built from dated
records and open rainfall. `README.md` says what it is, what it is not, and the stages W0 to W5.

- Not a depth map, not a forecast, not a warning, not a physics simulation.
- Not about blame. It states facts about places and never says who is at fault.

## Who owns what

| Path | Owner |
|---|---|
| `README.md`, `CLAUDE.md`, `.github/` | The human. The chat wrote the first versions; it proposes later changes in a pull request |
| `docs/`, and code folders once a stage needs them | The chat |

## Rules for the work

1. Work on a branch named `w<stage>/<topic>`. Open small pull requests. Never push to `main`.
2. Never weaken, skip or delete a test to make it pass. If a test is wrong, say so in the pull request.
3. Every number has a test or a cited source. No invented thresholds. A minimum, a threshold or a rule
   for merging is written down **before** the data it applies to is looked at.
4. Languages: Python for data and analysis, TypeScript for the page. Read a library's current
   documentation before adopting it, and give a one-line reason in the pull request.
5. Nothing in the running product may call an AI model. AI may help find and read sources. Every record it
   proposes is checked against the source by a second pass.
6. Report results as they are. If the records cannot support a rain rule, the log and the page say so.

## Rules for the records

1. **A record is a place, a date and a source we may cite.** It keeps the place, how precisely the place
   is known, the date and the link. Nothing about who reported it.
2. **No report does not mean no water.** Write "reported", never "safe" or "dry".
3. **Ten articles about one evening are one event.**
4. **Never sharpen a vague place by guessing.**
5. **Rain at the gauge is not rain at the spot.** Carry that uncertainty into every result.
6. **Never pool silently across a known drain or road repair.** Keep the date of the work.
7. **Test on years that were held back**, chosen before looking.

## Rules for sources

1. **Public pages only.** Never log in to, test or probe a government system.
2. **No guessed addresses** on any government site. Open only those found on a page or in search results.
   Reading a site's `robots.txt` is allowed.
3. **Read `robots.txt` before opening any page on a site.** Do not open a site that asks AI readers to stay
   out, and do not use a mirror, cache or archive of it. Do not collect from a site whose terms forbid it.
4. **Copy data only under an open licence.** Otherwise cite single published facts with credit and a link.
   Copy no text, tables or pictures.
5. Record every source, its licence and how it was used.
6. **The owner's copies of the city's drain reports and master plan:** single figures with credit only. No
   tables, even in private tests, until the engineers or the city authority agree.
7. **Anything that needs an account, a payment or an agreement goes to the owner.** So does every contact
   with an agency: the chat drafts, the owner sends.
8. Give these rules in writing to every agent that is started.

## Safety, law and honesty

- Every map, page and API response carries the line "Research prototype. Not an official warning."
- No live alerts. A false alarm that causes panic can be an offence under India's Disaster Management Act.
- No personal data: no names, faces, phone numbers, house numbers, vehicle numbers or account names.
- Never put a password, token or key in the repository, a log or a pull request.
- This repository is public. Whatever is pushed here can be read and copied by anyone, at once.

## Session routine

Start: read this file, the brief and the log. Pull `main` and rebase.
End: update `docs/LOG.md` with what is done, what is next, and what is blocked or needs the owner. The next
session starts cold and has only what the log says.
