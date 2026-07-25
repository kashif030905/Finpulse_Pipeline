import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "finpulse_warehouse",
    "user": "finpulse",
    "password": "finpulse123",
}

st.set_page_config(page_title="FinPulse Dashboard", layout="wide")
st.title("FinPulse — Stock Price Dashboard")

@st.cache_data(ttl=300)
def load_data():
    conn = psycopg2.connect(**DB_CONFIG)
    query = """
        SELECT c.company_name, c.sector, f.trade_date, f.open_price,
               f.high_price, f.low_price, f.close_price, f.volume
        FROM fact_prices f
        JOIN dim_company c ON f.company_id = c.company_id
        ORDER BY f.trade_date;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

df = load_data()

companies = df["company_name"].unique().tolist()
selected = st.multiselect("Select companies", companies, default=companies)

filtered = df[df["company_name"].isin(selected)]

col1, col2 = st.columns(2)

with col1:
    st.subheader("Closing price over time")
    fig = px.line(filtered, x="trade_date", y="close_price", color="company_name")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Trading volume over time")
    fig2 = px.line(filtered, x="trade_date", y="volume", color="company_name")
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Latest prices")
latest = filtered.sort_values("trade_date").groupby("company_name").tail(1)
st.dataframe(latest[["company_name", "sector", "trade_date", "close_price", "volume"]], use_container_width=True)