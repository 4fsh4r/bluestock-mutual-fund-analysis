"""Master ETL runner for the final Bluestock MF capstone."""
from pathlib import Path
import argparse
from data_pipeline import run_pipeline

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = run_pipeline(args.project_root)
    print(f"ETL complete: {result['nav_rows']:,} NAV rows; {result['transaction_rows']:,} transactions.")
