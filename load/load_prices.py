import pandas as pd
import psycopg2
import glob
import os

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": 5432,
    "dbname": "finpulse_warehouse",
    "user": "finpulse",
    "password": "finpulse123",
}

def get_latest_csv():
    files = glob.glob("data/raw/prices_*.csv")
    if not files:
        raise FileNotFoundError("No raw price CSVs found. Run extract/fetch_prices.py first.")
    return max(files, key=os.path.getctime)

def load_prices():
    csv_path = get_latest_csv()
    print(f"Loading from {csv_path}...")
    df = pd.read_csv(csv_path)

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Build ticker -> company_id lookup from dim_company
    cur.execute("SELECT ticker, company_id FROM dim_company;")
    ticker_map = dict(cur.fetchall())

    inserted = 0
    for _, row in df.iterrows():
        company_id = ticker_map.get(row["ticker"])
        if company_id is None:
            print(f"Skipping unknown ticker: {row['ticker']}")
            continue

        cur.execute("""
            INSERT INTO fact_prices (company_id, trade_date, open_price, high_price, low_price, close_price, volume)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (company_id, trade_date)
            DO UPDATE SET
                open_price = EXCLUDED.open_price,
                high_price = EXCLUDED.high_price,
                low_price = EXCLUDED.low_price,
                close_price = EXCLUDED.close_price,
                volume = EXCLUDED.volume;
        """, (
            company_id, row["Date"], row["Open"], row["High"],
            row["Low"], row["Close"], row["Volume"]
        ))
        inserted += 1

    conn.commit()
    cur.close()
    conn.close()
    print(f"Loaded {inserted} rows into fact_prices.")

if __name__ == "__main__":
    load_prices()