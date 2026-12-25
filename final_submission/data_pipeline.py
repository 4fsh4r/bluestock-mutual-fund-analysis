"""Clean core mutual-fund datasets and load SQLite facts."""
from pathlib import Path
import sqlite3
import pandas as pd

def clean_nav(path: Path) -> pd.DataFrame:
    """Validate and deduplicate NAV observations, then calculate daily returns."""
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["amfi_code", "date", "nav"])
    df = df[df["nav"] > 0].drop_duplicates(["amfi_code", "date"])
    df = df.sort_values(["amfi_code", "date"])
    df["daily_return_pct"] = df.groupby("amfi_code")["nav"].pct_change() * 100
    df["date"] = df["date"].dt.strftime("%Y-%m-%d")
    return df

def clean_transactions(path: Path) -> pd.DataFrame:
    """Standardise transaction labels and filter invalid dates/amounts."""
    df = pd.read_csv(path)
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")
    df["transaction_type"] = df["transaction_type"].astype(str).str.strip().str.title().replace({"Sip": "SIP"})
    return df.dropna(subset=["transaction_date", "amount_inr"]).query("amount_inr > 0")

def run_pipeline(project_root: Path) -> dict:
    """Create cleaned core CSVs and an indexed SQLite database."""
    raw, processed = project_root / "Datasets/raw", project_root / "Datasets/processed"
    processed.mkdir(parents=True, exist_ok=True)
    nav = clean_nav(raw / "02_nav_history.csv")
    tx = clean_transactions(raw / "08_investor_transactions.csv")
    nav.to_csv(processed / "nav_history_clean.csv", index=False)
    tx.to_csv(processed / "investor_transactions_clean.csv", index=False)
    db = processed / "bluestock_mf.db"
    with sqlite3.connect(db) as con:
        pd.read_csv(raw / "01_fund_master.csv").to_sql("dim_fund", con, if_exists="replace", index=False)
        nav.to_sql("fact_nav", con, if_exists="replace", index=False)
        tx.to_sql("fact_transactions", con, if_exists="replace", index=False)
        pd.read_csv(raw / "07_scheme_performance.csv").to_sql("fact_performance", con, if_exists="replace", index=False)
        con.execute("CREATE INDEX IF NOT EXISTS idx_nav_code_date ON fact_nav(amfi_code,date)")
        con.execute("CREATE INDEX IF NOT EXISTS idx_tx_date ON fact_transactions(transaction_date)")
    return {"nav_rows": len(nav), "transaction_rows": len(tx), "database": str(db)}
