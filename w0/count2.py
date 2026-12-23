"""The second count: the frozen rows and the rows found on 23 December, no-terms sites first. See docs/w0/COUNT2.md.

Run: python3 w0/count2.py city.psv FIRST_ROWS... -- NEW_ROWS...
"""
import random
import sys
from collections import Counter

import join
import rain
from count import by_distance, by_hand, load, storms_of
from merge import bars

# Pairs that lie within 500 m on one road, or may do. The minimum says: if unsure, one spot.
JOINED = {"SJP Road": "KR Market and SJP Road", "Mysuru Road at KR Market": "KR Market and SJP Road",
          "Windsor Manor underpass": "Sankey Road underpasses", "Sankey Road underpass (Seven Ministers Quarters)": "Sankey Road underpasses"}
CLOSED = {"telanganatoday.com"}  # robots.txt keeps some AI readers out
KALPANA = "Kalpana junction, Cunningham Road"
FAMILY = {"both Malayalam papers": {"bengaluruvartha.in", "newsbengaluru.com"}}


def second(first, new):
    old, fresh = load(first), load(new)
    for r in fresh:
        if r["site"] in CLOSED:
            r["site_class"] = "C"
        if "Kalpana" in r["place"]:
            r["stretch"] = KALPANA
        if r["place"] == "Underpass from Cunningham Road to Sankey Road" and r["usable"]:
            r["usable"], r["why_not"] = False, "vague place"  # the source calls it by the name of another underpass
    for r in old + fresh:
        r["stretch"] = JOINED.get(r["stretch"], r["stretch"])
    return old, fresh


def spots(rows, storm):
    a, b = bars(by_hand(rows, storm)), bars(by_distance(rows, storm))
    return (a["places_3plus"], b["places_3plus"]), a["bar_2"] and b["bar_2"]


def main(argv):
    cut = argv.index("--")
    old, fresh = second(argv[1:cut], argv[cut + 1:])
    every = [r for r in old + fresh if r["usable"] and r["site_class"] in "AB"]
    storm, clear = storms_of(every), [r for r in every if r["site_class"] == "A"]
    sets = {"no-terms": clear, "with Asianet": [r for r in every if r["site_class"] == "A" or "asianet" in r["site"]], "all": every}
    for name, rows in sets.items():
        for how in (by_hand, by_distance):
            print(name, how.__name__, bars(how(rows, storm)))
    city = rain.read(argv[0])
    for name, rows in sets.items():
        keep = join.say(name + ", rain", join.check(join.first_reports(rows, storm), city))
        print("  after the rain check", bars(dict.fromkeys(keep)))

    print("\nno-terms sites without ...: spots by hand and by distance, both pass?")
    top = Counter(r["site"] for r in clear).most_common(4)
    print("rows by site", top, "of", len(clear))
    out = {s: {s} for s, _ in top} | FAMILY | {f"{a} and {b}": {a, b} for i, (a, _) in enumerate(top[:3]) for b, _ in top[i + 1:3]}
    for name, gone in out.items():
        print(f"{name:45}", *spots([r for r in clear if r["site"] not in gone], storm))
    random.seed(2)
    pages = sorted({r["src"] for r in clear})
    for how in ("rows", "pages"):
        low, runs = [], 1000
        for _ in range(runs):
            if how == "rows":
                kept = [r for r in clear if random.random() > 17 / 90]
            else:
                stay = {p for p in pages if random.random() > 17 / 90}
                kept = [r for r in clear if r["src"] in stay]
            low.append(min(spots(kept, storm)[0]))
        low.sort()
        print(f"drop 19% of {how}: usual {low[runs // 2]}, lowest 5% {low[runs // 20]}, under 20 in {sum(x < 20 for x in low)} of {runs}")
    recs = {k: v for k, v in by_hand(clear, storm).items() if 2014 <= k[1].year <= 2025}
    print("records", len(recs), "on one site only", sum(len({x.split("/")[2] for x in v}) == 1 for v in recs.values()))
    base = bars(by_hand(clear, storm))["places_3plus"]
    by = Counter(k[0] for k in recs)
    print("spots that hang on one row:", sum(any(bars(by_hand([r for r in clear if r is not x], storm))["places_3plus"] < base for x in clear if x["stretch"] == p) for p, n in by.items() if n >= 3), "of", base)


if __name__ == "__main__":
    main(sys.argv[1:])
