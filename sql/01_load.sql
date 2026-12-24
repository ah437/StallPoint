-- Load the files and build one row per signed seller.
-- Cancelled and unavailable orders do not count as a sale.
CREATE OR REPLACE TABLE leads AS
SELECT mql_id, first_contact_date::DATE AS first_contact, COALESCE(origin, 'not recorded') AS origin
FROM read_csv_auto('data/raw/olist_marketing_qualified_leads_dataset.csv');

CREATE OR REPLACE TABLE deals AS
SELECT * FROM read_csv_auto('data/raw/olist_closed_deals_dataset.csv');

CREATE OR REPLACE TABLE orders AS
SELECT seller_id, order_id, ordered_at::DATE AS ordered_on, item_value
FROM read_csv_auto('data/derived/seller_orders.csv')
WHERE order_status NOT IN ('canceled', 'unavailable');

CREATE OR REPLACE TABLE seller AS
WITH first_sale AS (
  SELECT seller_id, MIN(ordered_on) AS first_sale FROM orders GROUP BY seller_id),
as_of AS (SELECT MAX(ordered_on) AS today FROM orders)
SELECT d.seller_id, d.mql_id, d.sr_id AS rep_id,
       'Rep ' || LPAD(DENSE_RANK() OVER (ORDER BY d.sr_id)::VARCHAR, 2, '0') AS rep,
       COALESCE(d.lead_type, 'not recorded') AS lead_type,
       COALESCE(d.business_segment, 'not recorded') AS segment,
       COALESCE(d.business_type, 'not recorded') AS business_type,
       l.origin, l.first_contact, d.won_date::DATE AS signed_on, f.first_sale,
       f.first_sale - d.won_date::DATE AS days_to_first_sale,
       d.won_date::DATE - l.first_contact AS days_to_sign,
       a.today AS as_of, a.today - d.won_date::DATE AS days_since_signing
FROM deals d JOIN leads l USING (mql_id) LEFT JOIN first_sale f USING (seller_id) CROSS JOIN as_of a;

-- Sellers signed early enough to watch for a full 90 days.
CREATE OR REPLACE VIEW tracked AS
SELECT *, COALESCE(days_to_first_sale <= 90, FALSE) AS active_90
FROM seller WHERE days_since_signing >= 90;
