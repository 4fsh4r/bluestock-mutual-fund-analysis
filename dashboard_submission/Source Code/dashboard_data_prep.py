"""Bluestock Mutual Fund Dashboard - data validation utility."""
import argparse
from pathlib import Path
import pandas as pd

FILES = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv",
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="../Datasets")
    parser.add_argument("--output-dir", default="../Reports/validation")
    args = parser.parse_args()
    data_dir, out = Path(args.data_dir), Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    results = []
    for table, filename in FILES.items():
        frame = pd.read_csv(data_dir / filename)
        results.append({
            "table": table, "file": filename, "rows": len(frame),
            "columns": len(frame.columns),
            "duplicate_rows": int(frame.duplicated().sum()),
            "missing_cells": int(frame.isna().sum().sum()),
        })
    report = pd.DataFrame(results)
    report.to_csv(out / "data_validation_summary.csv", index=False)
    print(report.to_string(index=False))

if __name__ == "__main__":
    main()
