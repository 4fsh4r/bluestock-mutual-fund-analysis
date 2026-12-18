-- 1. Top 5 schemes by AUM.
SELECT f.scheme_name,f.fund_house,p.aum_crore FROM fact_performance p JOIN dim_fund f USING(amfi_code) ORDER BY p.aum_crore DESC LIMIT 5;
-- 2. Average monthly NAV per scheme.
SELECT amfi_code,substr(nav_date,1,7) AS month,ROUND(AVG(nav),4) AS avg_nav FROM fact_nav GROUP BY amfi_code,substr(nav_date,1,7) ORDER BY amfi_code,month;
-- 3. SIP inflow trend and supplied YoY growth.
SELECT month,sip_inflow_crore,yoy_growth_pct FROM fact_monthly_sip ORDER BY month;
-- 4. Transactions by state.
SELECT state,COUNT(*) AS transaction_count,ROUND(SUM(amount_inr),2) AS total_amount_inr FROM fact_transactions GROUP BY state ORDER BY total_amount_inr DESC;
-- 5. Funds with expense ratio below 1%.
SELECT amfi_code,scheme_name,fund_house,expense_ratio_pct FROM dim_fund WHERE expense_ratio_pct<1 ORDER BY expense_ratio_pct;
-- 6. Transaction type mix.
SELECT transaction_type,COUNT(*) AS transaction_count,ROUND(SUM(amount_inr),2) AS total_amount_inr FROM fact_transactions GROUP BY transaction_type ORDER BY total_amount_inr DESC;
-- 7. Net inflows by category.
SELECT category,ROUND(SUM(net_inflow_crore),2) AS net_inflow_crore FROM fact_category_inflows GROUP BY category ORDER BY net_inflow_crore DESC;
-- 8. Portfolio sector exposure.
SELECT sector,ROUND(SUM(weight_pct),2) AS summed_weight_pct,COUNT(*) AS holding_rows FROM fact_portfolio_holdings GROUP BY sector ORDER BY summed_weight_pct DESC;
-- 9. NAV coverage by scheme, including schemes with no NAV observations.
SELECT f.amfi_code,f.scheme_name,COUNT(n.nav_date) AS nav_observations,MIN(n.nav_date) AS first_nav_date,MAX(n.nav_date) AS last_nav_date FROM dim_fund f LEFT JOIN fact_nav n USING(amfi_code) GROUP BY f.amfi_code,f.scheme_name ORDER BY nav_observations DESC;
-- 10. Industry folio trend.
SELECT month,total_folios_crore,equity_folios_crore,debt_folios_crore,hybrid_folios_crore,others_folios_crore FROM fact_industry_folios ORDER BY month;
