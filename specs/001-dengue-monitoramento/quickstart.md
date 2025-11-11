# Quickstart — DengueWatch (developer)

This quickstart shows how to run a local development environment for the DengueWatch MVP.

## Prerequisites

- Python 3.11 or Node.js 18
- Docker (optional) to run Postgres + Mosquitto

## Run local stack (docker-compose)

1. Start Postgres + PostGIS and Mosquitto (example docker-compose provided in docs/)
2. Run backend in dev mode (FastAPI Uvicorn)
3. Use `examples/station_emulator.py` to publish sample MQTT messages to the broker

## Minimal test

- Verify ingestion: emulator -> MQTT -> ingestion service -> DB inserts
- Verify risk job: run the risk job script and GET /map-risk to see geojson

## Notes

- See `specs/001-dengue-monitoramento/plan.md` for architecture and BOM
- See firmware examples in `examples/` for ESP32 publishing format

