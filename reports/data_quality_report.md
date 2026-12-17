# Day 1 — Data Ingestion & Quality Report

| Dataset | Rows | Columns | Missing cells | Duplicate rows |
|---|---:|---:|---:|---:|
| 01_fund_master.csv | 40 | 15 | 0 | 0 |
| 02_nav_history.csv | 46,000 | 3 | 0 | 0 |
| 03_aum_by_fund_house.csv | 90 | 5 | 0 | 0 |
| 04_monthly_sip_inflows.csv | 48 | 6 | 12 | 0 |
| 05_category_inflows.csv | 144 | 3 | 0 | 0 |
| 06_industry_folio_count.csv | 21 | 6 | 0 | 0 |
| 07_scheme_performance.csv | 40 | 19 | 0 | 0 |
| 08_investor_transactions.csv | 32,778 | 13 | 0 | 0 |
| 09_portfolio_holdings.csv | 322 | 8 | 0 | 0 |
| 10_benchmark_indices.csv | 8,050 | 3 | 0 | 0 |
| **Total** | **87,533** | — | **12** | **0** |

## Verified checks
- All 10 supplied CSVs inspected and readable; zero exact duplicate rows.
- 40 unique AMFI codes in fund_master and 40 in nav_history; 100% coverage, no missing codes.
- NAV dates: 2022-01-03 through 2026-05-29; no invalid dates or non-positive NAV values.
- 12 missing cells occur only in monthly_sip_inflows.csv / yoy_growth_pct; retain as null, not zero.

## Fund master
- Fund houses (10): Aditya Birla Sun Life MF, Axis Mutual Fund, DSP Mutual Fund, HDFC Mutual Fund, ICICI Prudential MF, Kotak Mahindra MF, Mirae Asset MF, Nippon India MF, SBI Mutual Fund, UTI Mutual Fund.
- Categories: Debt, Equity.
- Sub-categories (12): ELSS, Flexi Cap, Gilt, Index, Index/ETF, Large & Mid Cap, Large Cap, Liquid, Mid Cap, Short Duration, Small Cap, Value.
- Risk grades: High, Low, Moderate, Moderately High, Very High.

AMFI scheme codes are identifiers, not encoded AMC/category/risk values. Use master/API metadata for descriptive attributes.

## Live NAV
The six MFAPI fetches are implemented but must be run in an internet-enabled environment: python scripts/live_nav_fetch.py. This report does not claim that live requests were completed here.
