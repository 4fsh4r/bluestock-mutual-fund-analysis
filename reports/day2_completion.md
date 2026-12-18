# Day 2 Completion — Data Cleaning + SQL Database Design

**Status:** Implemented and validated against the 10 CSV datasets supplied in the Bluestock capstone ZIP.

## Results

| Dataset | Cleaned rows |
|---|---:|
| Fund master | 40 |
| NAV history | 46,000 |
| AUM by fund house | 90 |
| Monthly SIP inflows | 48 |
| Category inflows | 144 |
| Industry folio count | 21 |
| Scheme performance | 40 |
| Investor transactions | 32,778 |
| Portfolio holdings | 322 |
| Benchmark indices | 8,050 |
| **Total** | **87,533** |

No exact duplicate rows were found in the supplied datasets. The 12 null SIP YoY growth values are retained because prior-year comparisons are unavailable. The 40 null daily-return values are expected first-observation values (one per scheme), not missing NAV values.

## Database

The generated `data/db/bluestock_mf.db` contains 10 tables: `dim_fund`, `fact_nav`, `fact_transactions`, `fact_performance`, `fact_portfolio_holdings`, `fact_benchmark_index`, `fact_aum_by_fund_house`, `fact_monthly_sip`, `fact_category_inflows`, and `fact_industry_folios`.

Validation completed: SQLite `integrity_check` returned `ok`; `foreign_key_check` returned no violations; all 10 analytical SQL queries executed successfully.

## Data-handling decisions

- NAV is sorted by scheme/date, validated as positive, and deduplicated by (`amfi_code`, `date`). Explicit null NAV cells are forward-filled only within the same scheme. No synthetic holiday dates are generated.
- Transactions are checked for positive amounts and standardized to the three supplied transaction types.
- Performance values are numeric. Negative Sharpe ratios and expense ratios outside 0.1%–2.5% are flagged rather than silently removed or changed.
- All fund-linked fact rows are checked against `dim_fund`.

## Re-run

Place the 10 source CSVs in `data/raw/` (the original timestamp-prefixed filenames are supported), then run:

```bash
python scripts/clean_and_load.py
```

The script writes ten `clean_*.csv` files to `data/processed/`, the SQLite database to `data/db/`, and a machine-readable audit to `reports/day2_data_quality_report.json`.
