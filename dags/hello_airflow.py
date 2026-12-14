from datetime import datetime
from airflow.sdk import dag, task

@dag(
    dag_id="hello_airflow",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=["demo"],
)
def hello_airflow():

    @task
    def say_hello():
        print("Hello from my first Airflow DAG!")

    say_hello()

hello_airflow()
