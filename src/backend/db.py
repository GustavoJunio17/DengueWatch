import os
import psycopg2
from psycopg2.extras import Json

def get_conn():
    """Return a new psycopg2 connection using env vars (simple helper)."""
    return psycopg2.connect(
        dbname=os.environ.get("DB_NAME", "denguedb"),
        user=os.environ.get("DB_USER", "dengue"),
        password=os.environ.get("DB_PASS", "dengue"),
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", 5432)),
    )

def insert_reading(conn, reading):
    """Insert a normalized reading dict into the readings table.

    Expects keys: station_id, timestamp, temperature_c, humidity_pct,
    rainfall_mm, water_level_cm, gps (dict with lat/lon/accuracy), firmware_version, raw_payload
    """
    sql = """
    INSERT INTO readings(
      station_id, timestamp, temperature_c, humidity_pct, rainfall_mm,
      water_level_cm, gps_accuracy_m, firmware_version, raw_payload
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    gps_acc = None
    gps = reading.get("gps") or {}
    gps_acc = gps.get("accuracy_m") if isinstance(gps, dict) else None

    with conn.cursor() as cur:
        cur.execute(
            sql,
            (
                reading.get("station_id"),
                reading.get("timestamp"),
                reading.get("temperature_c"),
                reading.get("humidity_pct"),
                reading.get("rainfall_mm"),
                reading.get("water_level_cm"),
                gps_acc,
                reading.get("firmware_version"),
                Json(reading.get("raw_payload", reading)),
            ),
        )
    conn.commit()
