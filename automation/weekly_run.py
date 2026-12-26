"""Weekly StallPoint run: check the data, list stalled sellers per rep, log the result.
Usage, from the project folder:  python automation/weekly_run.py
Add --pilot to list only day-30 sellers in the check-in group and keep the comparison group off rep lists.
"""
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
TARGETING_TESTS = [("2018-03-31", "2018-04-01"), ("2018-02-28", "2018-03-01")]


def sql(name):
    return (ROOT / "sql" / name).read_text(encoding="utf-8")


def connect():
    con = duckdb.connect()
    con.execute(sql("01_load.sql").replace("'data/", f"'{ROOT.as_posix()}/data/"))
    return con


def table(con, name, **params):
    """Run a SQL file and return its rows as dictionaries."""
    cur = con.execute(sql(name), params) if params else con.execute(sql(name))
    columns = [c[0] for c in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main(pilot=False):
    start = time.perf_counter()
    con = connect()
    failed = []
    for check in table(con, "02_quality.sql"):
        print(f"{check['severity']:9}{check['issues']:>5}  {check['rule']}")
        if check["severity"] == "critical" and check["issues"]:
            failed.append(check["rule"])
    if failed:
        raise SystemExit("Stopped. Critical checks failed: " + ", ".join(failed))

    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    headline = table(con, "03_activation.sql")[0]
    print(f"\n{headline['stalled']} of {headline['tracked_sellers']} tracked sellers "
          f"({headline['stalled_pct']}%) had no sale within 90 days")

    for old in out.glob("queue_*.csv"):
        old.unlink()  # a rep with nobody to contact this week must not keep last week's list
    (out / "comparison_group_do_not_contact.csv").unlink(missing_ok=True)
    view = "queue"
    if pilot:
        table(con, "10_pilot_groups.sql")
        view = "(SELECT * FROM pilot_queue WHERE pilot_group = 'check-in')"
        held = con.execute("SELECT seller_id, rep, signed_on, days_left FROM pilot_queue "
                           "WHERE pilot_group = 'comparison' ORDER BY seller_id").fetchall()
        write_csv(out / "comparison_group_do_not_contact.csv",
                  [dict(zip(["seller_id", "rep", "signed_on", "days_left"], r)) for r in held])
        print(f"{len(held)} comparison sellers held back. For sales ops only, not for reps")
        by_rep = [{"rep": r, "to_contact": n} for r, n in con.execute(
            f"SELECT rep, COUNT(*) FROM {view} GROUP BY rep ORDER BY rep").fetchall()]
    else:
        by_rep = table(con, "05_queue.sql")
    for row in by_rep:
        cur = con.execute(f"SELECT * FROM {view} WHERE rep = ? ORDER BY rep_rank", [row["rep"]])
        columns = [c[0] for c in cur.description]
        rows = [dict(zip(columns, r), decision="", decided_on="") for r in cur.fetchall()]
        write_csv(out / f"queue_{row['rep'].replace(' ', '_').lower()}.csv", rows)
    total = sum(r["to_contact"] for r in by_rep)

    seconds = round(time.perf_counter() - start, 2)
    log = out / "run_log.csv"
    is_new = not log.exists()
    with log.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["run_at", "sellers_to_contact", "reps", "seconds"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), total, len(by_rep), seconds])
    print(f"{total} sellers to contact, split across {len(by_rep)} rep files in {seconds}s")


if __name__ == "__main__":
    main(pilot="--pilot" in sys.argv)
