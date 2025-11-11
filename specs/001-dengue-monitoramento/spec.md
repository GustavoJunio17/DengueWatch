# Feature Specification: DengueWatch - Monitoramento Ambiental

**Feature Branch**: `001-dengue-monitoramento`
**Created**: 2025-11-11
**Status**: Draft
**Input**: Projeto de Monitoramento Ambiental para Controle de Dengue

## Constitution Compliance (mandatory)

See `.specify/memory/constitution.md` for full rules. Summary of compliance for this spec:

- Data quality & privacy: readings MUST include ISO8601 timestamp, GPS precision and firmware_version;
  data ingestion pipeline MUST validate ranges and drop/flag implausible values; any linkable personal
  data MUST be anonymized or excluded.
- Observability: ingestion service MUST expose metrics (ingest_count, error_count), and stations MUST
  report last_seen and battery_level.
- Versioning/migration: any schema change MUST follow semantic versioning and include a migration plan.

## User Scenarios & Testing (mandatory)

### User Story 1 - Coleta de Dados (Priority: P1)

Como operador do sistema, eu quero que estações em campo enviem leituras ambientais periódicas para
que o backend armazene séries temporais e permita visualização e análise.

Independent Test:
- Emular uma estação que publica JSON via MQTT e verificar que uma linha é inserida em `readings`.

Acceptance Scenarios:
1. Given station configured, When it publishes a valid message, Then API persists a Reading with
   metadata (timestamp, lat/lon, firmware).
2. Given malformed reading, When ingestion receives it, Then it is rejected with logged reason.

---

### User Story 2 - Mapa de Risco (Priority: P1)

Como gestor de vigilância, eu quero visualizar um mapa com o índice de risco por região para priorizar
inspeções.

Independent Test:
- Gerar leituras sintéticas e executar job de risco; verificar endpoints /map-risk retornam polígonos
  com score e classification.

Acceptance Scenarios:
1. Given aggregated readings, When the risk job runs, Then risk index is calculated e armazenado.
2. Given a high-risk polygon, When an alert policy is configured, Then an alert notification is enviada.

---

### User Story 3 - Alertas Operacionais (Priority: P2)

Como equipe de campo, eu quero receber alertas acionáveis com localização e recomendação para atuar
antes do surgimento de casos.

Independent Test:
- Configurar uma política de alerta e simular limiares; validar que a mensagem de notificação contém
  lat/lon, nível e recomendação.

Acceptance Scenarios:
1. Given risk index >= critical threshold, When job runs, Then alert is generated and sent.

## Edge Cases

- Estações com GPS ruim: aceitar leituras com largura de precisão mínima e marcar como "low_gps_confidence".
- Perda de conectividade: estação deve bufferizar leituras localmente e retransmitir quando online.

## Requirements (mandatory)

### Functional Requirements

- **FR-001**: O sistema MUST persist leituras ambientais com metadados (timestamp ISO8601, lat/lon,
  firmware_version, battery_level).
- **FR-002**: O sistema MUST validar leituras e rejeitar/flagar valores fora de range plausível.
- **FR-003**: O sistema MUST calcular índice de risco e classificar em: Baixo, Médio, Alto, Crítico.
- **FR-004**: O sistema MUST gerar alertas acionáveis quando thresholds forem excedidos.
- **FR-005**: O sistema MUST manter logs e métricas para observabilidade do pipeline de ingestão.

## Success Criteria (mandatory)

- **SC-001**: Leituras válidas são persistidas com metadados em >99% dos eventos no piloto.
- **SC-002**: O dashboard exibe mapas de risco diários e permite filtragem por área.
- **SC-003**: Equipe de saúde recebe alertas com conteúdo acionável e tempo de entrega aceitável (<5 min no
  canal configurado durante testes).

