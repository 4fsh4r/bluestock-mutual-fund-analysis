# Bluestock Mutual Fund Analytics Capstone

## Project structure
- data/raw/: ten supplied CSV source files (included in the Day 1 submission ZIP).
- data/processed/: generated audit JSON and fetched NAV outputs.
- scripts/: CSV ingestion, data-quality audit, fund-master exploration and live NAV fetch.
- sql/: database schema and analytical queries.
- reports/: project brief and Day 1 audit/completion reports.
- notebooks/ and dashboard/: reserved for later project days.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python scripts/data_ingestion.py --skip-nav
```

Fetch the six configured MFAPI histories (internet required):
```bash
python scripts/live_nav_fetch.py
```

## Verified Day 1 checks
All 10 supplied CSVs contain 87,533 rows. Fund master contains 40 unique AMFI codes and all 40 are present in NAV history (100% coverage). There are zero exact duplicate rows. The monthly SIP file contains 12 missing yoy_growth_pct values, retained as null.

AMFI codes are identifiers; their digits do not encode fund house, category or risk. Use fund-master/API metadata.
See reports/data_quality_report.md for the audit.

## Fund Performance Analytics
- `scripts/performance_analytics.py` computes daily returns for all 40 schemes from observed NAV dates.
- `reports/daily_return_validation.md` records the distribution validation.
- `data/processed/daily_return_validation_summary.csv` contains the headline distribution statistics.
- Formula: daily_return = NAV_t / NAV_(t-1) - 1.
- Supplied-series validation: 45,960 daily return observations; 40 schemes; 9 absolute daily moves above 5%; none above 10%.
- Calendar-filled dates are not used for return distribution statistics.


## Dashboard Development — Power BI / Tableau

The dashboard deliverable is organized as a four-page mutual-fund analytics report:

1. **Industry Overview** — AUM, SIP inflows, folio growth and fund-house overview.
2. **Fund Performance** — scheme-level NAV/performance comparisons and benchmark context.
3. **Investor Analytics** — transaction activity, investor behaviour and portfolio composition.
4. **SIP & Market Trends** — monthly SIP trends and category-wise inflows.

### Dashboard deliverable files

The Windows-ready submission package contains:
- Four page-level dashboard PNG exports in `Reports/`.
- Consolidated dashboard PDF in `Reports/Dashboard.pdf`.
- All ten supplied CSV datasets in `Datasets/`.
- Power Query staging script and reference-query instructions.
- DAX measures, Power BI theme JSON, model setup notes and build guide.
- Python data preparation script in `Source Code/`.

### Build the native Power BI report

The repository package includes the data preparation and Power BI setup assets. To create the native `.pbix` file, open Power BI Desktop on Windows, load the CSVs using the supplied Power Query instructions, create the relationships and visuals from `Documentation/PowerBI_Build_Guide.txt`, then save as `bluestock_mf_dashboard.pbix`.

**Data coverage note:** the supplied source files have different date ranges. NAV and benchmark history extend through 29 May 2026; investor transactions run from 1 January 2024 to 30 May 2025; category inflows cover FY2025; and portfolio holdings are a 31 December 2025 snapshot. Dashboard labels should retain these distinctions rather than imply a common reporting date.
