from datetime import datetime, timedelta
import os, subprocess
from airflow import DAG
from airflow.providers.ssh.sensors.sftp import SFTPSensor
from airflow.operators.python import PythonOperator
import boto3

MINIO_ENDPOINT = os.getenv("S3_ENDPOINT", "http://minio:9000")
MINIO_USER = os.getenv("MINIO_ROOT_USER", "minio")
MINIO_PASS = os.getenv("MINIO_ROOT_PASSWORD", "minio123")
BUCKET_RAW = os.getenv("S3_BUCKET_RAW", "raw")

def upload_sftp_to_minio(**context):
    local_file = "/tmp/vendor_drop.csv"
    remote_path = "/upload/vendor_drop.csv"
    subprocess.check_call(["sshpass","-p", os.getenv("SFTP_PASS","vendorpass"),"sftp","-o","StrictHostKeyChecking=no",f"{os.getenv('SFTP_USER','vendor')}@sftp:{os.getenv('SFTP_PORT','22')}:{remote_path}",local_file])
    s3 = boto3.resource('s3', endpoint_url=MINIO_ENDPOINT, aws_access_key_id=MINIO_USER, aws_secret_access_key=MINIO_PASS)
    s3.meta.client.upload_file(local_file, BUCKET_RAW, "vendor/vendor_drop.csv")

default_args = {"owner": "data-eng","depends_on_past": False,"retries": 1,"retry_delay": timedelta(minutes=2)}
with DAG(dag_id="sftp_to_iceberg",start_date=datetime(2025, 8, 1),schedule_interval="@hourly",catchup=False,default_args=default_args,doc_md="SFTP vendor CSV → MinIO raw → dbt model.") as dag:
    wait_for_file = SFTPSensor(task_id="wait_for_sftp_file",path="/upload/vendor_drop.csv",file_pattern="vendor_drop.csv",sftp_conn_id=None,poke_interval=60,timeout=60*30)
    dbt_build = PythonOperator(task_id="dbt_build_vendor",python_callable=lambda: subprocess.check_call(["dbt", "build", "--profiles-dir", "/opt/airflow/dbt", "--project-dir", "/opt/airflow/dbt", "--select", "tag:vendor"]))
    wait_for_file >> dbt_build
