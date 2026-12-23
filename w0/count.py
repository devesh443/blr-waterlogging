"""The W0 count: the twice-read rows, by site class, merged by hand and merged by distance. No rain is read here.

Run: python3 w0/count.py check1.jsonl check2.jsonl check3.jsonl
The rows stay out of the repository, because many come from sites whose terms the owner has still to rule on.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date

import merge
from merge import FIRST, LAST, bars, storm_ids
from places import OUTSIDE, SPOT, TOO_LONG

AGENCY = re.compile(r"\bPTI\b|\bANI\b|\bIANS\b|Kannada Prabha|syndicat|agency", re.I)

# Corrections after the freeze, each from a rule that was fixed before the count. See docs/w0/COUNT.md.
MOVED = {
    "salarnews.in": "B",       # "personal non-commercial use"
    "newsfirstprime.com": "C",  # names terms of use that cannot be found to read
    "urbanacres.in": "C",      # refused our reader; 2026 only
    "ddnews.gov.in": "B",      # nearest to personal use; 2026 only
}
NO_DAY = "https://newsonair.gov.in/karnataka-deputy-cm-d-k-shivakumar-orders-urgent-drainage-cleanup"  # no date on the page


def load(paths):
    rows = [json.loads(line) for p in paths for line in open(p) if line.strip()]
    for r in rows:
        r["site_class"] = MOVED.get(r["site"], r["site_class"])
        if r["usable"] and r["src"].startswith(NO_DAY):
            r["usable"], r["why_not"] = False, "no date"
        r["agency"] = bool(AGENCY.search(" ".join(str(r.get(k, "")) for k in ("note", "flag", "reason", "why_day"))))
        if r["usable"] and r["stretch"] in TOO_LONG:
            r["usable"], r["why_not"] = False, "vague place"
        if r["usable"] and r["stretch"] in OUTSIDE:
            r["usable"], r["why_not"] = False, "outside the city"
        r["stretch"] = SPOT.get(r["stretch"], r["stretch"])
    return rows


def storms_of(rows):
    """Storms are city-wide, so they come from the usable rows of every site that may be counted, whatever the class."""
    return storm_ids(date.fromisoformat(r["event_date"]) for r in rows if r["usable"] and r["site_class"] in "AB")


def by_hand(rows, storm):
    """Records with the hand-made spot names alone."""
    out = defaultdict(set)
    for r in rows:
        if r["usable"]:
            out[(r["stretch"], storm[date.fromisoformat(r["event_date"])])].add(r["src"])
    return dict(out)


def by_distance(rows, storm):
    """Records after joining any two points within 500 m, in chains."""
    placed = merge.merge_places([r for r in rows if r["usable"]])
    return by_hand([{**r, "stretch": r["place_id"]} for r in placed], storm)


def main(paths):
    rows = load(paths)
    storm = storms_of(rows)
    sets = {
        "A only": [r for r in rows if r["site_class"] == "A"],
        "A and B": [r for r in rows if r["site_class"] in "AB"],
        "A and B, no agency": [r for r in rows if r["site_class"] in "AB" and not r["agency"]],
    }
    got = {}
    for name, part in sets.items():
        got[name + ", by hand"] = bars(by_hand(part, storm))
        got[name + ", by distance"] = bars(by_distance(part, storm))
    for k in next(iter(got.values())):
        print(f"{k:24}", *(f"{v[k]:>8.2f}" if isinstance(v[k], float) else f"{str(v[k]):>8}" for v in got.values()))
    print("columns:", *got, sep="\n  ")

    for name in ("A only", "A and B"):
        part, recs = sets[name], by_hand(sets[name], storm)
        print(f"\n== {name}: rows usable, vague, no date, other, by year of the event (or of the page)")
        t = defaultdict(Counter)
        for r in part:
            y = (r["event_date"] or r["pub_date"] or "?")[:4]
            t[y]["usable" if r["usable"] else {"vague place": "vague", "no date": "no date"}.get(r["why_not"], "other")] += 1
        rec_y, storm_y = Counter(s.year for _, s in recs), Counter(s.year for s in {s for _, s in recs})
        for y in sorted(t):
            c = t[y]
            n = int(y) if y.isdigit() else 0
            print(y, c["usable"], c["vague"], c["no date"], c["other"], "| records", rec_y[n], "storms", storm_y[n])
        spots = defaultdict(set)
        for p, s in recs:
            if FIRST <= s.year <= LAST:
                spots[p].add(s)
        print("== spots by number of storms 2014-2025:", sorted(Counter(map(len, spots.values())).items()))
        for p, s in sorted(spots.items(), key=lambda x: (-len(x[1]), x[0])):
            if len(s) >= 3:
                print(len(s), p, sorted({d.year for d in s}))


if __name__ == "__main__":
    main(sys.argv[1:])
