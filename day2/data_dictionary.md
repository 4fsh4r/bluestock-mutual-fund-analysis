# Bluestock Mutual Fund — Data Dictionary

All 10 supplied CSV datasets were cleaned and exported under `data/processed/`. Original inputs are retained under `data/raw/`. Dates use ISO `YYYY-MM-DD` (monthly series use `YYYY-MM`); invalid numeric values are null rather than fabricated.

| Dataset | Source | Rows | Business purpose |
|---|---|---:|---|
| fund_master_cleaned.csv | 01_fund_master.csv | 40 | Fund master attributes; AMFI code identifies a scheme. |
| nav_history_cleaned.csv | 02_nav_history.csv | 46,000 | Daily NAV by AMFI code and date. |
| aum_by_fund_house_cleaned.csv | 03_aum_by_fund_house.csv | 90 | AUM and scheme count aggregated by fund house and date. |
| monthly_sip_inflows_cleaned.csv | 04_monthly_sip_inflows.csv | 48 | Monthly SIP inflow, accounts, SIP AUM and reported YoY growth. |
| category_inflows_cleaned.csv | 05_category_inflows.csv | 144 | Monthly net inflows by fund category. |
| industry_folio_count_cleaned.csv | 06_industry_folio_count.csv | 21 | Folio counts split by equity, debt, hybrid and other categories. |
| scheme_performance_cleaned.csv | 07_scheme_performance.csv | 40 | Scheme returns, benchmark, risk metrics, AUM, expense ratio and rating. |
| investor_transactions_cleaned.csv | 08_investor_transactions.csv | 32,778 | Investor transactions, dates, amounts, geography, payment and KYC attributes. |
| portfolio_holdings_cleaned.csv | 09_portfolio_holdings.csv | 322 | Scheme portfolio securities, sectors, weights and market values. |
| benchmark_indices_cleaned.csv | 10_benchmark_indices.csv | 8,050 | Daily benchmark index closing values. |

## Column definitions and types

- **fund_master:** `amfi_code` INTEGER (scheme identifier); `fund_house`, `scheme_name`, `category`, `sub_category`, `plan`, `benchmark`, `fund_manager`, `risk_category`, `sebi_category_code` TEXT; `launch_date` DATE; `expense_ratio_pct`, `exit_load_pct` REAL; `min_sip_amount`, `min_lumpsum_amount` INTEGER.
- **nav_history:** `amfi_code` INTEGER; `date` DATE; `nav` REAL (per-unit net asset value).
- **aum_by_fund_house:** `date` DATE; `fund_house` TEXT; `aum_lakh_crore`, `aum_crore` REAL; `num_schemes` INTEGER.
- **monthly_sip_inflows:** `month` YYYY-MM; `sip_inflow_crore`, `active_sip_accounts_crore`, `new_sip_accounts_lakh`, `sip_aum_lakh_crore`, `yoy_growth_pct` REAL.
- **category_inflows:** `month` YYYY-MM; `category` TEXT; `net_inflow_crore` REAL.
- **industry_folio_count:** `month` YYYY-MM; `total_folios_crore`, `equity_folios_crore`, `debt_folios_crore`, `hybrid_folios_crore`, `others_folios_crore` REAL.
- **scheme_performance:** `amfi_code` INTEGER; `scheme_name`, `fund_house`, `category`, `plan`, `risk_grade` TEXT; return, benchmark, alpha, beta, Sharpe, Sortino, volatility, drawdown, AUM and expense-ratio measures REAL; `morningstar_rating` INTEGER; `expense_ratio_out_of_range`, `anomaly_flag` BOOLEAN.
- **investor_transactions:** `investor_id`, `transaction_type`, `state`, `city`, `city_tier`, `age_group`, `gender`, `payment_mode`, `kyc_status` TEXT; `transaction_date` DATE; `amfi_code` INTEGER; `amount_inr`, `annual_income_lakh` REAL.
- **portfolio_holdings:** `amfi_code` INTEGER; `stock_symbol`, `stock_name`, `sector` TEXT; `weight_pct`, `market_value_cr`, `current_price_inr` REAL; `portfolio_date` DATE.
- **benchmark_indices:** `date` DATE; `index_name` TEXT; `close_value` REAL.

## Cleaning rules
- NAV rows sorted by AMFI code and date; duplicate scheme/date rows removed; missing NAVs forward-filled within each scheme on existing dated rows only; NAV <= 0 set null. No synthetic weekend rows were created.
- Transaction types standardized to `SIP`, `Lumpsum`, `Redemption`; amounts <= 0 set null; KYC statuses standardized to `Verified`, `Pending`, `Rejected`, `In Progress`. Unknown enum values retained for review.
- Scheme performance measures coerced to numeric. Expense ratios outside 0.1%–2.5% and suspicious performance metrics are flagged, not silently deleted.
- Exact duplicates removed where applicable; invalid numeric/date values become null.

## SQLite star schema
- `dim_fund(fund_key)`, `dim_date(date_key)`, and `dim_fund_house(fund_house_key)` are dimensions.
- `fact_nav`: one scheme/date; foreign keys to dim_fund and dim_date.
- `fact_transactions`: one transaction; foreign keys to dim_fund and dim_date.
- `fact_performance`: one performance snapshot per fund; foreign key to dim_fund.
- `fact_aum`: one fund-house/date; foreign keys to dim_fund_house and dim_date.
- Supporting source tables: `portfolio_holdings`, `benchmark_indices`, `monthly_sip_inflows`, `category_inflows`, `industry_folio_count`.

AUM in the source is aggregated at fund-house level, so it is modeled against `dim_fund_house` rather than incorrectly assigned to an individual scheme. Query #3 calculates SIP YoY growth from investor transaction amounts; query #10 reports the source's monthly industry SIP growth.
