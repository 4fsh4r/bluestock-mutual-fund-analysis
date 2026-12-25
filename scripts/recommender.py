"""Risk-grade fund recommender using the supplied scheme-performance file."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw"
PERFORMANCE_FILE = next(DATA.glob("*07_scheme_performance.csv"))
RISK_MAP = {"Low": ["Low"], "Moderate": ["Moderate", "Moderately High"],
            "High": ["High", "Very High"]}

def recommend(risk_appetite: str, top_n: int = 3) -> pd.DataFrame:
    appetite = risk_appetite.strip().title()
    if appetite not in RISK_MAP:
        raise ValueError("Risk appetite must be Low, Moderate, or High.")
    df = pd.read_csv(PERFORMANCE_FILE)
    df = df[df["risk_grade"].isin(RISK_MAP[appetite])].copy()
    df["sharpe_ratio"] = pd.to_numeric(df["sharpe_ratio"], errors="coerce")
    return (df.dropna(subset=["sharpe_ratio"])
              .sort_values(["sharpe_ratio", "return_3yr_pct"], ascending=False)
              .head(top_n)[["scheme_name","fund_house","category","risk_grade",
                            "sharpe_ratio","return_3yr_pct","std_dev_ann_pct",
                            "max_drawdown_pct","expense_ratio_pct"]]
              .reset_index(drop=True))

if __name__ == "__main__":
    choice = input("Risk appetite (Low / Moderate / High): ")
    try:
        result = recommend(choice)
        print(result.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
        result.to_csv("recommendations_preview.csv", index=False)
    except (ValueError, StopIteration) as exc:
        print(f"Unable to recommend funds: {exc}")
