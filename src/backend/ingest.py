"""Minimal MQTT ingestion service for DengueWatch.

This service subscribes to an MQTT topic, validates incoming JSON payloads and
inserts normalized readings into Postgres (readings table).

Note: This is a small skeleton intended for the Phase 1 MVP. Run with proper
environment variables set for DB connection and MQTT broker.
"""
import os
import json
import logging
from datetime import datetime

import paho.mqtt.client as mqtt

from db import get_conn, insert_reading

LOG = logging.getLogger("dengue.ingest")
logging.basicConfig(level=logging.INFO)


def validate_payload(raw_payload):
    """Validate and normalize the incoming JSON payload.

    Returns a dict with normalized fields or raises ValueError on invalid data.
    """
    if isinstance(raw_payload, str):
        try:
            payload = json.loads(raw_payload)
        except Exception as e:
            raise ValueError(f"invalid json: {e}")
    elif isinstance(raw_payload, dict):
        payload = raw_payload
    else:
        raise ValueError("payload must be JSON object or string")

    # Required fields
    station_id = payload.get("station_id")
    timestamp = payload.get("timestamp")
    if not station_id or not timestamp:
        raise ValueError("missing station_id or timestamp")

    # Parse timestamp
    try:
        # Accept ISO8601
        ts = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except Exception:
        raise ValueError("invalid timestamp format; use ISO8601")

    # Numeric ranges
    temp = payload.get("temperature_c")
    hum = payload.get("humidity_pct")
    if temp is not None:
        if not (-40.0 <= float(temp) <= 60.0):
            raise ValueError("temperature out of plausible range")
    if hum is not None:
        if not (0.0 <= float(hum) <= 100.0):
            raise ValueError("humidity out of range")

    # Compose normalized reading
    reading = {
        "station_id": station_id,
        "timestamp": ts,
        "temperature_c": float(temp) if temp is not None else None,
        "humidity_pct": float(hum) if hum is not None else None,
        "rainfall_mm": float(payload.get("rainfall_mm")) if payload.get("rainfall_mm") is not None else None,
        "water_level_cm": float(payload.get("water_level_cm")) if payload.get("water_level_cm") is not None else None,
        "gps": payload.get("gps"),
        "firmware_version": payload.get("firmware_version"),
        "raw_payload": payload,
    }
    return reading


def on_connect(client, userdata, flags, rc):
    LOG.info("Connected to MQTT broker with result code %s", rc)
    topic = os.environ.get("MQTT_TOPIC", "sensors/dengue")
    client.subscribe(topic)
    LOG.info("Subscribed to %s", topic)


def on_message(client, userdata, msg):
    payload = msg.payload.decode("utf-8")
    LOG.info("Message on %s: %s", msg.topic, payload)
    try:
        reading = validate_payload(payload)
    except ValueError as e:
        LOG.warning("Invalid payload: %s", e)
        return

    # Insert into DB
    try:
        conn = get_conn()
        insert_reading(conn, reading)
        conn.close()
        LOG.info("Inserted reading for station %s", reading.get("station_id"))
    except Exception as e:
        LOG.exception("DB insert failed: %s", e)


def main():
    broker = os.environ.get("MQTT_BROKER", "localhost")
    port = int(os.environ.get("MQTT_PORT", 1883))
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    LOG.info("Connecting to MQTT broker %s:%s", broker, port)
    client.connect(broker, port, 60)
    client.loop_forever()


if __name__ == "__main__":
    main()
