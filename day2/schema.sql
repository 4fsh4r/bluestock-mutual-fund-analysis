PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS dim_fund (
 fund_key INTEGER PRIMARY KEY, amfi_code INTEGER NOT NULL UNIQUE,
 fund_house TEXT, scheme_name TEXT, category TEXT, sub_category TEXT, plan TEXT,
 launch_date TEXT, benchmark TEXT, expense_ratio_pct REAL, exit_load_pct REAL,
 min_sip_amount INTEGER, min_lumpsum_amount INTEGER, fund_manager TEXT,
 risk_category TEXT, sebi_category_code TEXT
);
CREATE TABLE IF NOT EXISTS dim_fund_house (
 fund_house_key INTEGER PRIMARY KEY, fund_house TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS dim_date (
 date_key INTEGER PRIMARY KEY, full_date TEXT NOT NULL UNIQUE, year INTEGER,
 quarter INTEGER, month INTEGER, month_name TEXT, day INTEGER, day_of_week TEXT, is_weekend INTEGER
);
CREATE TABLE IF NOT EXISTS fact_nav (
 fund_key INTEGER NOT NULL, date_key INTEGER NOT NULL, nav REAL,
 PRIMARY KEY(fund_key,date_key),
 FOREIGN KEY(fund_key) REFERENCES dim_fund(fund_key),
 FOREIGN KEY(date_key) REFERENCES dim_date(date_key)
);
CREATE TABLE IF NOT EXISTS fact_transactions (
 transaction_id INTEGER PRIMARY KEY, fund_key INTEGER NOT NULL, date_key INTEGER NOT NULL,
 investor_id TEXT, transaction_type TEXT, amount_inr REAL, state TEXT, city TEXT,
 city_tier TEXT, age_group TEXT, gender TEXT, annual_income_lakh REAL, payment_mode TEXT, kyc_status TEXT,
 FOREIGN KEY(fund_key) REFERENCES dim_fund(fund_key),
 FOREIGN KEY(date_key) REFERENCES dim_date(date_key)
);
CREATE TABLE IF NOT EXISTS fact_performance (
 performance_id INTEGER PRIMARY KEY, fund_key INTEGER NOT NULL UNIQUE,
 return_1yr_pct REAL, return_3yr_pct REAL, return_5yr_pct REAL, benchmark_3yr_pct REAL,
 alpha REAL, beta REAL, sharpe_ratio REAL, sortino_ratio REAL, std_dev_ann_pct REAL,
 max_drawdown_pct REAL, aum_crore REAL, expense_ratio_pct REAL, morningstar_rating INTEGER,
 risk_grade TEXT, expense_ratio_out_of_range INTEGER, anomaly_flag INTEGER,
 FOREIGN KEY(fund_key) REFERENCES dim_fund(fund_key)
);
CREATE TABLE IF NOT EXISTS fact_aum (
 fund_house_key INTEGER NOT NULL, date_key INTEGER NOT NULL, aum_lakh_crore REAL,
 aum_crore REAL, num_schemes INTEGER, PRIMARY KEY(fund_house_key,date_key),
 FOREIGN KEY(fund_house_key) REFERENCES dim_fund_house(fund_house_key),
 FOREIGN KEY(date_key) REFERENCES dim_date(date_key)
);
CREATE TABLE IF NOT EXISTS portfolio_holdings (
 amfi_code INTEGER, stock_symbol TEXT, stock_name TEXT, sector TEXT, weight_pct REAL,
 market_value_cr REAL, current_price_inr REAL, portfolio_date TEXT
);
CREATE TABLE IF NOT EXISTS benchmark_indices (date TEXT, index_name TEXT, close_value REAL);
CREATE TABLE IF NOT EXISTS monthly_sip_inflows (
 month TEXT PRIMARY KEY, sip_inflow_crore REAL, active_sip_accounts_crore REAL,
 new_sip_accounts_lakh REAL, sip_aum_lakh_crore REAL, yoy_growth_pct REAL
);
CREATE TABLE IF NOT EXISTS category_inflows (month TEXT, category TEXT, net_inflow_crore REAL, PRIMARY KEY(month,category));
CREATE TABLE IF NOT EXISTS industry_folio_count (
 month TEXT PRIMARY KEY, total_folios_crore REAL, equity_folios_crore REAL,
 debt_folios_crore REAL, hybrid_folios_crore REAL, others_folios_crore REAL
);
