WITH ranked AS (
 SELECT buyer, day, row_number() over(partition by buyer order by day) AS visit
 FROM days
), pairs AS (
 SELECT buyer, min(day) AS first_day, max(case when visit=2 then day end) AS second_day
 FROM ranked GROUP BY buyer
), eligible AS (
 SELECT substr(first_day,1,7) AS cohort, julianday(second_day)-julianday(first_day) AS gap
 FROM pairs WHERE first_day BETWEEN '2011-01-01' AND '2011-08-31'
)
SELECT cohort, count(*) AS buyers,
       count(case when gap<=30 then 1 end) AS by30,
       count(case when gap<=60 then 1 end) AS by60,
       count(case when gap<=90 then 1 end) AS by90
FROM eligible GROUP BY cohort ORDER BY cohort
