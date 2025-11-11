<!--
Sync Impact Report

- Version change: UNSET -> 0.1.0
- Modified principles: (template populated) None renamed (first population)
- Added sections: Technical Constraints & Stack; Development Workflow & Quality Gates
- Removed sections: None
- Templates requiring updates: 
	- .specify/templates/plan-template.md ✅ updated
	- .specify/templates/spec-template.md ✅ updated
	- .specify/templates/tasks-template.md ✅ updated
- Follow-up TODOs: None
-->

# DengueWatch Constitution

## Core Principles

### I. Vigilância Preventiva (MUST)
O sistema é projetado para detecção e alerta PREVENTIVO de risco de proliferação do Aedes aegypti.
Regras não negociáveis:
- O produto deve priorizar indicadores ambientais em tempo real (temperatura, umidade, precipitação,
	presença de água parada) para gerar alertas automatizados.
- Alerts devem ser acionáveis (contendo localização, nível de risco, recomendação) e acionadas antes
	da confirmação clínica sempre que o modelo exceder limiares validados.
Racional: A vigilância reativa falha em reduzir surtos; priorizar intervenção preventiva salva recursos e vidas.

### II. Qualidade de Dados, Integridade e Privacidade (MUST)
O projeto exige validação, normalização e proteção de dados desde a borda até o armazenamento.
Regras não negociáveis:
- Cada estação deve validar leituras de sensores (ranges plausíveis, debounce para ruído) antes do envio.
- Todos os dados sensíveis (identificadores pessoais, registros clínicos) devem ser anonimizados ou
	armazenados conforme legislação aplicável (LGPD) e políticas do projeto.
- As fontes de dados devem incluir metadados: timestamp ISO8601, precisão do GPS, versão de firmware.
Racional: Decisões de saúde pública dependem de dados confiáveis e compliance legal.

### III. Projeto de Baixo Custo, Escalável e Resiliente (MUST)
Arquitetura e escolhas técnicas devem minimizar custo por estação e permitir aumento de cobertura.
Regras não negociáveis:
- Preferir hardware acessível e disponível localmente (e.g., ESP32, DHT22/BME280) e estratégias de
	alimentação autônoma (bateria + painel solar) para reduzir custo de operação.
- Comunicação deve suportar modos urbanos (Wi‑Fi/MQTT) e remotos (LoRaWAN) com tolerância a perda de
	conectividade (buffer local, retransmissão).
- Projeto deve documentar custos unitários estimados e estratégias de manutenção/recall para peças.
Racional: Custos baixos e tolerância a falhas são essenciais para escalabilidade municipal/regional.

### IV. Código Aberto, Reprodutibilidade e Documentação (SHOULD)
O projeto deve ser open-source e reprodutível para permitir adoção por municípios e pesquisadores.
Regras principais:
- Código, esquemas de dados e instruções de montagem devem estar versionados no repositório público.
- Incluir guias de replicação: BOM de hardware, instruções de firmware, e scripts de deploy para backend.
- Licença permissiva (e.g., MIT/Apache‑2.0) é recomendada salvo exigência contrária de parceiros.
Racional: Transparência facilita adoção, auditoria e colaboração científica.

### V. Observabilidade, Versionamento e Validação (MUST)
O sistema deve ser observável em todos os níveis e usar versionamento semântico para mudanças governadas.
Regras não negociáveis:
- Telemetria (logs estruturados, métricas, health checks) e monitoramento das estações e servers são
	obrigatórios; exposições mínimas: last_seen, battery_level, sensor_health.
- Regras de versionamento:
	- MAJOR: remoção ou reespecificação incompatível de princípios/contratos e mudanças de schema que
		quebram compatibilidade com dados históricos.
	- MINOR: adição de princípios, novas integrações ou expansão de orientação.
	- PATCH: correções de redação, clarificações ou ajustes não-semânticos.
- Todo modelo preditivo ou limiar de alerta deve passar por validação de campo (Fase de Validação)
	antes de uso operacional.
Racional: Observabilidade e versionamento asseguram confiança operacional e possibilidade de auditoria.

## Technical Constraints & Stack

O projeto adota tecnologias que equilibram custo, maturidade e suporte geoespacial:
- Hardware: ESP32, sensores DHT22/BME280, pluviômetros com reed switch, GPS, opcional ESP32‑CAM.
- Comunicação: MQTT (Mosquitto), suporte a LoRaWAN para áreas remotas; brokers devem operar com TLS
	sempre que possível.
- Backend: PostgreSQL + PostGIS (TimescaleDB opcional para séries temporais). Servidor em Node.js ou
	Python (FastAPI) conforme equipe.
- Frontend: React + Leaflet/Mapbox para mapas interativos; notificações via e-mail/SMS/push integráveis.

## Development Workflow & Quality Gates

Processo de desenvolvimento mínimo obrigatório:
- Testes: Unitários para lógica, integração para API e contratos, e testes de aceitação para pipelines de
	ingestão e cálculo de risco.
- CI: Validar lint, testes, checagem de conformidade com Constituição ("Constitution Check"), e
	execução de migrações em ambiente de staging.
- Revisão: PRs que alterem contratos de dados ou limites de alerta exigem pelo menos 2 revisores
	e descrição de impacto operacional.
- Validação de Campo: Mudanças em modelos de risco só entram em produção após validação comparativa
	com vigilância real (Fase 3 do plano).

## Governance

Amendamentos e manutenção da Constituição:
- Proposta: Qualquer alteração inicia como uma Issue e um Pull Request que modifica este arquivo.
- Aprovação: Pelo menos um mantenedor do projeto e um especialista técnico (ou equipe responsável
	de saúde pública, quando aplicável) devem aprovar a mudança.
- Migração: Alterações que afetem dados históricos ou contratos exigem um plano de migração claro e testes
	de compatibilidade.
- Revisões periódicas: Revisão de conformidade a cada 12 meses ou após mudanças significativas na lei.

**Version**: 0.1.0 | **Ratified**: 2025-11-11 | **Last Amended**: 2025-11-11

