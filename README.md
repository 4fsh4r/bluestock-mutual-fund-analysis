# Bluestock Mutual Fund Analytics Capstone

An end-to-end mutual-fund analytics project covering data ingestion, cleaning, SQLite modelling, exploratory analysis, performance and risk metrics, advanced analytics, and dashboard/reporting deliverables.

## Evaluation deliverables

| ID | Deliverable | Repository location / implementation |
|---|---|---|
| D1 | ETL pipeline | `scripts/` and `final_submission/` |
| D2 | SQLite database | `sql/` and the downloadable final submission package |
| D3 | EDA | `notebooks/` and `reports/` |
| D4 | Performance metrics | `scripts/performance_analytics.py` and final report |
| D5 | Interactive dashboard | `dashboard/`; local HTML dashboard preview is included in final package |
| D6 | Advanced analytics | Benchmark/risk analysis notes and performance review |
| D7 | Final report and slides | Downloadable final submission package; report and 12-slide deck |

## Repository structure

- `data/raw/` — original source data (large datasets may be supplied separately).
- `data/processed/` — processed outputs and validation summaries.
- `scripts/` — Python ingestion, cleaning, NAV retrieval and analytics.
- `sql/` — SQLite schema and analytical queries.
- `notebooks/` — reproducible analysis notebooks.
- `dashboard/` — dashboard assets and build documentation.
- `reports/` — audit reports, data dictionary and project documentation.
- `final_submission/` — final release README, master ETL runner, pipeline utilities, report summary and demo recording guide.

## Setup

Python 3.10+ recommended. Install dependencies from the project requirements file. Run the pipeline from the project root when the source datasets are available.

## Methodology and data-quality notes

- Calculate simple daily returns as `NAV_t / NAV_(t-1) - 1`.
- Use observed NAV dates for return statistics; do not manufacture weekend/holiday returns.
- Annualise trading-day metrics using 252 trading days where appropriate.
- State benchmark, risk-free-rate assumption, confidence level and historical window for risk metrics.
- Keep source date coverage visible because datasets do not share a common reporting period.
- Identify simulated or synthetic investor records clearly; do not present them as real investor behaviour.
- Never commit credentials, API keys or personal data.

## Final capstone snapshot

The packaged project contains 10 datasets and 87,533 rows: 40 schemes, 46,000 NAV observations, 32,778 simulated investor transactions, 90 AUM records, 48 SIP months, 144 category-flow rows, 21 folio observations, 322 holdings and 8,050 benchmark observations.

The final report records a December 2025 SIP inflow of ₹31,002 crore and 9.35 crore active SIP accounts in the supplied series. Latest AMC AUM values are SBI MF ₹12.50 lakh crore, ICICI Prudential MF ₹10.74 lakh crore and HDFC MF ₹9.30 lakh crore. Mean reported 3-year scheme return is 14.09% and mean Sharpe ratio is 1.36.

**Important limitations:** investor transactions are simulated sample records; scheme-level risk metrics are supplied precomputed values and need independent reconciliation; the dashboard preview is local HTML, not a hosted Power BI/Tableau deployment. The downloadable final ZIP contains the 18-page report, 12-slide presentation, complete local folder structure, processed datasets, SQLite database and dashboard visuals.

## Disclaimer

This project is an educational analytics exercise, not investment advice. Historical returns and modelled scenarios do not guarantee future performance.
