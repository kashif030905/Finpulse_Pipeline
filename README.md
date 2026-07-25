# FinPulse — End-to-End Financial Data Pipeline

A daily data pipeline that extracts stock price data, loads it into a
PostgreSQL data warehouse modeled as a star schema, orchestrates the
whole flow with Apache Airflow, and serves the results through an
interactive Streamlit dashboard.

## Architecture

Data source (Yahoo Finance API)
   -> Extract (Python / yfinance)
   -> Raw landing zone (CSV)
   -> Load (Python / psycopg2, upsert logic)
   -> Warehouse (PostgreSQL, star schema)
   -> Dashboard (Streamlit / Plotly)

The extract and load steps are wrapped in a single Airflow DAG
(`finpulse_pipeline`) scheduled to run daily. Everything runs in
Docker so the environment is fully reproducible.

## Tech stack

- **Extraction:** Python, yfinance, pandas
- **Orchestration:** Apache Airflow 2.9 (Dockerized)
- **Warehouse:** PostgreSQL 16, star schema (`dim_company`, `fact_prices`)
- **Dashboard:** Streamlit, Plotly
- **Infra:** Docker Compose

## Data model

`dim_company` — one row per company (ticker, name, sector)
`fact_prices` — one row per company per trading day (OHLCV), foreign-keyed
to `dim_company`, with a unique constraint on (company_id, trade_date) so
re-running the pipeline never creates duplicates.

## Companies tracked

TCS, Infosys, HDFC Bank, Reliance, Wipro — a mix of IT services, banking,
and conglomerate/energy sectors.

## Running it locally

1. `docker compose up -d` — starts Postgres and Airflow
2. Open `localhost:8080`, unpause and trigger `finpulse_pipeline`
3. `streamlit run dashboard/app.py` — opens the dashboard at `localhost:8501`

## What this demonstrates

- Designing a warehouse schema instead of just querying flat files
- Idempotent loads (safe to re-run without duplicating data)
- Scheduling and dependency management with Airflow
- Full containerization for reproducible environments

## Possible extensions

- Add dbt for transformation and testing
- Add fundamentals data (P/E, market cap) as a second fact table
- Deploy the dashboard publicly (Streamlit Community Cloud)