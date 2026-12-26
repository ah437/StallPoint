-- What is a seller worth who starts late but does start? Item value in the 90 days after a first sale,
-- for tracked sellers whose first sale came on day 31 to 90 and who can be followed for those 90 days.
WITH value AS (
  SELECT t.seller_id, SUM(o.item_value) AS item_value
  FROM tracked t JOIN orders o USING (seller_id)
  WHERE t.days_to_first_sale BETWEEN 31 AND 90 AND t.as_of - t.first_sale >= 90
    AND o.ordered_on - t.first_sale <= 90
  GROUP BY t.seller_id)
SELECT COUNT(*) AS sellers, ROUND(AVG(item_value), 2) AS mean_value, ROUND(MEDIAN(item_value), 2) AS median_value
FROM value;
