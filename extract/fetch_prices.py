import yfinance as yf
import pandas as pd
from datetime import date
import os

# NSE ticker symbols (Yahoo Finance uses .NS suffix for Indian stocks)
COMPANIES = {
    "TCS.NS": "TCS",
    "INFY.NS": "Infosys",
    "HDFCBANK.NS": "HDFC Bank",
    "RELIANCE.NS": "Reliance",
    "WIPRO.NS": "Wipro",
}

OUTPUT_DIR = "data/raw"

def fetch_prices():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    all_rows = []

    for ticker, name in COMPANIES.items():
        print(f"Fetching {name} ({ticker})...")
        df = yf.download(ticker, period="1y", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.reset_index()
        df["ticker"] = ticker
        df["company_name"] = name
        all_rows.append(df)

    combined = pd.concat(all_rows, ignore_index=True)
    today = date.today().isoformat()
    out_path = f"{OUTPUT_DIR}/prices_{today}.csv"
    combined.to_csv(out_path, index=False)
    print(f"Saved {len(combined)} rows to {out_path}")

if __name__ == "__main__":
    fetch_prices()