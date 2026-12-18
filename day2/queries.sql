-- 1. Top 5 funds by AUM
SELECT f.scheme_name, p.aum_crore FROM fact_performance p JOIN dim_fund f USING(fund_key) ORDER BY p.aum_crore DESC LIMIT 5;
-- 2. Average NAV per month and fund
SELECT f.scheme_name, substr(d.full_date,1,7) AS month, ROUND(AVG(n.nav),4) AS avg_nav FROM fact_nav n JOIN dim_fund f USING(fund_key) JOIN dim_date d USING(date_key) GROUP BY f.scheme_name, substr(d.full_date,1,7) ORDER BY month, f.scheme_name;
-- 3. SIP year-over-year growth
WITH yearly AS (SELECT d.year, SUM(t.amount_inr) AS sip_amount FROM fact_transactions t JOIN dim_date d USING(date_key) WHERE t.transaction_type='SIP' GROUP BY d.year)
SELECT year, sip_amount, ROUND(100.0*(sip_amount-LAG(sip_amount) OVER(ORDER BY year))/NULLIF(LAG(sip_amount) OVER(ORDER BY year),0),2) AS yoy_growth_pct FROM yearly ORDER BY year;
-- 4. Transactions by state
SELECT state, COUNT(*) AS transaction_count, SUM(amount_inr) AS total_amount_inr FROM fact_transactions GROUP BY state ORDER BY transaction_count DESC;
-- 5. Funds with expense ratio below 1%
SELECT scheme_name, expense_ratio_pct FROM dim_fund WHERE expense_ratio_pct < 1.0 ORDER BY expense_ratio_pct;
-- 6. Monthly AUM trend by fund house
SELECT h.fund_house, d.full_date, a.aum_crore FROM fact_aum a JOIN dim_fund_house h USING(fund_house_key) JOIN dim_date d USING(date_key) ORDER BY h.fund_house, d.full_date;
-- 7. Top 10 funds by 5-year return
SELECT f.scheme_name, p.return_5yr_pct FROM fact_performance p JOIN dim_fund f USING(fund_key) ORDER BY p.return_5yr_pct DESC LIMIT 10;
-- 8. Transaction mix by type
SELECT transaction_type, COUNT(*) AS txn_count, SUM(amount_inr) AS total_amount_inr FROM fact_transactions GROUP BY transaction_type ORDER BY total_amount_inr DESC;
-- 9. Funds underperforming their benchmark over 3 years
SELECT f.scheme_name, p.return_3yr_pct, p.benchmark_3yr_pct, ROUND(p.return_3yr_pct-p.benchmark_3yr_pct,2) AS excess_return_pct FROM fact_performance p JOIN dim_fund f USING(fund_key) WHERE p.return_3yr_pct < p.benchmark_3yr_pct ORDER BY excess_return_pct;
-- 10. Monthly SIP inflow and reported YoY growth
SELECT month, sip_inflow_crore, yoy_growth_pct FROM monthly_sip_inflows ORDER BY month;
