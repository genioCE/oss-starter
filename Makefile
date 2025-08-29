.PHONY: up down logs airflow-user connectors seed
up:
	docker compose up -d
down:
	docker compose down -v
logs:
	docker compose logs -f --tail=200
airflow-user:
	docker compose exec airflow bash -lc "airflow db upgrade && airflow users create --username $$AIRFLOW_ADMIN_USER --password $$AIRFLOW_ADMIN_PASSWORD --firstname Admin --lastname User --role Admin --email $$AIRFLOW_ADMIN_EMAIL && airflow webserver -p 8080 & airflow scheduler & sleep 5"
connectors:
	bash scripts/init_connectors.sh
seed:
	python scripts/load_sample_data.py
