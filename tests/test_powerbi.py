"""Checks the Power BI project without Power BI.

Every field a visual or calculation uses must exist, visuals must fit without overlapping,
and the numbers listed in BUILD.md must match the data files. Only opening the report in
Power BI Desktop can prove that it draws well.
"""
import csv
import json
import re
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent / "powerbi"
MODEL = ROOT / "StallPoint.SemanticModel/definition"
PAGES = ROOT / "StallPoint.Report/definition/pages"


def model():
    fields, measures = {}, {}
    for path in (MODEL / "tables").glob("*.tmdl"):
        text = path.read_text(encoding="utf-8")
        fields[path.stem] = {c.strip("'") for c in re.findall(r"^\tcolumn (.+)$", text, re.M)}
        found = dict(re.findall(r"^\tmeasure '(.+?)' = (.+)$", text, re.M))
        measures |= found
        fields[path.stem] |= set(found)
    return fields, measures


def used(node):
    """Every (table, field) inside a visual."""
    if isinstance(node, list):
        return [x for n in node for x in used(n)]
    if not isinstance(node, dict):
        return []
    here = [(v["Expression"]["SourceRef"]["Entity"], v["Property"]) for k, v in node.items() if k in ("Column", "Measure")]
    return here + [x for v in node.values() for x in used(v)]


def test_loaded_columns_exist_in_the_files():
    for path in (MODEL / "tables").glob("*.tmdl"):
        for name, pairs in re.findall(r'Load\("(\w+)", \{(.+?)\}\)', path.read_text(encoding="utf-8")):
            with (ROOT / f"data/{name}.csv").open(encoding="utf-8") as f:
                have = next(csv.reader(f))
            wanted = re.findall(r'\{"(\w+)",', "{" + pairs)
            assert wanted and set(wanted) <= set(have)


def test_calculations_only_use_fields_that_exist():
    fields, measures = model()
    for name, dax in measures.items():
        for quoted, plain, field in re.findall(r"(?:'([^']+)'|(\w+))?\[([^\]]+)\]", dax):
            table = quoted or plain
            assert field in (fields[table] if table else measures), f"{name} uses {table}[{field}]"


def test_visuals_use_real_fields_fit_and_do_not_overlap():
    fields, _ = model()
    for page in PAGES.glob("*/page.json"):
        boxes = []
        for path in page.parent.glob("visuals/*/visual.json"):
            visual = json.loads(path.read_text(encoding="utf-8"))
            for table, field in used(visual):
                assert field in fields[table], f"{path.parent.name} uses {table}.{field}"
            p = visual["position"]
            x, y, right, bottom = p["x"], p["y"], p["x"] + p["width"], p["y"] + p["height"]
            assert right <= 1280 and bottom <= 720
            assert not any(x < b[2] and b[0] < right and y < b[3] and b[1] < bottom for b in boxes), path.parent.name
            boxes.append((x, y, right, bottom))


def test_numbers_to_check_in_the_guide_match_the_data():
    con = duckdb.connect()
    con.execute(f"CREATE VIEW s AS SELECT * FROM read_csv_auto('{(ROOT / 'data/dim_seller.csv').as_posix()}')")
    con.execute(f"CREATE VIEW l AS SELECT * FROM read_csv_auto('{(ROOT / 'data/fact_lead.csv').as_posix()}') WHERE first_contact >= DATE '2018-01-01'")

    def one(query):
        return con.execute(query).fetchone()
    tracked, stalled, late = one("""SELECT COUNT(*), COUNT(*) FILTER (WHERE active_90 = 0),
        COUNT(*) FILTER (WHERE days_to_first_sale > 90) FROM s WHERE tracked = 1""")
    queue = "FROM s WHERE days_to_first_sale IS NULL AND days_since_signing BETWEEN 14 AND 90"
    size, urgent, reps = one(f"SELECT COUNT(*), COUNT(*) FILTER (WHERE 90 - days_since_signing <= 14), COUNT(DISTINCT rep) {queue}")
    leads, signed = one("SELECT COUNT(*), SUM(signed) FROM l")
    anyway = one("SELECT COUNT(*) FROM s WHERE tracked = 1 AND active_90 = 1 AND days_to_first_sale > 30")[0]
    guide = (ROOT / "BUILD.md").read_text(encoding="utf-8")
    for label, value in {
        "No sale by day 90": f"{stalled / tracked:.1%}", "Sellers followed for 90 days": tracked, "Stalled sellers": stalled,
        "Stalled, but sold something later": late, "Would sell anyway, day 30 column": anyway, "Sellers to contact": size,
        "14 days or less until day 90": urgent, "Reps with sellers to contact": reps, "Hours needed": f"{size * 20 / 60:.1f}",
        "Leads": f"{leads:,}", "Signed": int(signed), "Leads that signed": f"{signed / leads:.1%}"}.items():
        assert f"| {label} | {value} |" in guide, (label, value)
