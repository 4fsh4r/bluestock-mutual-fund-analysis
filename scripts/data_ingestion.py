"""Inspect every supplied CSV: shape, dtypes, head, and basic anomalies."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def main():
    files = sorted(RAW.glob("*.csv"))
    if len(files) != 10:
        raise RuntimeError(f"Expected 10 source CSV files, found {len(files)}")
    for path in files:
        df = pd.read_csv(path)
        print(f"\\n=== {path.name} ===")
        print("shape:", df.shape)
        print("dtypes:\\n", df.dtypes.to_string())
        print("head:\\n", df.head().to_string(index=False))
        print("missing cells:", int(df.isna().sum().sum()))
        print("exact duplicate rows:", int(df.duplicated().sum()))


if __name__ == "__main__":
    main()
