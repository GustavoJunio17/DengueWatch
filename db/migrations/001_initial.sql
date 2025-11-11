-- Initial schema for DengueWatch

CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS stations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT,
  location geometry(Point, 4326),
  install_date DATE,
  firmware_version TEXT,
  battery_level INTEGER,
  last_seen TIMESTAMP WITH TIME ZONE,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS readings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  station_id UUID REFERENCES stations(id),
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
  temperature_c DOUBLE PRECISION,
  humidity_pct DOUBLE PRECISION,
  rainfall_mm DOUBLE PRECISION,
  water_level_cm DOUBLE PRECISION,
  gps_accuracy_m DOUBLE PRECISION,
  firmware_version TEXT,
  raw_payload JSONB
);

CREATE INDEX IF NOT EXISTS idx_readings_timestamp ON readings(timestamp);
CREATE INDEX IF NOT EXISTS idx_readings_station ON readings(station_id);

CREATE TABLE IF NOT EXISTS risk_index (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  period_start TIMESTAMP WITH TIME ZONE,
  period_end TIMESTAMP WITH TIME ZONE,
  geometry geometry(Polygon, 4326),
  score DOUBLE PRECISION,
  classification TEXT,
  computed_by TEXT
);

CREATE TABLE IF NOT EXISTS alerts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  risk_index_id UUID REFERENCES risk_index(id),
  level TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now(),
  sent_to JSONB,
  payload JSONB
);
