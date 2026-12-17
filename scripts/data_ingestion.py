"""Bluestock Day 1: inspect 10 CSVs, audit scheme codes, fetch six MFAPI histories."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, json, logging, time
import pandas as pd
import requests

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"; OUT=ROOT/"data"/"processed"; REPORTS=ROOT/"reports"
SCHEMES={125497:"HDFC Top 100 Direct",119551:"SBI Bluechip",120503:"ICICI Bluechip",118632:"Nippon Large Cap",119092:"Axis Bluechip",120841:"Kotak Bluechip"}
logging.basicConfig(level=logging.INFO,format="%(levelname)s: %(message)s")

def fetch_all():
    RAW.mkdir(parents=True,exist_ok=True); OUT.mkdir(parents=True,exist_ok=True)
    metadata=[]; histories=[]
    for code,label in SCHEMES.items():
        try:
            r=requests.get(f"https://api.mfapi.in/mf/{code}",timeout=30)
            r.raise_for_status(); payload=r.json(); meta=payload.get("meta") or {}
            df=pd.DataFrame(payload.get("data") or [])
            if df.empty: raise ValueError("API returned no NAV rows")
            df["nav_date"]=pd.to_datetime(df["date"],format="%d-%m-%Y",errors="coerce")
            df["nav"]=pd.to_numeric(df["nav"],errors="coerce")
            df=df.dropna(subset=["nav_date","nav"]); df=df[df.nav>0].copy()
            df["amfi_code"]=code; df["requested_scheme"]=label
            df=df.drop_duplicates(["amfi_code","nav_date"]).sort_values("nav_date")
            df["nav_date"]=df.nav_date.dt.strftime("%Y-%m-%d")
            df=df[["amfi_code","requested_scheme","nav_date","nav"]]
            df.to_csv(RAW/f"live_nav_{code}.csv",index=False); histories.append(df)
            metadata.append({"amfi_code":code,"requested_scheme":label,"api_scheme_name":meta.get("scheme_name"),"fund_house":meta.get("fund_house"),"scheme_category":meta.get("scheme_category"),"nav_rows":len(df),"first_nav_date":df.nav_date.min(),"last_nav_date":df.nav_date.max(),"status":"success","fetched_at_utc":datetime.now(timezone.utc).isoformat()})
            logging.info("Fetched %s (%s): %s rows",label,code,len(df))
        except Exception as e:
            metadata.append({"amfi_code":code,"requested_scheme":label,"status":f"failed: {e}"})
            logging.exception("Fetch failed for %s",label)
        time.sleep(.5)
    pd.DataFrame(metadata).to_csv(OUT/"fetched_scheme_metadata.csv",index=False)
    if histories: pd.concat(histories,ignore_index=True).to_csv(OUT/"live_nav_history.csv",index=False)
    return metadata

def main():
    p=argparse.ArgumentParser(); p.add_argument("--skip-nav",action="store_true"); args=p.parse_args()
    OUT.mkdir(parents=True,exist_ok=True); REPORTS.mkdir(parents=True,exist_ok=True)
    paths=sorted(p for p in RAW.glob("*.csv") if not p.name.startswith("live_nav_"))
    if len(paths)!=10: raise RuntimeError(f"Expected 10 source CSVs in data/raw; found {len(paths)}")
    frames={}; audits=[]
    for path in paths:
        df=pd.read_csv(path,encoding="utf-8-sig",low_memory=False); frames[path.name]=df
        miss=df.isna().sum()
        anomalies={"duplicate_rows":int(df.duplicated().sum()),"missing_cells":int(miss.sum()),"columns_with_missing":{str(c):int(n) for c,n in miss.items() if n},"zero_rows":len(df)==0,"duplicate_column_names":bool(df.columns.duplicated().any())}
        print(f"\n=== {path.name} ===\nshape: {df.shape}\ndtypes:\n{df.dtypes}\nhead:\n{df.head().to_string(index=False)}\nanomalies: {json.dumps(anomalies)}")
        audits.append({"file":path.name,"rows":len(df),"columns":len(df.columns),"dtypes":{str(c):str(t) for c,t in df.dtypes.items()},"anomalies":anomalies})
    master=next(v for k,v in frames.items() if "01_fund_master" in k)
    nav=next(v for k,v in frames.items() if "02_nav_history" in k)
    exploration={}
    for key,col in [("fund_houses","fund_house"),("categories","category"),("sub_categories","sub_category"),("risk_grades","risk_category")]:
        exploration[key]=sorted(master[col].dropna().astype(str).unique().tolist())
    print("\nFUND MASTER:",json.dumps(exploration,indent=2))
    mc=set(master.amfi_code.astype(int)); nc=set(nav.amfi_code.astype(int)); missing=sorted(mc-nc)
    validation={"status":"completed","fund_master_codes":len(mc),"nav_history_codes":len(nc),"missing_master_codes":missing,"coverage_pct":round(100*(len(mc)-len(missing))/max(len(mc),1),2)}
    fetched=[] if args.skip_nav else fetch_all()
    result={"timestamp_utc":datetime.now(timezone.utc).isoformat(),"csv_files_inspected":len(audits),"expected_csv_files":10,"csv_inspection":audits,"fund_master_exploration":exploration,"master_to_nav_code_validation":validation,"live_scheme_fetches":fetched,"notes":["AMFI codes are identifiers; their digits do not encode AMC/category/risk.","Missing SIP YoY values are retained as null.","Do not fabricate weekend/holiday NAV observations."]}
    (OUT/"day1_data_quality_summary.json").write_text(json.dumps(result,indent=2,default=str),encoding="utf-8")
    print("\nVALIDATION:",json.dumps(validation,indent=2))
if __name__=="__main__": main()
