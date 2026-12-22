"""Screened 24-hour rain to 08:30 Indian time (03 UTC) at one station of NOAA's GHCNh archive.

The station reports running totals since 08:30: 3 hours at 06 UTC, 6 hours at 09 UTC, ... 24 hours at 03 UTC.
Screening, as in the flood simulator's survey:
  - a value above 180 mm is dropped (IMD's September 24-hour record is 177.6 mm);
  - a running total counts only at the hour that fits its length;
  - no rain value means 0 only if the station sent at least 4 other reports that day, and at least one rain value in
    that month; otherwise the day is missing. (The month rule was added after the first join: HAL sent no rain
    value at all before June 2024, and silence had been read as dry.)
  - a total that falls during the day is marked, because one of its values is wrong.
"""
import csv
from collections import defaultdict
from datetime import date, datetime, timedelta

TOO_MUCH_MM = 180.0
MIN_REPORTS = 4
LENGTH_AT_HOUR = {6: 3, 9: 6, 12: 9, 15: 12, 18: 15, 21: 18, 0: 21, 3: 24}


def rain_day(t):
    """The rain day is named by the morning on which it ends at 03 UTC."""
    return (t - timedelta(hours=3, microseconds=1)).date() + timedelta(days=1)


def read(path, first_year=2014):
    totals, reports = defaultdict(dict), defaultdict(int)
    with open(path, newline="") as f:
        for r in csv.DictReader(f, delimiter="|", quoting=csv.QUOTE_NONE):
            if int(r["Year"]) < first_year:
                continue
            t = datetime.fromisoformat(r["DATE"][:19])
            d = rain_day(t)
            if (r.get("temperature") or "").strip():
                reports[d] += 1
            n = LENGTH_AT_HOUR.get(t.hour)
            v = (r.get(f"precipitation_{n}_hour") or "").strip() if n and t.minute == 0 else ""
            if v:
                totals[d][n] = float(v)
    rain_months = {(d.year, d.month) for d in totals}
    return totals, {d: n for d, n in reports.items() if (d.year, d.month) in rain_months}


def day_total(d, totals, reports):
    """Return (mm or None, largest 3-hour step or None, note)."""
    seen = {n: v for n, v in totals.get(d, {}).items() if v <= TOO_MUCH_MM}
    note = "value above 180 mm dropped" if len(seen) < len(totals.get(d, {})) else ""
    if not seen:
        return (0.0, 0.0, "no rain reported") if reports.get(d, 0) >= MIN_REPORTS and not note else (None, None, note or "missing")
    steps, before = [], 0.0
    for n in range(3, 25, 3):
        if n in seen:
            steps.append((n, seen[n] - before))
            before = seen[n]
    if any(s < 0 for _, s in steps):
        note = (note + "; " if note else "") + "running total falls"
    lengths = sorted(seen)
    threes = [seen[n] - (seen.get(n - 3, 0.0) if n > 3 else 0.0) for n in lengths if n == 3 or n - 3 in seen]
    if 24 not in seen:
        note = (note + "; " if note else "") + "no 08:30 value, at least this much"
    return max(seen.values()), max(threes) if threes else None, note


def day_for_report(event_day, before_0830):
    """Rule 7 of the minimum: a report on day D takes 08:30 on D to 08:30 the next day, unless the water was there before 08:30."""
    return event_day if before_0830 else event_day + timedelta(days=1)
