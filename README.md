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
