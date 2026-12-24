-- Weekly work list on the last day of data. Sellers closest to day 90 come first within each rep.
CREATE OR REPLACE VIEW queue AS
SELECT seller_id, rep, segment, lead_type, origin, signed_on, days_since_signing,
       90 - days_since_signing AS days_left,
       ROW_NUMBER() OVER (PARTITION BY rep ORDER BY days_since_signing DESC, seller_id) AS rep_rank
FROM seller
WHERE first_sale IS NULL AND days_since_signing BETWEEN 14 AND 90;

SELECT rep, COUNT(*) AS to_contact, MIN(days_left) AS fewest_days_left
FROM queue GROUP BY rep ORDER BY to_contact DESC, rep;
