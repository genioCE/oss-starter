FROM apache/airflow:2.9.2-python3.11
USER root
RUN apt-get update && apt-get install -y --no-install-recommends sshpass vim curl jq && rm -rf /var/lib/apt/lists/*
USER airflow
COPY ./airflow/requirements.txt /requirements.txt
RUN pip install --no-cache-dir -r /requirements.txt
ENV AIRFLOW_HOME=/opt/airflow
WORKDIR /opt/airflow
