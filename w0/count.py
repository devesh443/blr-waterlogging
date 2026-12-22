"""The W0 count: the twice-read rows, by site class, merged by hand and merged by distance. No rain is read here.

Run: python3 w0/count.py check1.jsonl check2.jsonl check3.jsonl
The rows stay out of the repository, because many come from sites whose terms the owner has still to rule on.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date

from merge import FIRST, LAST, bars, records, storm_ids
from places import OUTSIDE, SPOT, TOO_LONG

AGENCY = re.compile(r"\bPTI\b|\bANI\b|\bIANS\b|Kannada Prabha|syndicat|agency", re.I)


def load(paths):
    rows = [json.loads(line) for p in paths for line in open(p) if line.strip()]
    for r in rows:
        if r["site"] == "salarnews.in":
            r["site_class"] = "B"
        r["agency"] = bool(AGENCY.search(" ".join(str(r.get(k, "")) for k in ("note", "flag", "reason", "why_day"))))
        if r["usable"] and r["stretch"] in TOO_LONG:
            r["usable"], r["why_not"] = False, "vague place"
        if r["usable"] and r["stretch"] in OUTSIDE:
            r["usable"], r["why_not"] = False, "outside the city"
        r["stretch"] = SPOT.get(r["stretch"], r["stretch"])
    return rows


def by_hand(rows):
    """Records with the hand-made spot names alone."""
    rows = [r for r in rows if r["usable"]]
    storm = storm_ids(date.fromisoformat(r["event_date"]) for r in rows)
    out = defaultdict(set)
    for r in rows:
        out[(r["stretch"], storm[date.fromisoformat(r["event_date"])])].add(r["src"])
    return dict(out)


def main(paths):
    rows = load(paths)
    sets = {
        "A only": [r for r in rows if r["site_class"] == "A"],
        "A and B": [r for r in rows if r["site_class"] in "AB"],
        "A and B, no agency": [r for r in rows if r["site_class"] in "AB" and not r["agency"]],
    }
    got = {}
    for name, part in sets.items():
        got[name + ", by hand"] = bars(by_hand(part))
        got[name + ", by distance"] = bars(records(part))
    for k in next(iter(got.values())):
        print(f"{k:24}", *(f"{v[k]:>8.2f}" if isinstance(v[k], float) else f"{str(v[k]):>8}" for v in got.values()))
    print("columns:", *got, sep="\n  ")

    for name in ("A only", "A and B"):
        part, recs = sets[name], by_hand(sets[name])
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
