WITH history AS (
 SELECT buyer, julianday(:cut)-julianday(max(day)) recency,
        count(*) frequency, sum(pennies)/100.0 spend
 FROM days WHERE day BETWEEN date(:cut,'-119 days') AND :cut GROUP BY buyer
), outcome AS (
 SELECT buyer,sum(pennies)/100.0 revenue FROM days
 WHERE day>:cut AND day<=date(:cut,'+90 days') GROUP BY buyer
)
SELECT recency,frequency,spend,revenue IS NULL,coalesce(revenue,0)
FROM history LEFT JOIN outcome USING(buyer) ORDER BY buyer
