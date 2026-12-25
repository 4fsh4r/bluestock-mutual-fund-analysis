# Bluestock MF Capstone — Final Release

This folder contains the final release notes and runnable ETL entry point for the capstone.

## Dataset snapshot
- 10 datasets; 87,533 source rows
- 40 schemes; 46,000 NAV observations (Jan 2022–May 2026)
- 32,778 investor transaction examples (simulated)
- 90 AMC AUM observations; 48 SIP months; 8,050 benchmark observations

## Run
Install pandas and run:
```bash
python final_submission/run_pipeline.py --project-root .
```

The final report and 12-slide deck are included in the downloadable submission ZIP generated in this conversation. The dashboard is a local HTML preview, not a hosted BI service.

## Key findings
December 2025 SIP inflow in the supplied data is ₹31,002 crore and active SIP accounts are 9.35 crore. Latest AUM snapshot: SBI MF ₹12.50 lakh crore, ICICI Prudential MF ₹10.74 lakh crore, HDFC MF ₹9.30 lakh crore. Mean reported 3-year scheme return is 14.09%; mean Sharpe ratio is 1.36.

**Caveats:** transaction data is simulated. Risk metrics are supplied precomputed values and require independent reconciliation. Educational use only; not investment advice.
