#!/usr/bin/env python3
"""Simple station emulator that publishes a JSON reading to MQTT broker."""
import argparse
import json
import time
import random
from datetime import datetime, timezone

import paho.mqtt.publish as publish


def make_payload(station_id="station-001"):
    now = datetime.now(timezone.utc).isoformat()
    payload = {
        "station_id": station_id,
        "timestamp": now,
        "temperature_c": round(25 + random.uniform(-2, 3), 2),
        "humidity_pct": round(75 + random.uniform(-10, 10), 2),
        "rainfall_mm": round(max(0, random.gauss(1.0, 0.5)), 2),
        "water_level_cm": round(random.uniform(0, 50), 2),
        "gps": {"lat": -23.55052, "lon": -46.633308, "accuracy_m": 5.0},
        "firmware_version": "0.1.0"
    }
    return json.dumps(payload)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--broker", default="localhost")
    parser.add_argument("--port", type=int, default=1883)
    parser.add_argument("--topic", default="sensors/dengue")
    parser.add_argument("--station", default="station-001")
    parser.add_argument("--interval", type=float, default=5.0, help="seconds between messages")
    parser.add_argument("--count", type=int, default=0, help="number of messages to publish (0=forever)")
    args = parser.parse_args()

    print(f"Conectando a mqtt://{args.broker}:{args.port} topic {args.topic}")
    try:
        sent = 0
        while True:
            payload = make_payload(args.station)
            publish.single(args.topic, payload, hostname=args.broker, port=args.port)
            sent += 1
            print(f"Mensagem enviada ({sent}): {payload}")
            if args.count > 0 and sent >= args.count:
                break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("Stopped by user")


if __name__ == '__main__':
    main()
