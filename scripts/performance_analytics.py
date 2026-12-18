"""Fund performance analytics for all supplied AMFI schemes.
Run from repository root: python scripts/performance_analytics.py
"""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"
OUT=ROOT/"data"/"processed"
REPORT=ROOT/"reports"
OUT.mkdir(parents=True,exist_ok=True); REPORT.mkdir(parents=True,exist_ok=True)

# Use the raw observed NAV series; do not calculate distribution statistics
# from holiday/weekend rows created by forward filling.
nav=pd.read_csv(RAW/"02_nav_history.csv",dtype={"amfi_code":str},parse_dates=["date"])
nav["nav"]=pd.to_numeric(nav["nav"],errors="coerce")
nav=nav.dropna(subset=["amfi_code","date","nav"])
nav=nav[nav.nav>0].sort_values(["amfi_code","date"])
nav=nav.drop_duplicates(["amfi_code","date"],keep="last")
nav["daily_return"]=nav.groupby("amfi_code").nav.pct_change()
nav.to_csv(OUT/"daily_returns.csv",index=False)

rows=[]
for code,g in nav.groupby("amfi_code"):
    r=g.daily_return.dropna()
    if r.empty: continue
    wealth=(1+r).cumprod()
    dd=wealth/wealth.cummax()-1
    downside=r[r<0]
    rows.append({
      "amfi_code":code,"observations":len(r),
      "mean_daily_return_pct":r.mean()*100,
      "median_daily_return_pct":r.median()*100,
      "daily_volatility_pct":r.std()*100,
      "annualised_volatility_pct":r.std()*np.sqrt(252)*100,
      "min_daily_return_pct":r.min()*100,"max_daily_return_pct":r.max()*100,
      "p01_daily_return_pct":r.quantile(.01)*100,
      "p99_daily_return_pct":r.quantile(.99)*100,
      "negative_day_pct":(r<0).mean()*100,
      "positive_day_pct":(r>0).mean()*100,
      "outlier_days_abs_gt_5pct":int((r.abs()>.05).sum()),
      "sharpe_rf0":r.mean()/r.std()*np.sqrt(252) if r.std()>0 else np.nan,
      "sortino_rf0":r.mean()/downside.std()*np.sqrt(252) if len(downside)>1 and downside.std()>0 else np.nan,
      "max_drawdown_pct":dd.min()*100
    })
summary=pd.DataFrame(rows)
summary.to_csv(OUT/"daily_return_distribution_by_scheme.csv",index=False)
r=nav.daily_return.dropna()
report={
 "schemes_with_returns":int(summary.amfi_code.nunique()),
 "daily_return_observations":int(len(r)),
 "mean_daily_return_pct":float(r.mean()*100),
 "median_daily_return_pct":float(r.median()*100),
 "daily_volatility_pct":float(r.std()*100),
 "p01_pct":float(r.quantile(.01)*100),"p99_pct":float(r.quantile(.99)*100),
 "min_pct":float(r.min()*100),"max_pct":float(r.max()*100),
 "negative_day_pct":float((r<0).mean()*100),
 "positive_day_pct":float((r>0).mean()*100),
 "abs_return_gt_5pct_count":int((r.abs()>.05).sum()),
 "abs_return_gt_10pct_count":int((r.abs()>.10).sum())
}
lines=["# Daily NAV Return Distribution Validation",
"Formula: daily_return = NAV_t / NAV_(t-1) - 1.",
"Returns use consecutive observed NAV records, not calendar-filled values.",
"Outliers are flagged for review and are not automatically removed.",""]
lines += [f"- **{k}:** {v}" for k,v in report.items()]
lines += ["","Per-scheme metrics: `data/processed/daily_return_distribution_by_scheme.csv`.",
"Note: large moves may reflect corporate actions, NAV corrections or source anomalies."]
(REPORT/"daily_return_validation.md").write_text("\n".join(lines),encoding="utf-8")
print("\n".join(lines))
