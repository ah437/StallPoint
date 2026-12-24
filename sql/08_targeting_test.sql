-- Can lead type tell us who will become active? Learn on earlier sellers, test on later ones.
-- Parameters: $train_end, $test_start. Rates are pulled toward the average for small groups.
WITH base AS (SELECT AVG(active_90::INT) AS rate FROM tracked WHERE signed_on <= $train_end::DATE),
learned AS (
  SELECT t.lead_type, (SUM(t.active_90::INT) + 20 * b.rate) / (COUNT(*) + 20) >= b.rate AS favoured
  FROM tracked t CROSS JOIN base b WHERE t.signed_on <= $train_end::DATE GROUP BY t.lead_type, b.rate)
SELECT COALESCE(l.favoured, FALSE) AS favoured, COUNT(*) AS sellers,
       ROUND(100.0 * AVG(t.active_90::INT), 1) AS active_pct
FROM tracked t LEFT JOIN learned l USING (lead_type)
WHERE t.signed_on >= $test_start::DATE
GROUP BY 1 ORDER BY 1 DESC;
