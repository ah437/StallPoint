-- Lead sources, for leads first contacted from January 2018 on.
-- Earlier leads are left out because recorded wins only start in December 2017.
SELECT l.origin, COUNT(*) AS leads, COUNT(s.seller_id) AS signed,
       ROUND(100.0 * COUNT(s.seller_id) / COUNT(*), 1) AS signed_pct,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_of_leads,
       ROUND(100.0 * COUNT(s.seller_id) / SUM(COUNT(s.seller_id)) OVER (), 1) AS share_of_signed
FROM leads l LEFT JOIN seller s USING (mql_id)
WHERE l.first_contact >= DATE '2018-01-01'
GROUP BY l.origin ORDER BY leads DESC;
