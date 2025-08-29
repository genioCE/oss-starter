#!/usr/bin/env bash
set -euo pipefail
CONNECT_URL="http://localhost:8083"
echo "Registering Debezium Postgres source..."
curl -s -X PUT -H "Content-Type: application/json" \
  --data @connect/connectors/debezium-postgres-source.json \
  ${CONNECT_URL}/connectors/debezium-postgres-source/config | jq .
echo "Registering Iceberg sink..."
curl -s -X PUT -H "Content-Type: application/json" \
  --data @connect/connectors/iceberg-sink.json \
  ${CONNECT_URL}/connectors/iceberg-sink/config | jq .
echo "Done."
