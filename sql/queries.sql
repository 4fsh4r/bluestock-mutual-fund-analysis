-- 1 Top 5 funds by scheme-level AUM
SELECT scheme_name,fund_house,aum_crore FROM scheme_performance ORDER BY aum_crore DESC LIMIT 5;
-- 2 Average monthly NAV by scheme
SELECT amfi_code,substr(date,1,7) month,AVG(nav) avg_nav FROM nav_history GROUP BY amfi_code,month ORDER BY amfi_code,month;
-- 3 SIP inflow trend and supplied YoY growth
SELECT month,sip_inflow_crore,yoy_growth_pct FROM monthly_sip_inflows ORDER BY month;
-- 4 Transactions by state
SELECT state,SUM(amount_inr) total_amount,COUNT(*) transactions FROM investor_transactions GROUP BY state ORDER BY total_amount DESC;
-- 5 Funds with expense ratio below 1%
SELECT amfi_code,scheme_name,fund_house,expense_ratio_pct FROM fund_master WHERE expense_ratio_pct<1 ORDER BY expense_ratio_pct;
-- 6 Transaction type mix
SELECT transaction_type,COUNT(*) txn_count,SUM(amount_inr) amount FROM investor_transactions GROUP BY transaction_type;
-- 7 Net inflows by category
SELECT category,SUM(net_inflow_crore) net_inflow FROM category_inflows GROUP BY category ORDER BY net_inflow DESC;
-- 8 Sector exposure
SELECT sector,SUM(weight_pct) summed_weight FROM portfolio_holdings GROUP BY sector ORDER BY summed_weight DESC;
-- 9 NAV coverage by fund
SELECT f.amfi_code,f.scheme_name,COUNT(n.date) nav_rows FROM fund_master f LEFT JOIN nav_history n USING(amfi_code) GROUP BY f.amfi_code,f.scheme_name;
-- 10 Industry folio trend
SELECT month,total_folios_crore,equity_folios_crore,debt_folios_crore,hybrid_folios_crore FROM industry_folio_count ORDER BY month;
