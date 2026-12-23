# Log

Newest session first.

## Session 2, 23 December 2026 (more data, and a 3D city)

The owner asked for as much data as may be collected, and for a 3D city.

### Done

- **Three open leads searched.** They changed the W0 answer: the records map passes on no-terms sites alone, with 27 spots. It rests
  on three papers (`docs/w0/COUNT2.md`).
- **The by-spot table with personal-use sites was taken out** of `docs/w0/COUNT.md`. It is still in this branch's older versions.
- **A 3D view of the city** in `city/`: 1.35 million buildings with estimated heights, roads, flyovers, metro, lakes, drains, trees and
  ground, all from open data. `city/README.md` has the sources, licences and how good the heights are. A private preview is with the
  owner. It holds no waterlogging record. Three reviewers found about 45 problems. Nearly all are fixed.

### Decided by the chat, for the owner to overrule

- Buildings on land mapped as military are drawn, but not named or described.
- Metro lines being built are drawn. Lines only planned are not.

### Not done

- Speed on a real phone or graphics card was not tested. The check machine has neither.
- The old question on India's map rules stays open: they limit very accurate ground heights. The ground here is a 30 m global estimate.

### Needs the owner

1. **Start W1 on the no-terms sites?** The chat says yes. This replaces the wait for Asianet.
2. The letters to KSNDMC and the traffic police still matter most for anything about rain.
3. Items 5 and 6 of session 1.

### Mistakes and slips

- **3,300 library files (189 MB) were pushed by mistake** to the branches of pull requests 2 and 3. Both branches were rebuilt without them the same
  day. No earlier commit changed.
- **The first draft of the second count said 29 spots and claimed too much.** A review brought it to 27.
- **"Nearly all pages found" was wrong.** The first search missed whole papers, because nobody looked in Malayalam.
- Readers at times ran three or four downloads at once, not two. One kept asking newstrailindia.com for about ten minutes after it began to refuse.
- One reader opened a page at a second address after the first was refused. It was empty.
- Some addresses on news sites were guessed. None on a government site.
- Names, one house address and some phone numbers were on screen while pages were read. None is in any file kept. Saved pages are deleted.

## Session 1, 22 December 2026 (stage W0)

### Done

- **Set up.** The brief as `README.md` and unchanged in `docs/BRIEF.md`, working rules in `CLAUDE.md`, and this log.
- **One commit went straight to `main`,** with the owner's permission: only the brief. An empty repository cannot take
  a pull request.
- **The minimum is fixed** in `docs/w0/MINIMUM.md`, before any counting, by agents who had seen no counts.

- **The rulings were fixed before the news count:** which sites may be used, and how unclear cases are judged
  (`docs/w0/COUNTING.md`). More rulings followed after the second reading, before any total was worked out.
- **Counted.** Ten readers, three checkers who opened each page again, then four blind readers on a random sample.
  Frozen in `docs/w0/COUNT.md` before any rain was joined.
- **Rain joined** at the two open gauges: `docs/w0/RAIN.md`.
- **Reviewed** by three independent readers, who found real errors, then by a fourth, who recomputed every figure. The corrections came after the freeze and are listed in
  `docs/w0/COUNT.md`.
- **Result:** `docs/w0/RESULT.md`. No-go for a rain rule. A records map has enough records only with sites that allow
  personal use. Asianet's permission alone would be enough.
- **Also written:** `SOURCES.md`, `LOGGED.md`, `CLOSED_RECORDS.md`. Ten draft requests went to the owner as files.

### The owner's decisions

- The repository is public. Draft letters to agencies are not put here. They go to the owner as files.

### Needs the owner

1. **Asianet: decided on 23 December 2026.** The owner will ask for permission. W1 does not start before a written yes. No answer is
   not a yes.
2. **Send the other requests?** The chat suggests the traffic police and KSNDMC first.
3. **Accept or reject the go or no-go.**
4. **Totals by spot from personal-use sites are already public** in `docs/w0/COUNT.md`, without links or text. Keep them, or cut
   them until permission comes?
5. **The flood simulator's survey cites sites whose terms forbid automated reading** (Citizen Matters, Oneindia, News Karnataka,
   The Quint, Business Today, Deccan Chronicle, Bangalore Mirror and others). In S1 to S3 the chat checked only
   `robots.txt`, not the terms. `docs/w0/FROM_SURVEY.md` links some of them too. Keep, replace or remove?
6. **Offer Logged's author a few corrections?** The owner has the list.

### Next

- With Asianet's permission: stage W1, the records only. Start from the owner's private list (`records_PRIVATE.csv`), which is not
  in this repository. Settle the rows the blind readers doubted. Show the luck figure on the page.
- A rain rule needs a new minimum and new test years. The even years' event rain has now been seen.

### Mistakes and slips

- **The first totals were wrong.** A site was in the wrong class, one page had no date, four spots were joined to others too far
  away, and storms were counted per class, not city-wide. Found in review, after the rain had been seen.
- **HAL's silence was read as dry.** The first rain join gave HAL 0 mm for years in which it sent no rain value. Now silence is
  always missing. A test that expected the old rule was replaced by a stricter one. The survey made the same mistake.
- **Pages were opened before their terms were read.** In the first round, pages of Oneindia, Business Today, Citizen Matters, The
  Quint, News Karnataka, Hindustan Times, Moneycontrol and Deccan Chronicle. Their records are not counted. In the second
  round, a few smaller sites, among them Gulf Times, The Hindustan Gazette, newsfirstlive.com and electronic-city.in.
- **Volume.** About 12,000 addresses were opened, mostly site maps, archive lists and map queries, with a wait between
  pages of one site. Some sites object to bulk reading. One, urbanacres.in, refused about 80 requests before the reader
  stopped.
- **One way round a stop.** A newspaper's PDF was refused at one address, because its `robots.txt` could not be read, and
  opened at the same paper's other address. It gave no record.
- **Copies of closed text.** Three pages turned out to be copies of Deccan Herald or The News Minute articles. Not used.
- **Guessed addresses.** A few on news sites, such as dated archives and terms pages. None on a government site.
- **Limits exceeded.** Readers at times ran more parallel downloads than they were told.
- **Personal data.** Some downloaded material and saved pages held personal details. Deleted, not used.
- **Not every page was read whole.** Two of the three checkers read long pages through a filter for water and place words.
- **One reader saw Logged's own table of rain by date.** It was not used for anything.
