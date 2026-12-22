"""Put gauge rain beside each counted record. Run only after the count is frozen.

Rules, written before any rain was joined:
  - A record takes the first day on which it was reported, and only that day.
  - "before 08:30" takes the total ending that morning. Anything else, "morning" included, takes the total from
    08:30 that day (rule 7 of the minimum). What changes if "morning" also means the night before is printed apart.
  - Low means under 10 mm in 24 hours at the city gauge. Missing means no usable value.

Run: python3 w0/join.py city.psv hal.psv check1.jsonl check2.jsonl check3.jsonl
"""
import sys
from collections import Counter, defaultdict
from datetime import date

import rain
from count import by_hand, load
from merge import FIRST, LAST, bars, storm_ids

LOW_MM = 10.0


def first_reports(rows):
    """For each record: its first day, and whether any row of that day puts the water before 08:30, or in the morning."""
    rows = [r for r in rows if r["usable"]]
    storm = storm_ids(date.fromisoformat(r["event_date"]) for r in rows)
    got = defaultdict(list)
    for r in rows:
        d = date.fromisoformat(r["event_date"])
        got[(r["stretch"], storm[d])].append((d, r["time_of_day"]))
    out = {}
    for k, v in got.items():
        d = min(x for x, _ in v)
        times = {t for x, t in v if x == d}
        out[k] = (d, "before 08:30" in times, bool(times & {"before 08:30", "morning"}))
    return out


def check(first, gauge, loose=False):
    """Values per record at one gauge. loose: 'morning' also takes the total that ended that morning."""
    return {k: rain.day_total(rain.day_for_report(d, morning if loose else early), *gauge)[0]
            for k, (d, early, morning) in first.items()}


def say(name, mm):
    mm = {k: v for k, v in mm.items() if FIRST <= k[1].year <= LAST}
    low = sum(v is not None and v < LOW_MM for v in mm.values())
    gone = sum(v is None for v in mm.values())
    print(f"{name:42} records {len(mm)}, under 10 mm {low}, missing {gone}, share {(low + gone) / len(mm):.2f}")
    return {k for k, v in mm.items() if v is not None and v >= LOW_MM}


def main(city, hal, paths):
    rows = load(paths)
    city, hal = rain.read(city), rain.read(hal)
    for name, classes in (("A only", "A"), ("A and B", "AB")):
        part = [r for r in rows if r["site_class"] in classes]
        first = first_reports(part)
        assert set(first) == set(by_hand(part))
        keep = say(name + ", city gauge", check(first, city))
        print("   bars after dropping low and missing:", bars(dict.fromkeys(keep)))
        say(name + ", city gauge, 'morning' = night before", check(first, city, loose=True))
        say(name + ", HAL gauge", check(first, hal))
        a, b = check(first, city), check(first, hal)
        say(name + ", the higher of the two gauges",
            {k: max([v for v in (a[k], b[k]) if v is not None], default=None) for k in a})

    part = [r for r in rows if r["site_class"] in "AB" and r["usable"]]
    days = Counter()
    for (_, _), (d, early, _) in first_reports(part).items():
        days[(d, early)] += 1
    print("\nevent day | water before 08:30 | records | city mm, largest 3 h, note | HAL mm, largest 3 h, note")
    for (d, early), n in sorted(days.items()):
        e = rain.day_for_report(d, early)
        c, h = rain.day_total(e, *city), rain.day_total(e, *hal)
        print(d, "|", "yes" if early else "no", "|", n, "|", *c, "|", *h)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
