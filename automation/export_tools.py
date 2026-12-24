"""Create the files that Power BI and Salesforce load.
Usage, from the project folder:  python automation/export_tools.py
"""
from weekly_run import ROOT, connect

con = connect()


def save(path, query):
    con.execute(f"COPY ({query}) TO '{(ROOT / path).as_posix()}' (HEADER)")
    print(path)


# Power BI star schema
save("powerbi/data/fact_lead.csv", """SELECT l.mql_id, l.origin, l.first_contact, s.seller_id, s.signed_on, s.days_to_sign,
  (s.seller_id IS NOT NULL)::INT AS signed FROM leads l LEFT JOIN seller s USING (mql_id) ORDER BY l.mql_id""")
save("powerbi/data/dim_seller.csv", """SELECT seller_id, rep, lead_type, segment, business_type, origin, signed_on, first_sale,
  days_to_first_sale, days_since_signing, (days_since_signing >= 90)::INT AS tracked,
  COALESCE(days_to_first_sale <= 90, FALSE)::INT AS active_90 FROM seller ORDER BY seller_id""")
save("powerbi/data/fact_order.csv", """SELECT o.order_id, o.seller_id, o.ordered_on, o.item_value,
  o.ordered_on - s.signed_on AS days_after_signing FROM orders o JOIN seller s USING (seller_id) ORDER BY o.ordered_on, o.order_id""")
save("powerbi/data/dim_date.csv", """SELECT d::DATE AS date, YEAR(d) AS year, 'Q' || QUARTER(d) AS quarter,
  STRFTIME(d, '%Y-%m') AS month FROM RANGE(DATE '2017-06-01', DATE '2019-01-01', INTERVAL 1 DAY) t(d)""")

# Salesforce sample: sellers signed in the last 150 days of data. Dates are moved so the last day of data is today.
save("salesforce/sellers.csv", """SELECT 'Seller ' || LEFT(seller_id, 8) AS Name, seller_id AS Seller_Key__c,
  signed_on + (CURRENT_DATE - as_of)::INTEGER AS Signed_On__c,
  first_sale + (CURRENT_DATE - as_of)::INTEGER AS First_Sale__c,
  rep AS Rep_Name__c, segment AS Segment__c, lead_type AS Lead_Type__c, origin AS Lead_Source__c
  FROM seller WHERE days_since_signing BETWEEN 0 AND 150 ORDER BY signed_on, seller_id""")
