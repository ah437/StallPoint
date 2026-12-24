-- How long does a lead stay worth chasing? Share of eventual signings reached by each lead age.
SELECT n.day AS lead_age,
       COUNT(*) FILTER (WHERE s.days_to_sign <= n.day) AS signed_by_then,
       ROUND(100.0 * COUNT(*) FILTER (WHERE s.days_to_sign <= n.day) / COUNT(*), 1) AS pct_of_signings
FROM seller s CROSS JOIN (VALUES (7), (14), (30), (60), (90), (180)) n(day)
WHERE s.first_contact >= DATE '2018-01-01'
GROUP BY n.day ORDER BY n.day;
