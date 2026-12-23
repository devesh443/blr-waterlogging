# What the flood simulator's survey already found

Carried over on 22 December 2026 from the Bengaluru survey of the flood simulator project (stages S1 to S3,
same day). That repository is private, so the links here go to the original sources. Nothing here was
researched again for this file. "(measured)" means counted from the linked data. "(news)" means a press
report. "Study box" is 12.83 to 13.14 N, 77.46 to 77.78 E, about 34.7 by 34.3 km.

**These counts were known to the chat before it fixed the minimum in `MINIMUM.md`.** That file says how the
minimum was kept independent of them.

## Rain

| Finding | Source |
|---|---|
| Two official gauges are open, as 3-hour running totals: the city station and HAL airport | [GHCNh archive](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly), labelled [CC0](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C01688/xml) |
| HAL has no rain values for 2022 in that archive. *(Corrected in W0: none at all before June 2024.)* The older one has them, but its [notice](https://www.ncei.noaa.gov/pub/data/noaa/readme.txt) says non-US data may not be passed on. Cite single values from it only | [Older archive, ISD](https://registry.opendata.aws/noaa-isd/) |
| About 100 values in the city file are above 180 mm, more than IMD's September 24-hour record of 177.6 mm. Screen every value (measured) | [IMD extremes](https://mausam.imd.gov.in/bengaluru/mcdata/Extremes.pdf) |
| Almost no rain in the city file for 2026 (measured) | GHCNh |
| The city value for 08:30 on 19 May 2025 reads 405 mm. IMD gave 105.5 mm | [The Federal](https://thefederal.com/category/states/south/karnataka/rain-bengaluru-traffic-home-minister-authorities-karnataka-districts-187665) (news) |
| Airport weather reports show 0.00 or nothing in every row, even in thunderstorms. Never read them as dry (measured) | [Iowa State archive](https://mesonet.agron.iastate.edu/request/download.phtml?network=IN__ASOS) |
| One gauge cannot stand for the city. On 25-26 June 2020 it had 39.6 mm, while a state alert gave 137 mm in the south-west | [Alert](http://alerts-ksndmc.blogspot.com/2020/06/ksndmc-alert-26062020-021500-137mm-rain.html) |
| About 100 state gauges report every 15 minutes. The record is "on request" and not public | [KSNDMC leaflet](https://ksndmc.org/Content/Documents/General/Urban%20Flood%20Monitoring.pdf), [2022 paper](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.883842/full) |
| A third-party blog reposted state rain alerts, 2012 to 2023. Its 15-minute readings cover 2016 to 2019, heavy bursts only. No licence. Cite only, do not copy | [Alert blog](http://alerts-ksndmc.blogspot.com/2017/08/high-rain-alerts-15-08-2017-0115-till.html) |
| Since 17 December 2026 a public project saves each state gauge's daily total. No licence | [Repository](https://github.com/Plasmalabiisc/ksndmc-karnataka-rainfall) |
| The two open satellite rain records tested missed most of the rain in four storms out of five (measured) | [NOAA](https://registry.opendata.aws/noaa-ghe/) |

## Records of flooded places

| Source | What it holds | Limits |
|---|---|---|
| [Logged](https://github.com/achyuta0001/Logged) | 126 spots, 213 dated news reports. 32 spots with 2 or more separate floods, 15 with 3 or more (measured) | Positions looked up by name, ODbL. No licence for its dates and summaries. 190 of the 213 reports link to two news sites that ask AI readers to stay out |
| [Groundsource, version 2](https://zenodo.org/records/24553440), Google | 1,546 records in the study box, 1,261 of them whole neighbourhoods, 41 routes or transport sites (measured) | CC BY 4.0. Made by an AI model from news, no links to articles. Has only about 27% as many records here as [version 1](https://zenodo.org/records/18647054), unexplained. The makers found [18% of version 1 wrong](https://eartharxiv.org/repository/view/12083/) |
| [City complaints](https://github.com/Vonter/bbmp-citizen-grievances), copied by a volunteer | 11,890 water complaints, February 2020 to December 2026 (measured) | Ward and day only. Cite only, do not copy |
| [City list, 2020](https://citizenmatters.in/wp-content/uploads/2020/06/SWD-Vul-lat-long-details-18.5.2020-1.pdf) | 201 points with coordinates | No dates. At least 5 plainly wrong. No licence stated |
| [State hotspots, 2013-2020](https://www.wri.org/research/climate-resilient-cities-assessing-differential-vulnerability-climate-hazards-urban-india) | 372 dots on a printed map, from 1,167 flood reports | The dated reports are not published |
| [State list, 2023](https://bangaloremirror.indiatimes.com/bangalore/others/1-cm-of-rain-can-cause-floods-in-bengaluru/articleshow/99416059.cms) (news) | 226 places, with the rain at which they flood | Not published |
| [Traffic police](https://www.oneindia.com/bengaluru/waterlogging-cripples-bengaluru-180-major-roads-underwater-this-monsoon-3906983.html) (news) | Waterlogged roads, 2024 monsoon | Only totals reach the press |
| [WaterLoggingLog](https://github.com/Varnika2306/WaterLoggingLog), student project | 24 labelled spot-days on 13 dates (measured) | No licence |

Joining Logged and Groundsource version 2 gave about 87 road-like places: 23 with 2 or more separate floods,
11 with 3 or more, 2 with 5 or more (measured). About 38 of the 87 are whole roads.

**The survey's answer to this project's question was "partly":** enough for a short list of repeat places, not
enough for a rain rule. It did not open the news archives one by one. That is what W0 adds.

## Events the survey looked at

22-23 October 2005; 25 September 2014; 15 August 2017; 9 September 2020; 20-23 October 2020; 21-22 November
2021; 30 August 2022; 4-8 September 2022; 21 May 2023; 2 June 2024; 5-23 October 2024; 18-20 May 2025;
29 April 2026. The best recorded is September 2022, with 8 exact points and about 19 areas.

## Places change

- Officials said 166 of 210 spots [had been dealt with](https://newsable.asianetnews.com/karnataka-news/bengaluru-rain-70-of-flood-prone-areas-fixed-says-dk-shivakumar-as-city-braces-for-more-rain-kmv/articleshow-dg49t36) by May 2025 (news).
- In April 2026, [52 of 101 places](https://www.newindianexpress.com/cities/bengaluru/2026/Apr/11/52-of-101-flood-prone-locations-in-bengaluru-yet-to-be-fixed-before-monsoon) had not been dealt with (news).
- Drain works of about Rs 2,000 crore were [underway in March 2026](https://newsfirstprime.com/bengaluru/bengaluru-races-against-time-2175-crore-stormwater-drain-works-ordered-before-monsoon-hits-11227278) (news).

## Sites not to open

These ask AI readers to stay out: Deccan Herald, The News Minute, Current Science, WELL Labs, Springer,
Research Square, OpenCity, Newslaundry, Al Jazeera, Substack, Research Matters, YourStory, ResearchGate,
Scribd, academia.edu, the German space agency's data site, 4TU and NASA's forum. Check every other site's
`robots.txt` first.
