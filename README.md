# Genio OSS Starter (Oil & Gas Data Plane)

Open-source replacement starter for Informatica-style flows:
Debezium CDC → Kafka → Iceberg on MinIO → Trino → dbt → Great Expectations → Airflow → OpenLineage.

## Quick start
1) `cp .env.example .env`
2) `docker compose build && docker compose up -d`
3) Initialize Airflow user (see Makefile target `airflow-user`).
4) `bash scripts/init_connectors.sh` to register Debezium + Iceberg sink.
5) `pip install -r airflow/requirements.txt && python scripts/load_sample_data.py` to simulate CDC.
6) Trigger DAGs in Airflow UI (http://localhost:8082).
