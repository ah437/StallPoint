"""Rebuild data/derived/seller_orders.csv from the full Olist download.
Usage:  python automation/prepare_data.py path/to/olist_csv_folder
"""
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
source = Path(sys.argv[1]).as_posix()
duckdb.connect().execute(f"""COPY (
  SELECT i.seller_id, i.order_id, MIN(o.order_purchase_timestamp) AS ordered_at,
         o.order_status, ROUND(SUM(i.price), 2) AS item_value
  FROM read_csv_auto('{source}/olist_order_items_dataset.csv') i
  JOIN read_csv_auto('{source}/olist_orders_dataset.csv') o USING (order_id)
  WHERE i.seller_id IN (
    SELECT seller_id FROM read_csv_auto('{ROOT.as_posix()}/data/raw/olist_closed_deals_dataset.csv'))
  GROUP BY i.seller_id, i.order_id, o.order_status ORDER BY ordered_at, i.order_id, i.seller_id
) TO '{(ROOT / 'data/derived/seller_orders.csv').as_posix()}' (HEADER)""")
