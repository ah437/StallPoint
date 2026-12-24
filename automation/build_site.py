"""Rebuild docs/index.html from docs/template.html and the current data.
Usage:  python automation/build_site.py
"""
import json

from weekly_run import ROOT, TARGETING_TESTS, connect, table

con = connect()
table(con, "05_queue.sql")
data = {
    "sellers": con.execute("""SELECT days_to_first_sale, segment, rep, active_90, LEFT(seller_id, 6)
        FROM tracked ORDER BY days_to_first_sale, seller_id""").fetchall(),
    "queue": con.execute("""SELECT LEFT(seller_id, 6), rep, segment, lead_type, days_since_signing, days_left
        FROM queue ORDER BY days_left, seller_id""").fetchall(),
    "sources": [[r["origin"], r["leads"], r["signed"]] for r in table(con, "06_lead_sources.sql")],
    "tests": [[r["active_pct"] for r in table(con, "08_targeting_test.sql", train_end=a, test_start=b)]
              for a, b in TARGETING_TESTS],
}
html = (ROOT / "docs/template.html").read_text(encoding="utf-8")
payload = json.dumps(data, separators=(",", ":"), default=float).replace("<", "\\u003c")
(ROOT / "docs/index.html").write_text(html.replace("/*DATA*/", payload), encoding="utf-8")
print("docs/index.html rebuilt")
