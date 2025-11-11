---

description: "Task list for 001-dengue-monitoramento"
---

# Tasks: 001-dengue-monitoramento

**Input**: plan.md, spec.md
**Prerequisites**: plan.md (required), spec.md (required), research.md (recommended)

## Constitution-driven tasks (required)

- [ ] T000 [P] [CON] Implement data validation pipeline for ingestion (schema checks, range checks, metadata capture)
- [ ] T001 [P] [CON] Implement observability for ingestion (metrics: ingest_count, error_count; endpoint: /health)
- [ ] T002 [P] [CON] Implement privacy/compliance tasks (anonymization policy, retention config)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T010 Initialize repository layout and add README, LICENSE
- [ ] T011 Create database schema initial migrations (stations, readings, risk_index, alerts)
- [ ] T012 Configure CI: linting, tests, and a "Constitution Check" step that verifies presence of required
      metadata and tasks in PRs
- [ ] T013 Setup MQTT broker (dev instance) and local test harness to emulated stations

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [ ] T020 Implement ingestion service (MQTT consumer → validation → write to DB)
- [ ] T021 [P] Implement authentication/authorization for admin dashboard
- [ ] T022 [P] Setup API routing and middleware structure
- [ ] T023 Create base models/entities (Station, Reading, RiskIndex, Alert)
- [ ] T024 Configure error handling and structured logging
- [ ] T025 Setup environment configuration management (.env handling) and secrets guidance

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Coleta de Dados (Priority: P1) 🎯 MVP

**Goal**: Ingest sensor data and persist in DB

- [ ] T030 [P] Implement firmware example for ESP32 to publish readings
- [ ] T031 Create ingestion contract tests (tests/contract/test_ingest.py)
- [ ] T032 Add unit tests for validation logic
- [ ] T033 Add integration test that simulates MQTT message → DB insert

---

## Phase 4: User Story 2 - Mapa de Risco (Priority: P1)

**Goal**: Compute and serve risk indices

- [ ] T040 Implement risk calculation job (cron/worker)
- [ ] T041 Create endpoint /map-risk returning geojson polygons with score and classification
- [ ] T042 Implement tests for risk calculation (edge cases and thresholds)

---

## Phase 5: User Story 3 - Alertas Operacionais (Priority: P2)

- [ ] T050 Implement alerting pipeline (policy evaluation → notification sender)
- [ ] T051 Add notification integrations (email/SMS/push) in sandbox mode

---

## Phase N: Polish & Cross-Cutting Concerns

- [ ] T900 Documentation: BOM, assembly guides, firmware flashing instructions
- [ ] T901 Security hardening and LGPD checklist
- [ ] T902 Field validation: collect pilot data and compare predictions


## Notes

- Mark tasks complete with [X] when done.
- Tasks marked [P] can be parallelized if team capacity allows.
- Tasks with [CON] are directly required by the project constitution and must be present in the final tasks.md

