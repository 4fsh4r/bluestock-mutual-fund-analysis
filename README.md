# Bluestock Mutual Fund Analytics Capstone

An end-to-end mutual-fund analytics project covering data ingestion, cleaning, SQLite modelling, exploratory analysis, performance and risk metrics, advanced analytics, and dashboard/reporting deliverables.

## Evaluation deliverables

| ID | Deliverable | Repository location / implementation |
|---|---|---|
| D1 | ETL pipeline | `scripts/` — ingestion, cleaning/loading and live NAV fetch utilities |
| D2 | SQLite database | `sql/schema.sql`, `sql/queries.sql`, `day2/schema.sql`, `day2/queries.sql`; database files are intentionally excluded from Git |
| D3 | EDA | `notebooks/` and data-quality/audit material under `reports/` |
| D4 | Performance metrics | `scripts/performance_analytics.py`, `sql/performance_analytics_queries.sql`, validation summary under `data/processed/` |
| D5 | Interactive dashboard | `dashboard/` and dashboard build assets/documentation in the submission materials; a native PBIX must be saved from Power BI Desktop |
| D6 | Advanced analytics | Advanced risk, cohort, recommendation and simulation work should be placed in `notebooks/05_advanced_analytics.ipynb` and supporting scripts |
| D7 | Final report and slides | `reports/` |

## Repository structure

- `data/raw/` — original source CSVs (large/raw data may be supplied separately).
- `data/processed/` — reproducible processed outputs and validation summaries.
- `scripts/` — Python ingestion, cleaning, NAV retrieval and analytics.
- `sql/` — SQLite schema and analytical queries.
- `notebooks/` — reproducible analysis notebooks.
- `dashboard/` — dashboard assets and build documentation.
- `reports/` — audit reports, data dictionary and final project documentation.
- `day2/` — database schema, queries, data dictionary and verification outputs.

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the ingestion pipeline (where the source data is available):

```powershell
python scripts/data_ingestion.py --skip-nav
python scripts/clean_and_load.py
python scripts/performance_analytics.py
```

Live NAV retrieval requires an internet connection:

```powershell
python scripts/live_nav_fetch.py
```

## Dashboard specification

The four-page dashboard is designed around:
1. **Industry Overview** — AUM, SIP inflows, folio growth and fund-house overview.
2. **Fund Performance** — scheme-level NAV and return comparisons with benchmark context.
3. **Investor Analytics** — transaction activity, investor behaviour and portfolio composition.
4. **SIP & Market Trends** — monthly SIP trends and category-wise inflows.

Each page should include at least two working slicers/filters. Use explicit units in field names and chart labels. A native `.pbix` is a Power BI Desktop artifact and should only be marked complete after it has been opened, validated and saved in Power BI Desktop.

## Methodology and data-quality notes

- Calculate simple daily returns as `NAV_t / NAV_(t-1) - 1`.
- Use observed NAV dates for return statistics. If a calendar business-day series is required for charting, reindex and forward-fill only for the relevant display/valuation purpose; do not treat forward-filled zero returns as observed market returns.
- Annualise trading-day metrics using 252 trading days where appropriate.
- State the benchmark, risk-free-rate assumption, confidence level and historical window for risk metrics.
- Keep source date coverage visible because the ten datasets do not share a common reporting period.
- Identify simulated or synthetic investor records clearly; do not present them as real investor behaviour.
- Never commit credentials, API keys, personal data, or generated SQLite `.db` files.

## Validation already documented

The initial source-data audit recorded 87,533 rows across the ten supplied CSV files, 40 unique AMFI scheme codes, complete scheme-code coverage in the NAV history, and no exact duplicate rows. The detailed audit and validation notes are available under `reports/` and `day2/`.

## Reproducibility

Use relative paths based on the project root, retain raw inputs unchanged, and regenerate processed data and metrics from scripts/notebooks. Review the output validation reports before using results in the final report or presentation.

## Disclaimer

This project is an educational analytics exercise, not investment advice. Historical returns and modelled scenarios do not guarantee future performance.
