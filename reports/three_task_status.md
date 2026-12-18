# Three Assigned Workstreams — Delivery Summary

## Task 1 — Project Setup + Data Ingestion
- Project structure, dependencies, pandas ingestion/profile script and AMFI code cross-check are included in the local consolidated package.
- 40/40 fund-master AMFI codes are represented in NAV history.
- Live NAV fetch script is configured for six specified AMFI codes; execute on an internet-connected machine to generate live CSVs.

## Task 2 — Data Cleaning + SQLite
- Cleaning logic and processed outputs are included in the consolidated package.
- Calendar NAV fill marks imputed dates explicitly.
- SQLite star schema and ten SQL analytics queries/results are included in the consolidated package.
- Original supplied project data includes 10 datasets.

## Task 3 — Fund Performance Analytics
- Daily returns calculated for 40 schemes using NAV_t / NAV_(t-1) - 1.
- 45,960 observed return records.
- Mean 0.063105%; median 0.034021%; 1st/99th percentiles -2.598194% / 2.761652%.
- Nine absolute moves above 5%; none above 10%.
- Per-scheme distribution metrics and validation report included.

## External/manual items
- Live mfapi.in fetch requires network access at execution time.
- A recorded dashboard demo still needs an actual screen recording.
- Drive upload is separate from this repository.
