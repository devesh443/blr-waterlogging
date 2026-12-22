"""Merge report rows into records by docs/w0/MINIMUM.md and check them against the two bars.

Input: rows with stretch, event_date, usable, src, lat, lon. Output: counts only. No rain is read here.
Run: python3 w0/merge.py rows.jsonl [more.jsonl ...]
"""
import json
import math
import sys
from collections import defaultdict
from datetime import date

FIRST, LAST = 2014, 2025
HELD = {2014, 2016, 2018, 2020, 2022, 2024}
SAME_PLACE_M = 500


def distance_m(a, b):
    y = math.radians((a[0] + b[0]) / 2)
    return math.hypot((a[0] - b[0]) * 110_570, (a[1] - b[1]) * 111_320 * math.cos(y))


def merge_places(rows):
    """Give rows one place name when their names match or their points lie within 500 m (chained)."""
    names = sorted({r["stretch"] for r in rows})
    parent = {n: n for n in names}

    def root(n):
        while parent[n] != n:
            n = parent[n]
        return n

    points = {}
    for r in rows:
        if r.get("lat") is not None and r.get("lon") is not None:
            points.setdefault(r["stretch"], (r["lat"], r["lon"]))
    placed = sorted(points)
    for i, a in enumerate(placed):
        for b in placed[:i]:
            if distance_m(points[a], points[b]) <= SAME_PLACE_M:
                keep, drop = sorted((root(a), root(b)))
                parent[drop] = keep
    return [{**r, "place_id": root(r["stretch"])} for r in rows]


def storm_ids(dates):
    """Dates that follow one another with no report-free day between are one storm, named by its first day."""
    out, start, before = {}, None, None
    for d in sorted(set(dates)):
        if before is None or (d - before).days > 1:
            start = d
        out[d], before = start, d
    return out


def records(rows):
    """One record is one place in one storm. Storms come from every usable date in the city."""
    rows = [r for r in rows if r["usable"] and r["event_date"]]
    rows = merge_places(rows)
    storm = storm_ids(date.fromisoformat(r["event_date"]) for r in rows)
    out = defaultdict(set)
    for r in rows:
        out[(r["place_id"], storm[date.fromisoformat(r["event_date"])])].add(r["src"])
    return dict(out)


def bars(recs):
    recs = {k for k in recs if FIRST <= k[1].year <= LAST}
    by = defaultdict(set)
    for place, storm in recs:
        by[place].add(storm)
    good = {p: s for p, s in by.items() if len(s) >= 3 and len({d.year for d in s}) >= 2}
    storms = set().union(*good.values()) if good else set()
    n = sum(map(len, good.values()))
    size = defaultdict(int)
    per_year = defaultdict(int)
    for s in good.values():
        for d in s:
            size[d] += 1
    for d in storms:
        per_year[d.year] += 1
    v = {
        "records": len(recs), "places": len(by), "all_storms": len({s for _, s in recs}),
        "places_3plus": len(good), "places_5plus": sum(len(s) >= 5 for s in good.values()),
        "storms": len(storms), "held_back_storms": sum(d.year in HELD for d in storms),
        "years": len(per_year), "held_back_years": len(set(per_year) & HELD),
        "largest_year_share": max(per_year.values()) / len(storms) if storms else 1.0,
        "largest_storm_share": max(size.values()) / n if n else 1.0,
    }
    v["bar_1_before_rain_check"] = (
        v["places_3plus"] >= 30 and v["places_5plus"] >= 15 and v["storms"] >= 70 and v["held_back_storms"] >= 35
        and v["years"] >= 8 and v["held_back_years"] >= 4 and v["largest_year_share"] <= 1 / 3)
    v["bar_2"] = (v["places_3plus"] >= 20 and v["storms"] >= 20 and v["years"] >= 5 and v["largest_storm_share"] <= 0.25)
    return v


if __name__ == "__main__":
    rows = [json.loads(line) for f in sys.argv[1:] for line in open(f) if line.strip()]
    for k, x in bars(records(rows)).items():
        print(f"{k:26} {x:.2f}" if isinstance(x, float) else f"{k:26} {x}")
