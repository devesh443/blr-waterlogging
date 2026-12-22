"""Screened 24-hour rain to 08:30 Indian time (03 UTC) at one station of NOAA's GHCNh archive.

The station reports running totals since 08:30: 3 hours at 06 UTC, 6 hours at 09 UTC, ... 24 hours at 03 UTC.
Screening, as in the flood simulator's survey:
  - a value above 180 mm is dropped (IMD's September 24-hour record is 177.6 mm);
  - a running total counts only at the hour that fits its length;
  - a day without any rain value is missing, never 0. (The survey read it as 0 if the station sent other reports.
    The first join did the same, and gave 0 mm for years in which HAL had sent no rain value at all.)
  - a total that falls during the day is marked, because one of its values is wrong.
"""
import csv
from collections import defaultdict
from datetime import date, datetime, timedelta

TOO_MUCH_MM = 180.0
LENGTH_AT_HOUR = {6: 3, 9: 6, 12: 9, 15: 12, 18: 15, 21: 18, 0: 21, 3: 24}


def rain_day(t):
    """The rain day is named by the morning on which it ends at 03 UTC."""
    return (t - timedelta(hours=3, microseconds=1)).date() + timedelta(days=1)


def read(path, first_year=2014):
    totals = defaultdict(dict)
    with open(path, newline="") as f:
        for r in csv.DictReader(f, delimiter="|", quoting=csv.QUOTE_NONE):
            if int(r["Year"]) < first_year:
                continue
            t = datetime.fromisoformat(r["DATE"][:19])
            d = rain_day(t)
            n = LENGTH_AT_HOUR.get(t.hour)
            v = (r.get(f"precipitation_{n}_hour") or "").strip() if n and t.minute == 0 else ""
            if v:
                totals[d][n] = float(v)
    return totals


def day_total(d, totals):
    """Return (mm or None, largest 3-hour step or None, note). The step needs all eight readings, none falling."""
    seen = {n: v for n, v in totals.get(d, {}).items() if v <= TOO_MUCH_MM}
    note = "value above 180 mm dropped" if len(seen) < len(totals.get(d, {})) else ""
    if not seen:
        return None, None, note or "missing"
    steps, before = [], 0.0
    for n in range(3, 25, 3):
        if n in seen:
            steps.append((n, seen[n] - before))
            before = seen[n]
    if any(s < 0 for _, s in steps):
        note = (note + "; " if note else "") + "running total falls"
    largest = max(s for _, s in steps) if len(steps) == 8 and all(s >= 0 for _, s in steps) else None
    if 24 not in seen:
        note = (note + "; " if note else "") + "no 08:30 value, at least this much"
    return max(seen.values()), largest, note


def day_for_report(event_day, before_0830):
    """Rule 7 of the minimum: a report on day D takes 08:30 on D to 08:30 the next day, unless the water was there before 08:30."""
    return event_day if before_0830 else event_day + timedelta(days=1)
