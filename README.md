Set up Airflow on Ubuntu 24.04 in a VM using a virtual environment.
Installed Apache Airflow, started it with airflow standalone, and accessed the web UI at http://10.0.0.230:8080.
Added my DAG (my_dag.py) and supporting scripts under src/.
Had to update the code since the current Airflow version doesn’t support conf.set() anymore.
Verified the DAG ran successfully using both the UI and CLI (airflow dags list, list-runs, tasks list).
Zipped the Airflow folder and copied it from the VM to my local machine with scp.