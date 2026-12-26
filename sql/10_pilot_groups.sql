-- Pilot: sellers with no sale by day 30, split in two by a hash of their id.
-- The same seller always lands in the same group, and nobody chooses who gets help.
CREATE OR REPLACE VIEW pilot_queue AS
SELECT seller_id, rep, segment, lead_type, origin, signed_on, days_since_signing,
       90 - days_since_signing AS days_left,
       CASE WHEN ('0x' || LEFT(MD5('stallpoint-pilot-1' || seller_id), 6))::INTEGER % 2 = 0
            THEN 'check-in' ELSE 'comparison' END AS pilot_group,
       ROW_NUMBER() OVER (PARTITION BY rep, pilot_group ORDER BY days_since_signing DESC, seller_id) AS rep_rank
FROM seller
WHERE first_sale IS NULL AND days_since_signing BETWEEN 30 AND 90;

SELECT pilot_group, COUNT(*) AS sellers FROM pilot_queue GROUP BY pilot_group ORDER BY pilot_group;
