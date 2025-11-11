# Implementation Plan: 001-dengue-monitoramento

**Branch**: `001-dengue-monitoramento` | **Date**: 2025-11-11 | **Spec**: spec.md
**Input**: Projeto de Monitoramento Ambiental para Controle de Dengue (user proposal)

## Summary

Desenvolver um sistema de monitoramento ambiental inteligente (DengueWatch) para identificar
áreas de risco para proliferação do Aedes aegypti e subsidiar ações preventivas de saúde pública.
O sistema integra estações de sensoriamento (ESP32 + sensores), comunicação leve (MQTT/LoRaWAN),
backend com banco geoespacial e dashboards web com mapas interativos.

## Technical Context

**Language/Version**: Python 3.11 (backend recomendada) ou Node.js 18+ (alternativa)
**Primary Dependencies**: FastAPI (Python) ou Express/Nest/Node (Node.js), psycopg2/sqlalchemy,
PostgreSQL + PostGIS, Mosquitto (MQTT broker), TimescaleDB (opcional)
**Storage**: PostgreSQL + PostGIS para dados geoespaciais; TimescaleDB opcional para séries temporais
**Testing**: pytest (Python) ou jest (Node) + integration tests for ingestion pipeline
**Target Platform**: Linux server (cloud/VPS) para backend; estações ESP32 em campo
**Performance Goals**: Escalar para centenas de estações por região; ingestão de leituras a cada 5-15 min
**Constraints**: Operação com conectividade intermitente; requisitos de baixo custo por estação
**Scale/Scope**: Piloto 5-10 estações, escalar para 100+ por cidade

## Constitution Check

This plan MUST demonstrate how it meets the `DengueWatch Constitution` gates:

- Vigilância Preventiva: o plano descreve como gerar alertas preditivos (índice de risco, limiares).
- Qualidade de Dados e Privacidade: validação na borda, metadados (ISO8601 timestamp, GPS accuracy),
  e políticas de anonimização/retention.
- Baixo Custo & Resiliência: BOM e estimativa de custo por estação; alimentação por bateria + solar e
  buffers locais para perda de conectividade.
- Observabilidade & Versionamento: telemetria (last_seen, battery_level, sensor_health) e política de
  versionamento semântico para mudanças de contrato e schema.

(Ver `.specify/memory/constitution.md` para a versão formal das regras)

## Project Structure

Recommended structure (single project blueprint):

```
specs/001-dengue-monitoramento/
├── plan.md
├── spec.md
├── tasks.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
```

## Sensor Hardware (MVP)

- Microcontrolador: ESP32 DevKit
- Temperatura / Umidade: DHT22 ou BME280
- Pluviômetro: reed switch para contagem de eventos de chuva
- Sensor ultrassônico: detecção de água parada em reservatórios
- GPS: módulo para geolocalização (ou lidar com ponto fixo durante instalação)
- Alimentação: Bateria (18650) + painel solar (5V/2W) para autonomia

## Communication

- Protocolo primário: MQTT (broker Mosquitto)
- Modos: Wi-Fi em áreas urbanas; LoRaWAN para áreas remotas (gateway opcional)
- Mensagens: JSON minimal com metadata (timestamp ISO8601, lat/lon, firmware_version)

## Backend & Processing

- Ingestão: Consumer MQTT → validation layer → write to Postgres/PostGIS (ingest pipeline)
- Processamento: Jobs periódicos (cron/worker) para cálculo de índices de risco por área
- ML: opcional; começar com regra heurística (fórmula de risco) e evoluir para modelos

## Frontend

- Dashboard: React + Leaflet/Mapbox com camada de mapa por polígonos e heatmap
- Alertas: integração com envio de e-mail/SMS/push com payloads acionáveis

## Methodology & Timeline (3 months example)

Phase 0 — Research & Plan (1 week)
- Refinar requisitos, definir locais piloto e BOM

Phase 1 — Prototipagem (2-4 semanas)
- Montar 1-2 estações com ESP32
- Firmware: coletar sensores e publicar via MQTT
- API: implementar endpoints de ingestão e persistência

Phase 2 — Implementação do Sistema (4-6 semanas)
- Instalar 5-10 estações
- Criar algoritmo de cálculo de risco (regra + thresholds)
- Dashboard minimal para visualização

Phase 3 — Validação (2-4 semanas)
- Comparar previsões com dados reais de vigilância
- Ajustar limiares e treinar equipes de saúde

## Budget (estimativa)

- 5 estações: R$ 1.500 (R$ 300/unidade estimado)
- Servidor cloud (1 ano): R$ 600
- Materiais diversos: R$ 400
- Total: ~R$ 2.500

## Acceptance Criteria (Plan-level)

- Plano documenta localizações piloto, BOM e cronograma
- Plano inclui estratégias de validação de campo e métricas de sucesso
- Plano demonstra conformidade com a Constituição (ver seção Constitution Check)

```