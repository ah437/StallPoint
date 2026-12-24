-- If the team contacts every seller with no sale by day N, who does it reach?
SELECT n.day AS checkin_day,
       COUNT(*) FILTER (WHERE t.days_to_first_sale IS NULL OR t.days_to_first_sale > n.day) AS contacted,
       COUNT(*) FILTER (WHERE t.days_to_first_sale > n.day AND t.active_90) AS would_sell_anyway,
       COUNT(*) FILTER (WHERE NOT t.active_90) AS stalled
FROM tracked t CROSS JOIN (VALUES (7), (14), (21), (30), (45), (60)) n(day)
GROUP BY n.day ORDER BY n.day;
