-- Headline: how many tracked sellers made a sale within 90 days of signing?
SELECT COUNT(*) AS tracked_sellers,
       COUNT(*) FILTER (WHERE active_90) AS active,
       COUNT(*) FILTER (WHERE NOT active_90) AS stalled,
       ROUND(100.0 * AVG((NOT active_90)::INT), 1) AS stalled_pct,
       COUNT(*) FILTER (WHERE first_sale IS NOT NULL AND NOT active_90) AS sold_after_day_90
FROM tracked;
