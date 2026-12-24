-- One row per rule. "critical" rules stop the weekly run when issues > 0.
SELECT 'Duplicate lead id' AS rule, 'critical' AS severity, COUNT(*) - COUNT(DISTINCT mql_id) AS issues FROM leads
UNION ALL SELECT 'Duplicate seller id', 'critical', COUNT(*) - COUNT(DISTINCT seller_id) FROM deals
UNION ALL SELECT 'Signed seller with no matching lead', 'critical', (SELECT COUNT(*) FROM deals) - (SELECT COUNT(*) FROM seller)
UNION ALL SELECT 'First sale before signing', 'critical', COUNT(*) FILTER (WHERE days_to_first_sale < 0) FROM seller
UNION ALL SELECT 'Signed before first contact', 'warning', COUNT(*) FILTER (WHERE days_to_sign < 0) FROM seller
UNION ALL SELECT 'Lead source not recorded', 'warning', COUNT(*) FILTER (WHERE origin = 'not recorded') FROM leads
UNION ALL SELECT 'Company status missing', 'warning', COUNT(*) FILTER (WHERE has_company IS NULL) FROM deals
UNION ALL SELECT 'Declared revenue is zero', 'warning', COUNT(*) FILTER (WHERE declared_monthly_revenue = 0) FROM deals;
