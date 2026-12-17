# Data quality report — Day 1 status

## Verification status

The ten original CSV datasets were not present in the accessible repository or connected file library when this report was checked on 17 December 2026. Therefore, the figures and cross-dataset results below are **not verified** and must not be treated as completed analysis.

| Required check | Status |
|---|---|
| Load all 10 supplied CSV files | Blocked — source files unavailable |
| Print shape, dtypes and head | Pending |
| Identify missing values and duplicates | Pending |
| Explore fund houses, categories, sub-categories and risk grades | Pending |
| Validate fund-master AMFI codes against NAV history | Pending — both source datasets required |
| Download six MFAPI scheme histories | Script prepared; execution/output not verified |

## Required next action

Place the ten original CSV files supplied by BlueStock in `data/raw/`, then run:

```bash
python scripts/data_ingestion.py
python scripts/live_nav_fetch.py
```

Generate the data-quality summary from the actual source files and retain the original raw datasets unchanged. Do not impute missing values or claim full code coverage unless the executed checks support it.

## AMFI scheme codes

An AMFI scheme code is an identifier used to retrieve a particular mutual-fund scheme from MFAPI. It is not a code that can safely be decoded into fund house or category; use the returned scheme metadata to verify those attributes.
