-- Analytical star-schema core (SQLite)
CREATE TABLE dim_fund (amfi_code TEXT PRIMARY KEY, fund_house TEXT, scheme_name TEXT, category TEXT, sub_category TEXT, plan TEXT, benchmark TEXT, expense_ratio_pct REAL, risk_category TEXT);
CREATE TABLE fact_nav (amfi_code TEXT NOT NULL, nav_date TEXT NOT NULL, nav REAL NOT NULL, daily_return REAL, PRIMARY KEY(amfi_code,nav_date));
CREATE TABLE fact_transactions (investor_id TEXT, transaction_date TEXT, amfi_code TEXT, transaction_type TEXT, amount_inr REAL, state TEXT, city TEXT, city_tier TEXT, age_group TEXT, gender TEXT, annual_income_lakh REAL, payment_mode TEXT, kyc_status TEXT);
CREATE TABLE fact_performance (amfi_code TEXT PRIMARY KEY, return_1yr_pct REAL, return_3yr_pct REAL, return_5yr_pct REAL, benchmark_3yr_pct REAL, alpha REAL, beta REAL, sharpe_ratio REAL, sortino_ratio REAL, std_dev_ann_pct REAL, max_drawdown_pct REAL, aum_crore REAL, expense_ratio_pct REAL, morningstar_rating INTEGER, risk_grade TEXT);
CREATE TABLE fact_portfolio (amfi_code TEXT, stock_symbol TEXT, stock_name TEXT, sector TEXT, weight_pct REAL, market_value_cr REAL, current_price_inr REAL, portfolio_date TEXT);
