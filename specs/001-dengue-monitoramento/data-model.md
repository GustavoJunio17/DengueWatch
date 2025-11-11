# Data Model — DengueWatch

## Key Entities

### Station
- id: uuid
- name: string
- location: geometry(Point) (lat/lon)
- install_date: date
- firmware_version: string
- battery_level: integer (0-100)
- last_seen: timestamp
- notes: text

### Reading
- id: uuid
- station_id: uuid (FK -> Station)
- timestamp: timestamptz (ISO8601)
- temperature_c: float
- humidity_pct: float
- rainfall_mm: float (or cumulative counts depending on sensor)
- water_level_cm: float (from ultrasonic) optional
- gps_accuracy_m: float
- firmware_version: string
- raw_payload: jsonb

### RiskIndex
- id: uuid
- period_start: timestamptz
- period_end: timestamptz
- geometry: geometry(Polygon or Point)
- score: float
- classification: enum (Baixo, Medio, Alto, Critico)
- computed_by: string (job name + version)

### Alert
- id: uuid
- risk_index_id: uuid (FK)
- level: enum
- created_at: timestamptz
- sent_to: jsonb (delivery channels)
- payload: jsonb

## Notes
- Use PostGIS geometry types for spatial queries and aggregation.
- Keep `raw_payload` for auditability; transformations should store normalized fields too.
- Schema changes must follow versioning policy in the Constitution; migrations must be provided.

