from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "data-eng","depends_on_past": False,"retries": 1,"retry_delay": timedelta(minutes=2)}
with DAG(dag_id="cdc_postgres_to_iceberg",start_date=datetime(2025, 8, 1),schedule_interval="@hourly",catchup=False,default_args=default_args,doc_md="Debezium CDC → Kafka → Iceberg. Validate with GE, then dbt models.") as dag:
    check_connect = BashOperator(task_id="check_connect",bash_command="curl -s http://connect:8083/connectors | jq . >/dev/null")
    ge_checkpoint = BashOperator(task_id="great_expectations_validate",bash_command="great_expectations checkpoint run well_tests_cdc",env={"GE_HOME": "/opt/airflow/ge"})
    dbt_build = BashOperator(task_id="dbt_build",bash_command="dbt build --profiles-dir /opt/airflow/dbt --project-dir /opt/airflow/dbt")
    check_connect >> ge_checkpoint >> dbt_build
