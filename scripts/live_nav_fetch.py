"""Fetch all six Day 1 scheme histories from MFAPI."""
# Keep this runner independently executable in CI; data_ingestion.fetch_all owns retries and CSV output.
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from data_ingestion import fetch_all
if __name__=="__main__":
    results=fetch_all()
    failures=[r for r in results if r.get("status")!="success"]
    if failures:
        raise SystemExit(f"{len(failures)} scheme fetches failed; inspect data/processed/fetched_scheme_metadata.csv")
    print("All six scheme histories fetched successfully.")
