from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "kashif",
    "retries": 1,
}

with DAG(
    dag_id="finpulse_pipeline",
    default_args=default_args,
    description="Daily stock price extract -> load pipeline",
    schedule_interval="@daily",
    start_date=datetime(2026, 7, 1),
    catchup=False,
    tags=["finpulse"],
) as dag:

    extract_task = BashOperator(
        task_id="extract_prices",
        bash_command="cd /opt/airflow && python extract/fetch_prices.py",
    )

    load_task = BashOperator(
        task_id="load_prices",
        bash_command="cd /opt/airflow && DB_HOST=postgres python load/load_prices.py",
    )

    extract_task >> load_task