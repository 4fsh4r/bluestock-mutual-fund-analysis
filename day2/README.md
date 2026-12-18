# Bluestock Day 2 — Data Cleaning + SQL Database Design

This folder contains the Day 2 SQL schema, 10 analytical queries, data dictionary and cleaning/validation reports.

## Generated deliverables
- 10 cleaned CSV datasets: `data/processed/` in the downloadable Day 2 bundle.
- SQLite database: `bluestock_mf.db`.
- `schema.sql`: dimensions, facts, primary and foreign keys.
- `queries.sql`: 10 analytical SQL queries.
- `data_dictionary.md`: dataset overview, column definitions, cleaning rules and schema design.
- `reports/`: cleaning audit and database verification results.

## Validation
10 source CSVs and 10 cleaned CSVs were processed. SQLite loaded 12 tables. The foreign-key check returned no violations and all 10 SQL statements executed successfully in smoke tests.

The fund-house AUM source is modeled at fund-house grain. Missing NAV values are forward-filled only on existing dated rows; no artificial weekend observations are generated.
