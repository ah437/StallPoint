import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "automation"))
from weekly_run import TARGETING_TESTS, connect, table


@pytest.fixture(scope="module")
def con():
    return connect()


def test_no_rows_lost(con):
    assert con.execute("SELECT COUNT(*) FROM leads").fetchone()[0] == 8000
    assert con.execute("SELECT COUNT(*) FROM seller").fetchone()[0] == 842


def test_critical_checks_pass(con):
    assert not [c for c in table(con, "02_quality.sql") if c["severity"] == "critical" and c["issues"]]


def test_headline(con):
    row = table(con, "03_activation.sql")[0]
    assert (row["tracked_sellers"], row["active"], row["stalled"]) == (665, 291, 374)


def test_tracked_sellers_have_90_days_of_history(con):
    assert con.execute("SELECT MIN(days_since_signing) FROM tracked").fetchone()[0] >= 90


def test_checkin_groups_add_up(con):
    for row in table(con, "04_checkin_day.sql"):
        assert row["contacted"] == row["would_sell_anyway"] + row["stalled"]


def test_queue_only_holds_reachable_sellers_without_a_sale(con):
    table(con, "05_queue.sql")
    bad = con.execute("""SELECT COUNT(*) FROM queue q JOIN seller s USING (seller_id)
        WHERE s.first_sale IS NOT NULL OR q.days_left < 0 OR q.days_since_signing < 14""").fetchone()[0]
    assert bad == 0


def test_lead_type_targeting_is_not_stable(con):
    """Documents the negative result: the gap in the second test is far smaller than in the first."""
    gaps = []
    for train_end, test_start in TARGETING_TESTS:
        rows = table(con, "08_targeting_test.sql", train_end=train_end, test_start=test_start)
        gaps.append(rows[0]["active_pct"] - rows[1]["active_pct"])
    assert gaps[0] > 20 and gaps[1] < 5


def test_late_starter_value_used_in_the_business_case(con):
    assert table(con, "09_late_starter_value.sql")[0] == {"sellers": 87, "mean_value": 1024.06, "median_value": 454.6}


def test_pilot_groups_are_stable_and_roughly_even(con):
    first = table(con, "10_pilot_groups.sql")
    assert first == table(con, "10_pilot_groups.sql")
    # Checked on every signed seller, because one week's queue is too small to judge the split.
    share = con.execute("""SELECT AVG((('0x' || LEFT(MD5('stallpoint-pilot-1' || seller_id), 6))::INTEGER % 2 = 0)::INT)
        FROM seller""").fetchone()[0]
    assert 0.45 < share < 0.55


def test_pilot_run_never_lists_a_comparison_seller(tmp_path, monkeypatch):
    import csv

    import weekly_run
    monkeypatch.setattr(weekly_run, "connect", lambda: ready)
    ready = connect()
    real = weekly_run.ROOT
    monkeypatch.setattr(weekly_run, "sql", lambda name: (real / "sql" / name).read_text(encoding="utf-8"))
    monkeypatch.setattr(weekly_run, "ROOT", tmp_path)
    weekly_run.main(pilot=True)

    def ids(paths):
        return [r["seller_id"] for p in paths for r in csv.DictReader(p.open(encoding="utf-8"))]
    listed = ids((tmp_path / "output").glob("queue_*.csv"))
    held = ids([tmp_path / "output" / "comparison_group_do_not_contact.csv"])
    assert listed and held and not set(listed) & set(held)
