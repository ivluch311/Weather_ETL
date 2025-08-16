import sys
from airflow import DAG
from datetime import timedelta, datetime
from airflow.operators.python import PythonOperator

sys.path.append('/opt/airflow/api-request')
from load_data import load_data


default_args = {
                'owner':'ivluch',
                'retries':5,
                'retry_delay': timedelta(minutes=1),
                'description':'A DAG to orchestrate data',
                'catchup':False
                }

dag = DAG(
    dag_id = 'weather-api-orchestrator',
    default_args = default_args,
    start_date= datetime(2025, 4, 30),
    schedule = timedelta(minutes=1)
    )

with dag:
    task1 = PythonOperator(
                            task_id = 'weather_task',
                            python_callable = main
                            )
                            

