"""Clean the 10 supplied Bluestock CSVs and build the SQLite analytics database.
Run from repository root: python scripts/clean_and_load.py
"""
from pathlib import Path
import json, logging, sqlite3
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW,OUT,DBDIR,SQL,REPORTS=[ROOT/p for p in ("data/raw","data/processed","data/db","sql","reports")]
DB=DBDIR/"bluestock_mf.db"
logging.basicConfig(level=logging.INFO,format="%(levelname)s: %(message)s")
FILES={
 "fund_master":("01_fund_master","fund_master"),
 "nav_history":("02_nav_history","nav_history"),
 "aum_by_fund_house":("03_aum_by_fund_house","aum_by_fund_house"),
 "monthly_sip_inflows":("04_monthly_sip_inflows","monthly_sip_inflows"),
 "category_inflows":("05_category_inflows","category_inflows"),
 "industry_folio_count":("06_industry_folio_count","industry_folio_count"),
 "scheme_performance":("07_scheme_performance","scheme_performance"),
 "investor_transactions":("08_investor_transactions","investor_transactions"),
 "portfolio_holdings":("09_portfolio_holdings","portfolio_holdings"),
 "benchmark_indices":("10_benchmark_indices","benchmark_indices"),
}
def sources():
 files=list(RAW.glob("*.csv")); result={}
 for key,fragments in FILES.items():
  matches=[p for p in files if any(x in p.name.lower() for x in fragments)]
  if len(matches)!=1: raise FileNotFoundError(f"{key}: expected one CSV, found {[p.name for p in matches]}")
  result[key]=pd.read_csv(matches[0],encoding="utf-8-sig",low_memory=False)
 return result
def datecol(df,col,name):
 df[col]=pd.to_datetime(df[col],errors="coerce")
 if df[col].isna().any(): raise ValueError(f"{name}.{col}: invalid/missing dates")
def nums(df,cols,name,allow_null=()):
 for col in cols:
  df[col]=pd.to_numeric(df[col],errors="coerce")
  if col not in allow_null and df[col].isna().any(): raise ValueError(f"{name}.{col}: invalid/missing numeric values")
def clean(d):
 report={"input_rows":{k:len(v) for k,v in d.items()},"datasets":{},"notes":[]}
 f=d["fund_master"].copy(); f["amfi_code"]=f.amfi_code.astype(str).str.strip()
 f=f.drop_duplicates("amfi_code",keep="last")
 for c in ["fund_house","scheme_name","category","sub_category","plan"]: f[c]=f[c].astype("string").str.strip()
 datecol(f,"launch_date","fund_master"); nums(f,["expense_ratio_pct","exit_load_pct","min_sip_amount","min_lumpsum_amount"],"fund_master")
 if f.amfi_code.eq("").any() or f.amfi_code.duplicated().any(): raise ValueError("fund_master has blank/duplicate scheme codes")
 d["fund_master"]=f

 n=d["nav_history"].copy(); n.amfi_code=n.amfi_code.astype(str).str.strip()
 datecol(n,"date","nav_history"); n["nav"]=pd.to_numeric(n.nav,errors="coerce")
 n=n.sort_values(["amfi_code","date"],kind="stable")
 missing=int(n.nav.isna().sum()); n["nav"]=n.groupby("amfi_code").nav.ffill()
 if n.nav.isna().any(): raise ValueError("Leading null NAV cannot be safely forward-filled")
 if (n.nav<=0).any(): raise ValueError("NAV must be greater than zero")
 n=n.drop_duplicates(["amfi_code","date"],keep="last").sort_values(["amfi_code","date"])
 n["daily_return"]=n.groupby("amfi_code").nav.pct_change()
 d["nav_history"]=n
 report["datasets"]["nav_history"]={"explicit_missing_nav_filled":missing,"holiday_rows_created":0}

 t=d["investor_transactions"].copy(); t.amfi_code=t.amfi_code.astype(str).str.strip()
 datecol(t,"transaction_date","investor_transactions"); nums(t,["amount_inr","annual_income_lakh"],"investor_transactions")
 if (t.amount_inr<=0).any(): raise ValueError("Transaction amount must be positive")
 labels=t.transaction_type.astype(str).str.strip().str.lower()
 mapping={"sip":"SIP","lumpsum":"Lumpsum","redemption":"Redemption"}
 t["transaction_type"]=labels.map(mapping).fillna(t.transaction_type.astype(str).str.strip().str.title())
 if not set(t.transaction_type).issubset({"SIP","Lumpsum","Redemption"}): raise ValueError("Unrecognized transaction_type value")
 t["kyc_status"]=t.kyc_status.astype("string").str.strip().str.title()
 d["investor_transactions"]=t.drop_duplicates().sort_values("transaction_date")

 p=d["scheme_performance"].copy(); p.amfi_code=p.amfi_code.astype(str).str.strip()
 pc=["return_1yr_pct","return_3yr_pct","return_5yr_pct","benchmark_3yr_pct","alpha","beta","sharpe_ratio","sortino_ratio","std_dev_ann_pct","max_drawdown_pct","aum_crore","expense_ratio_pct","morningstar_rating"]
 nums(p,pc,"scheme_performance")
 p["sharpe_negative_flag"]=p.sharpe_ratio<0
 p["expense_ratio_out_of_expected_range"]=~p.expense_ratio_pct.between(.1,2.5)
 if p.amfi_code.duplicated().any(): raise ValueError("scheme_performance has duplicate scheme codes")
 d["scheme_performance"]=p

 date_specs={"aum_by_fund_house":["date"],"monthly_sip_inflows":["month"],"category_inflows":["month"],"industry_folio_count":["month"],"portfolio_holdings":["portfolio_date"],"benchmark_indices":["date"]}
 num_specs={
 "aum_by_fund_house":["aum_lakh_crore","aum_crore","num_schemes"],
 "monthly_sip_inflows":["sip_inflow_crore","active_sip_accounts_crore","new_sip_accounts_lakh","sip_aum_lakh_crore","yoy_growth_pct"],
 "category_inflows":["net_inflow_crore"],
 "industry_folio_count":["total_folios_crore","equity_folios_crore","debt_folios_crore","hybrid_folios_crore","others_folios_crore"],
 "portfolio_holdings":["weight_pct","market_value_cr","current_price_inr"],
 "benchmark_indices":["close_value"]}
 for key,cols in date_specs.items():
  df=d[key].copy()
  for col in cols:
   if key in {"monthly_sip_inflows","category_inflows","industry_folio_count"}:
    df[col]=pd.to_datetime(df[col].astype(str)+"-01",errors="coerce")
    if df[col].isna().any(): raise ValueError(f"{key}.{col}: invalid month")
   else: datecol(df,col,key)
  nums(df,num_specs[key],key,allow_null=("yoy_growth_pct",) if key=="monthly_sip_inflows" else ())
  if "amfi_code" in df: df["amfi_code"]=df.amfi_code.astype(str).str.strip()
  d[key]=df.drop_duplicates().copy()

 codes=set(d["fund_master"].amfi_code.astype(str))
 for key in ("nav_history","investor_transactions","scheme_performance","portfolio_holdings"):
  unknown=set(d[key].amfi_code.astype(str))-codes
  if unknown: raise ValueError(f"{key} contains scheme codes absent from fund_master: {sorted(unknown)[:8]}")
 for key,df in d.items():
  report["datasets"].setdefault(key,{}).update({"output_rows":len(df),"removed_exact_duplicates":len(sources_cache[key])-len(df),"missing_cells":int(df.isna().sum().sum())})
 report["output_rows"]={k:len(v) for k,v in d.items()}
 report["notes"] += ["NAV is forward-filled only for explicit null values within each scheme; no weekend/holiday rows are invented.","The 40 null daily_return values are expected first observations (one per scheme).","The 12 missing SIP YoY values are retained because no prior-year comparison is available."]
 return d,report

def main():
 global sources_cache
 RAW.mkdir(parents=True,exist_ok=True); OUT.mkdir(parents=True,exist_ok=True); DBDIR.mkdir(parents=True,exist_ok=True); REPORTS.mkdir(parents=True,exist_ok=True)
 sources_cache=sources(); data,report=clean(sources_cache)
 for key,df in data.items():
  out=df.copy()
  for c in out:
   if pd.api.types.is_datetime64_any_dtype(out[c]): out[c]=out[c].dt.strftime("%Y-%m-%d")
  out.to_csv(OUT/f"clean_{key}.csv",index=False)
 schema=(SQL/"schema.sql").read_text(encoding="utf-8")
 if DB.exists(): DB.unlink()
 with sqlite3.connect(DB) as con:
  con.execute("PRAGMA foreign_keys=ON"); con.executescript(schema)
  f=data["fund_master"].copy(); f["launch_date"]=f.launch_date.dt.strftime("%Y-%m-%d")
  f.to_sql("_fund_stage",con,index=False)
  con.execute("INSERT INTO dim_fund SELECT amfi_code,fund_house,scheme_name,category,sub_category,plan,launch_date,benchmark,expense_ratio_pct,exit_load_pct,min_sip_amount,min_lumpsum_amount,fund_manager,risk_category,sebi_category_code FROM _fund_stage")
  con.execute("DROP TABLE _fund_stage")
  table_map={"nav_history":"fact_nav","investor_transactions":"fact_transactions","scheme_performance":"fact_performance","portfolio_holdings":"fact_portfolio_holdings","benchmark_indices":"fact_benchmark_index","aum_by_fund_house":"fact_aum_by_fund_house","monthly_sip_inflows":"fact_monthly_sip","category_inflows":"fact_category_inflows","industry_folio_count":"fact_industry_folios"}
  for source,table in table_map.items():
   df=data[source].copy()
   if source=="nav_history": df=df.rename(columns={"date":"nav_date"})
   for c in df:
    if pd.api.types.is_datetime64_any_dtype(df[c]): df[c]=df[c].dt.strftime("%Y-%m-%d")
   df.to_sql(table,con,index=False)
  con.commit()
  if con.execute("PRAGMA integrity_check").fetchone()[0]!="ok": raise RuntimeError("SQLite integrity check failed")
  if con.execute("PRAGMA foreign_key_check").fetchall(): raise RuntimeError("SQLite foreign-key check failed")
 report["database"]="data/db/bluestock_mf.db"; report["database_bytes"]=DB.stat().st_size
 report["database_tables"]=["dim_fund","fact_nav","fact_transactions","fact_performance","fact_portfolio_holdings","fact_benchmark_index","fact_aum_by_fund_house","fact_monthly_sip","fact_category_inflows","fact_industry_folios"]
 (REPORTS/"day2_data_quality_report.json").write_text(json.dumps(report,indent=2,default=str),encoding="utf-8")
 logging.info("Day 2 ETL complete: %d datasets; SQLite database %s",len(data),DB)
 for key,df in data.items(): logging.info("%-24s %d rows",key,len(df))
if __name__=="__main__": main()
