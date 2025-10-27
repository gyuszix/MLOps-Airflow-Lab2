from datetime import datetime
from airflow import DAG
from airflow.decorators import task
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="sample_dag",          # shows in UI as 'sample_dag'
    start_date=datetime(2025, 10, 1),
    schedule=None,                # manual runs only
    catchup=False,
    tags=["lab3"],
) as dag:

    start = EmptyOperator(task_id="start")

    @task()
    def model_development():
        # Do something trivial and JSON-serializable
        path = "/tmp/lab3_output.txt"
        with open(path, "w") as f:
            f.write("training_ok\n")
        return {"result": "ok", "path": path}

    @task()
    def success_email(payload: dict):
        # Simulate an email without SMTP; print to logs
        print(f"[LAB3] SUCCESS: result={payload.get('result')} file={payload.get('path')}")
        return "done"

    end = EmptyOperator(task_id="end")

    payload = model_development()
    success = success_email(payload)
    start >> payload >> success >> end
