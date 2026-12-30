-- ECB quotes foreign currency units per euro. Hold the foreign invoice fixed.
WITH pairs AS (
 SELECT currency, day, rate,
 lag(rate) OVER (PARTITION BY currency ORDER BY day) AS booking_rate
 FROM rates
)
SELECT currency, day, booking_rate / rate - 1 AS extra_eur_per_euro
FROM pairs WHERE booking_rate IS NOT NULL ORDER BY currency, day
