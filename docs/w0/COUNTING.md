# How the count is done

Written on 22 December 2026, after the sources' terms were read and before the news archives were searched.
`MINIMUM.md` sets the bars and stays as it is. This file only settles cases that the first readers judged
differently, so that everyone judges them the same way.

## Which sites may be used

Every site's `robots.txt` and terms of use were read first. This is a strict reading by a non-lawyer.

| Class | Meaning | Counted? |
|---|---|---|
| **A. Clear** | An open licence, or no words found against reading or citing | Yes |
| **B. Owner decides** | The terms allow "personal", "non-commercial" or "academic" use and say nothing against automated reading or against citing facts. A public map is not plainly personal use | Counted apart |
| **C. Closed** | The terms forbid robots, automated access, data collection or building a database, or `robots.txt` keeps AI readers out, or the terms exist but could not be read | No |

**A:** thesouthfirst.com, tribuneindia.com, bangaloremail.in, newsfirstprime.com, starofmysore.com,
mangalorean.com, varthabharati.in, worldnews24x7.tv, ibcworldnews.com, newstrailindia.com, news.mongabay.com
(CC BY-ND 4.0), ddnews.gov.in, newsonair.gov.in, ReliefWeb, court judgments on Indian Kanoon. For most of these no terms were found, which is not the same as permission.

**B:** thebengalurulive.com, scroll.in, thehansindia.com, republicworld.com, thefederal.com, asianetnews.com,
gulfnews.com, downtoearth.org.in, india.mongabay.com, curlytales.com, pratidintime.com.

**C, by their terms:** the Times of India group (with Bangalore Mirror, Economic Times and Vijaya Karnataka),
Hindustan Times, Mint, India Today and Business Today, Business Standard, Moneycontrol, Citizen Matters, The Quint,
News Karnataka, Oneindia, Deccan Chronicle, TV9 and News9, Times Now, IANS, ThePrint, OdishaTV, Daily Jagran,
IBTimes India, Devdiscourse, Lokmat Times.

**C, by `robots.txt`:** Deccan Herald, The News Minute, The Hindu, Indian Express, Financial Express, NDTV, News18,
Telegraph India, Firstpost, DNA, Zee News, WION, Udayavani, Prajavani, BBC, Reuters, ETV Bharat, Siasat,
Swarajya and others.

**C, to be safe:** New Indian Express and Kannada Prabha (the search tool reports them closed to AI readers), ANI, PTI,
Madhyamam, Daijiworld, Outlook, Free Press Journal, Public TV, The Wire.

Some pages of class C were opened before their terms were read. Their records are not counted.

A site met later is read the same way before its first article is opened. No text or picture is copied, and saved pages
are deleted once the records are checked. One site forbids collecting "at scale", so at most 90 of its pages are opened.

## Rulings on places

- **"From A to B":** vague, unless the source puts the water at a named end, or the two ends are less than 1 km apart.
- **A road with no junction or landmark:** vague, unless the whole road is shorter than about 1 km on the map.
- **A flyover or underpass by name:** usable. A flyover "area" is not.
- **A bus stop, hospital, tech park gate or mall on a named road:** usable, if it can be found on the map.
- **A layout or neighbourhood:** never usable.

## Rulings on events

- **A police notice "slow traffic due to waterlogging at X":** usable, because it says water stood at X.
- **A list of places with "slow traffic" or "avoid":** not usable, unless the same sentence says water.
- **Water on a road that the source blames on a blocked drain or an overflowing lake in rain:** usable. Rain is the cause.

## Rulings on dates

- **"On Sunday night" in a dated article:** usable.
- **"In the last three days", "over the weekend", "recent rain":** no date.
- **The publication date alone:** no date, unless the article plainly describes that day ("today", "this morning", a live report).
- **Overnight:** the date is the morning, with "before 08:30".
- **A digest that repeats another paper's report with place and date:** usable, once.
- **An undated page whose text fixes the day beyond doubt:** usable, and marked.

## Rulings made after the second reading

Written on 22 December 2026, when every report had been read twice but **before any total by spot or by storm was
worked out**. They settle what the second readers judged differently.

- **Very long flyovers** (Electronic City, Peenya and BGS on Mysuru Road): not usable. The minimum asks for a place within
  about 500 m, and these are 2 to 9 km long. This narrows the flyover ruling above.
- **Outside the city:** only places in Bengaluru Urban district count. This leaves out the airport terminal road and two
  highway spots beyond Kumbalgodu.
- **Agency or shared text on a site we may read:** counted, because that site publishes it under its own name. The
  count without the marked rows is given too.
- **A dated first-hand comment on a public blog:** counted. There is one.
- **salarnews.in** moves to class B ("personal non-commercial use").
- **One spot, two ways to merge.** The minimum joins two names of one junction and two points on *one road* within 500 m.
  `w0/places.py` does that by hand and is the main count. `w0/merge.py` alone joins *any* two points within 500 m, in
  chains, which can run several central junctions together. Both are reported. **If they disagree on a bar, the
  harsher answer stands.**

## Corrections after the count

**newsfirstprime.com is class C, not A.** Its sign-in box names terms of use that are not linked anywhere we could find. By the
table above, terms that exist but could not be read mean class C.

**urbanacres.in is class C,** because it refused our reader, and **ddnews.gov.in is class B.** Both gave records of 2026 only.

The public files hold no text from any article. The private working rows keep one short quote each, so that a reader can check
them.

**Sites added on 23 December.** Class A: bengaluruvartha.in, newsbengaluru.com (which shows "You cannot copy content of this page"),
vishwavani.news, saakshatv.com, ensuddi.com, residentswatch.in, naanugauri.com, freedomtvlive.com. Most were read for terms before their
articles, as the rule asks. Class C: telanganatoday.com (its `robots.txt` keeps some AI readers out), vijayavani.net, guaranteenews.com,
kannadavahini.com, suddikanaja.com, and Janaagraha's complaint data, whose site terms came back empty.

**Why newstrailindia.com stays in class A.** On 23 December it answered 45 requests for old list pages with an error (HTTP 409). We read that as "too many
requests", because other pages opened in between, and stopped. urbanacres.in refused its home page and then everything, so it is class C. If newstrailindia.com were left out, the
map would still pass, with 22 spots.
