-- Daily returns by scheme from observed NAV rows
WITH returns AS (
  SELECT amfi_code, date, nav,
         nav / LAG(nav) OVER (PARTITION BY amfi_code ORDER BY date) - 1.0 AS daily_return
  FROM nav_history
)
SELECT amfi_code, COUNT(daily_return) AS observations,
       AVG(daily_return) AS mean_daily_return,
       MIN(daily_return) AS min_daily_return,
       MAX(daily_return) AS max_daily_return
FROM returns
GROUP BY amfi_code
ORDER BY amfi_code;

-- Return distribution percentiles should be computed in Python/pandas
-- because SQLite does not provide a portable percentile aggregate.
