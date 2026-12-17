# Bluestock Mutual Fund Analytics Capstone

## Project structure
- `data/raw/`: ten original project CSVs and project brief (not uploaded in this initial GitHub source-code commit).
- `data/processed/`: cleaned dataset outputs (not uploaded in this initial GitHub source-code commit).
- `scripts/`: CSV inspection, live NAV fetch and fund-master exploration.
- `sql/`: analytical schema and example queries.
- `reports/`: data dictionary, quality report and Day 1 completion record.
- `notebooks/`, `dashboard/`: reserved for subsequent deliverables.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python scripts/data_ingestion.py
```

To fetch the six configured schemes from mfapi.in (internet required):
```bash
python scripts/live_nav_fetch.py
```

## Data integrity
Raw source files should remain unchanged. Missing SIP values are retained as null rather than fabricated. Refer to `reports/data_quality_report.md` and `reports/data_dictionary.md` for documented checks and definitions.

## Status
Day 1 local ingestion foundation and validation report prepared. Live API retrieval requires an internet-connected environment. Dataset binaries and raw CSVs are not included in this initial GitHub upload; add the supplied source datasets under `data/raw/` before running ingestion.
