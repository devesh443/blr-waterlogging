from datetime import date

import count
import join
import merge
import rain
from places import SAME, SPOT


def row(stretch, day, lat=None, lon=None, src="a", usable=True):
    return dict(stretch=stretch, event_date=day, lat=lat, lon=lon, src=src, usable=usable)


def test_ten_articles_one_evening_one_record():
    assert len(merge.records([row("X", "2022-09-05", src=str(i)) for i in range(10)])) == 1


def test_back_to_back_days_are_one_storm_even_at_different_places():
    r = merge.records([row("X", "2024-10-15"), row("Y", "2024-10-16"), row("X", "2024-10-17"), row("X", "2024-10-19")])
    assert sorted(r) == [("X", date(2024, 10, 15)), ("X", date(2024, 10, 19)), ("Y", date(2024, 10, 15))]


def test_places_within_500_m_are_one_and_farther_ones_are_not():
    near = [row("A", "2020-05-01", 12.9000, 77.6), row("B", "2021-05-01", 12.9040, 77.6)]
    far = [row("A", "2020-05-01", 12.9000, 77.6), row("B", "2021-05-01", 12.9050, 77.6)]
    assert len({p for p, _ in merge.records(near)}) == 1
    assert len({p for p, _ in merge.records(far)}) == 2


def test_unusable_rows_do_not_count_or_join_storms():
    r = merge.records([row("X", "2024-05-01"), row("Y", "2024-05-02", usable=False), row("X", "2024-05-03")])
    assert len(r) == 2



def test_bars_on_made_up_cities():
    full = merge.bars(merge.records([row(f"P{p}", f"{2014 + y}-{m:02d}-10") for p in range(30) for y in range(12) for m in range(4, 11)]))
    assert full["bar_1_before_rain_check"] and full["bar_2"]
    small = merge.bars(merge.records([row(f"P{p}", f"{2014 + y}-06-10") for p in range(19) for y in range(12)]))
    assert small["places_3plus"] == 19 and not small["bar_2"]


def test_one_year_is_not_enough_and_2026_is_apart():
    one = merge.bars(merge.records([row("P", f"2024-{m:02d}-10") for m in (5, 6, 7)]))
    assert one["places_3plus"] == 0
    assert merge.bars(merge.records([row("P", "2026-05-10")]))["records"] == 0


def test_nothing_at_all():
    assert merge.bars({})["bar_2"] is False


def test_rain_day_boundaries():
    from datetime import datetime
    assert rain.rain_day(datetime(2022, 9, 5, 3, 0)) == date(2022, 9, 5)
    assert rain.rain_day(datetime(2022, 9, 5, 3, 1)) == date(2022, 9, 6)
    assert rain.rain_day(datetime(2022, 9, 5, 0, 0)) == date(2022, 9, 5)
    assert rain.rain_day(datetime(2022, 9, 4, 6, 0)) == date(2022, 9, 5)


D = date(2020, 6, 2)


def test_total_and_largest_step():
    whole = {3: 0.0, 6: 10.0, 9: 50.0, 12: 50.0, 15: 50.0, 18: 51.0, 21: 52.0, 24: 52.0}
    assert rain.day_total(D, {D: whole}) == (52.0, 40.0, "")
    assert rain.day_total(D, {D: {3: 0.0, 6: 10.0, 9: 50.0, 24: 52.0}}) == (52.0, None, "")


def test_impossible_value_is_dropped_and_said():
    mm, _, note = rain.day_total(D, {D: {21: 90.0, 24: 405.0}})
    assert mm == 90.0 and "above 180" in note and "at least" in note


def test_only_an_impossible_value_is_missing_not_dry():
    assert rain.day_total(D, {D: {24: 405.0}})[0] is None


def test_silence_is_missing_never_dry():
    assert rain.day_total(D, {}) == (None, None, "missing")
    assert rain.day_total(D, {D: {24: 0.0}})[0] == 0.0


def test_falling_total_is_marked():
    assert "falls" in rain.day_total(D, {D: {3: 30.0, 6: 10.0, 24: 40.0}})[2]


def test_which_day_a_report_takes():
    assert rain.day_for_report(date(2022, 9, 5), True) == date(2022, 9, 5)
    assert rain.day_for_report(date(2022, 9, 4), False) == date(2022, 9, 5)


def test_reading_a_file(tmp_path):
    f = tmp_path / "x.psv"
    f.write_text("Year|DATE|temperature|precipitation_3_hour|precipitation_24_hour\n"
                 "2013|2013-06-01T06:00:00|25|9|\n2020|2020-06-01T06:00:00|25|12|\n2020|2020-06-02T03:00:00|25||20\n"
                 "2020|2020-06-01T07:00:00|25|99|\n")
    assert rain.read(f) == {D: {3: 12.0, 24: 20.0}}


def full(stretch, day, time="", **k):
    return dict(row(stretch, day, **k), time_of_day=time, site="x.in", site_class="A", why_not="")


def test_hand_names_give_one_spot_and_no_name_leads_to_two():
    listed = [a for others in SAME.values() for a in others]
    assert len(listed) == len(set(listed)) and not set(listed) & set(SAME)
    assert SPOT["KR Circle underpass"] == SPOT["KR Circle"] == "KR Circle and underpass"


def test_load_drops_long_flyovers_and_places_outside_the_city(tmp_path):
    import json
    names = ["Peenya flyover, Tumakuru Road", "Mysuru Road at Kaniminike lake", "KR Circle"]
    f = tmp_path / "r.jsonl"
    f.write_text("\n".join(json.dumps(full(n, "2024-05-01")) for n in names))
    assert [r["usable"] for r in count.load([f])] == [False, False, True]


def test_a_record_takes_its_first_day_and_the_right_rain_day():
    rows = [full("X", "2024-05-02", "evening"), full("X", "2024-05-01", "morning"), full("Y", "2024-05-02", "before 08:30")]
    first = join.first_reports(rows, count.storms_of(rows))
    assert first[("X", date(2024, 5, 1))] == (date(2024, 5, 1), False, True)
    gauge = {date(2024, 5, 1): {24: 40.0}, date(2024, 5, 2): {24: 5.0}}
    k = ("X", date(2024, 5, 1))
    assert join.check(first, gauge)[k] == 5.0
    assert join.check(first, gauge, loose=True)[k] == 40.0
    assert join.check(first, gauge)[("Y", date(2024, 5, 1))] == 5.0


def test_storms_are_city_wide_even_when_one_class_is_counted_alone():
    rows = [full("X", "2022-09-05"), dict(full("Y", "2022-09-06"), site_class="B"), full("X", "2022-09-07")]
    storm = count.storms_of(rows)
    assert len(count.by_hand([r for r in rows if r["site_class"] == "A"], storm)) == 1


def test_a_site_whose_terms_cannot_be_read_is_not_counted(tmp_path):
    import json
    f = tmp_path / "r.jsonl"
    f.write_text(json.dumps(dict(full("X", "2024-05-01", src="https://newsfirstprime.com/a"), site="newsfirstprime.com")))
    assert count.load([f])[0]["site_class"] == "C"


def test_second_count_joins_the_doubtful_pairs_and_drops_a_closed_site(tmp_path):
    import json
    import count2
    a, b = tmp_path / "a.jsonl", tmp_path / "b.jsonl"
    a.write_text(json.dumps(full("SJP Road", "2024-05-01", src="https://x.in/1", )| {"place": "SJP Road"}))
    b.write_text("\n".join(json.dumps(r) for r in (
        full("Mysuru Road at KR Market", "2024-05-01") | {"place": "KR Market"},
        full("Silk Board junction", "2024-05-01") | {"place": "Silk Board", "site": "telanganatoday.com"})))
    old, fresh = count2.second([a], [b])
    assert old[0]["stretch"] == fresh[0]["stretch"] and fresh[1]["site_class"] == "C"
