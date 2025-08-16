import sys
from airflow import DAG
from datetime import timedelta, datetime
from airflow.operators.python import PythonOperator

sys.path.append('/opt/airflow/ETL')
from extract_data import fetch_data
from load_data import load_data
from transform_data import transform_and_validate

default_args = {
                'owner':'ivluch',
                'retries':5,
                'retry_delay': timedelta(minutes=5),
                'description':'A DAG to orchestrate data'
                }

dag = DAG( 
    dag_id = 'weather_data_orchestrator',
    default_args = default_args,
    start_date= datetime(2025, 8, 14),
    schedule = timedelta(minutes=1),
    catchup  = False
    )

with dag:
    task1 = PythonOperator(
                            task_id = 'extract_weather_data',
                            python_callable = fetch_data
                            )
    task2 = PythonOperator(
                            task_id = 'transform_weather_data',
                            python_callable = transform_and_validate
                            )
    task3 = PythonOperator(
                            task_id = 'load_weather_data',
                            python_callable = load_data
                            )
    task1 >> task2 >> task3