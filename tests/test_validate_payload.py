import pytest
from src.backend.ingest import validate_payload
from datetime import datetime


def test_validate_valid_payload():
    payload = {
        "station_id": "s1",
        "timestamp": datetime.utcnow().isoformat(),
        "temperature_c": 26.5,
        "humidity_pct": 78.2,
        "rainfall_mm": 1.2,
        "water_level_cm": 10.0,
        "gps": {"lat": -23.5, "lon": -46.6, "accuracy_m": 5},
        "firmware_version": "0.1.0",
    }
    reading = validate_payload(payload)
    assert reading["station_id"] == "s1"
    assert reading["temperature_c"] == 26.5


def test_validate_missing_fields():
    payload = {"temperature_c": 25}
    with pytest.raises(ValueError):
        validate_payload(payload)


def test_invalid_temperature_range():
    payload = {
        "station_id": "s1",
        "timestamp": datetime.utcnow().isoformat(),
        "temperature_c": -100.0,
    }
    with pytest.raises(ValueError):
        validate_payload(payload)
