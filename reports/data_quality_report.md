# Data quality report

| Dataset | Rows | Columns | Missing cells | Exact duplicates |
|---|---:|---:|---:|---:|
| portfolio_holdings | 322 | 8 | 0 | 0 |
| monthly_sip_inflows | 48 | 6 | 12 | 0 |
| nav_history | 46,000 | 3 | 0 | 0 |
| industry_folio_count | 21 | 6 | 0 | 0 |
| benchmark_indices | 8,050 | 3 | 0 | 0 |
| aum_by_fund_house | 90 | 5 | 0 | 0 |
| investor_transactions | 32,778 | 13 | 0 | 0 |
| fund_master | 40 | 15 | 0 | 0 |
| scheme_performance | 40 | 19 | 0 | 0 |
| category_inflows | 144 | 3 | 0 | 0 |

## Cross-dataset checks
- Fund-master schemes: 40
- AMFI codes represented in NAV: 40
- Fund-master codes absent from NAV: none
- NAV codes absent from fund master: none
- Monthly SIP inflows contains 12 missing cells; retained as null because no defensible imputation is specified.
- No exact duplicate rows were found in the ten supplied CSVs.
