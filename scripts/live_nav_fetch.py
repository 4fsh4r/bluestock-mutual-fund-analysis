"""Fetch live historical NAV data from mfapi.in for project-listed scheme codes."""
from pathlib import Path
import time

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "live_nav"
OUT.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "HDFC_Top_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}


def main():
    for name, code in SCHEMES.items():
        try:
            response = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
            response.raise_for_status()
            rows = response.json().get("data", [])
            df = pd.DataFrame(rows)
            if not df.empty:
                df["amfi_code"] = code
                df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
                df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
                df = df.dropna(subset=["date", "nav"]).sort_values("date")
            df.to_csv(OUT / f"{name}_{code}_nav.csv", index=False)
            print(name, len(df))
        except requests.RequestException as exc:
            print("Fetch failed", name, exc)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
