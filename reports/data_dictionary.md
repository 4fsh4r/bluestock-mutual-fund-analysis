# Data Dictionary — Bluestock Mutual Fund Analytics

Source: the ten CSV datasets supplied in the Bluestock capstone ZIP. Cleaned CSVs are written to `data/processed/clean_*.csv`; SQLite output is `data/db/bluestock_mf.db`. Date values use ISO `YYYY-MM-DD`. Monetary units are preserved in the source column names.

| Source dataset | SQLite table | Grain / key | Main fields |
|---|---|---|---|
| `fund_master` | `dim_fund` | One row per `amfi_code` (PK) | fund_house, scheme_name, category, sub_category, plan, launch_date, benchmark, expense_ratio_pct, risk_category, minimum investments, fund_manager |
| `nav_history` | `fact_nav` | Scheme + NAV date; composite PK | nav, daily_return; scheme code FK |
| `investor_transactions` | `fact_transactions` | One row per transaction | investor_id, transaction_date, amfi_code, transaction_type, amount_inr, state/city, city_tier, age_group, gender, annual_income_lakh, payment_mode, kyc_status |
| `scheme_performance` | `fact_performance` | One row per scheme; scheme code PK/FK | 1/3/5-year returns, benchmark_3yr_pct, alpha, beta, Sharpe, Sortino, volatility, max drawdown, AUM, expense ratio, rating, risk grade |
| `portfolio_holdings` | `fact_portfolio_holdings` | Scheme + holding + portfolio date | stock_symbol, stock_name, sector, weight_pct, market_value_cr, current_price_inr |
| `benchmark_indices` | `fact_benchmark_index` | Index + date; composite PK | date, index_name, close_value |
| `aum_by_fund_house` | `fact_aum_by_fund_house` | Fund house + date; composite PK | aum_lakh_crore, aum_crore, num_schemes |
| `monthly_sip_inflows` | `fact_monthly_sip` | One row per month | sip_inflow_crore, active_sip_accounts_crore, new_sip_accounts_lakh, sip_aum_lakh_crore, yoy_growth_pct |
| `category_inflows` | `fact_category_inflows` | Category + month; composite PK | category, net_inflow_crore |
| `industry_folio_count` | `fact_industry_folios` | One row per month | total_folios_crore, equity_folios_crore, debt_folios_crore, hybrid_folios_crore, others_folios_crore |

## Cleaning and validation rules

- Parse dates/months and write ISO dates.
- Remove exact duplicate rows; deduplicate fund master by `amfi_code` and NAV by (`amfi_code`, `date`).
- NAV must be positive. Explicit null NAV cells are forward-filled only within the same scheme after chronological sorting. No artificial weekend/holiday NAV rows are generated.
- Transaction amounts must be positive. Recognized transaction labels are standardized to `SIP`, `Lumpsum`, or `Redemption`; KYC labels are title-cased.
- Performance measures are numeric. Negative Sharpe ratios are flagged, not removed. Expense ratios outside 0.1%–2.5% are flagged for review, not silently changed.
- Missing SIP `yoy_growth_pct` values are retained because a prior-year comparison is unavailable.
- Fund-linked fact rows must reference a scheme code present in `dim_fund`.

## Data provenance

The ten CSVs are the supplied Bluestock capstone project datasets. Source fields and units are retained; this dictionary does not claim independent verification of underlying market data.
