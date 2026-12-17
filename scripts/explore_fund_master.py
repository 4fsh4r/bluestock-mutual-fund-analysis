"""Summarise fund-master dimensions and AMFI scheme-code coverage."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
fund_path = next(RAW.glob("*fund_master.csv"))
nav_path = next(RAW.glob("*nav_history.csv"))
fund = pd.read_csv(fund_path, dtype={"amfi_code": "string"})
nav = pd.read_csv(nav_path, dtype={"amfi_code": "string"})

for col in ["fund_house", "category", "sub_category", "risk_grade"]:
    if col in fund.columns:
        print(f"\\nUnique {col} ({fund[col].nunique(dropna=True)}):")
        print(sorted(fund[col].dropna().astype(str).unique()))

fund_codes = set(fund.amfi_code.dropna().astype(str))
nav_codes = set(nav.amfi_code.dropna().astype(str))
print("\\nFund master scheme count:", len(fund))
print("Unique fund-master AMFI codes:", len(fund_codes))
print("Unique NAV AMFI codes:", len(nav_codes))
print("Fund codes absent from NAV:", sorted(fund_codes - nav_codes))
print("NAV codes absent from fund master:", sorted(nav_codes - fund_codes))
print("\\nAMFI scheme codes are identifiers, not a reliably decodable taxonomy. Resolve scheme attributes from fund-master fields.")
