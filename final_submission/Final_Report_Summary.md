# Final Report Summary

## Executive summary
The platform consolidates ten packaged datasets into a reproducible Python/SQLite workflow and produces EDA, performance and dashboard outputs. The archive contains 87,533 rows across 40 schemes, 46,000 NAV records and 32,778 simulated transaction examples.

## Findings
- December 2025 SIP inflow: ₹31,002 crore; active SIP accounts: 9.35 crore.
- Latest AUM snapshot: SBI MF ₹12.50 lakh crore; ICICI Prudential MF ₹10.74 lakh crore; HDFC MF ₹9.30 lakh crore.
- Mean reported 3-year return: 14.09%; mean Sharpe ratio: 1.36.
- Highest reported 3-year return in the file: SBI Small Cap Regular, 23.39%.

## ETL
NAV is parsed, validated, sorted, deduplicated and enriched with daily percentage returns. Transaction rows are parsed and filtered for valid dates and positive amounts. SQLite stores fund, NAV, transaction and performance facts.

## Limitations
Investor transactions are simulated. Scheme-level risk metrics are precomputed source values and are not fully recalculated against benchmark histories. Data is a static snapshot. Dashboard is a local HTML preview, not a hosted BI deployment.

## Recommendations
Add verified live source connectors, incremental ETL, automated tests, explicit benchmark mapping and documented risk-free-rate methodology. Publish a governed BI dashboard after source licensing and privacy review.
