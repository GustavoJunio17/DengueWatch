# Research & Decisions — DengueWatch

## Purpose

Document technical decisions, trade-offs and references used to design the MVP for the DengueWatch project.

## Sensor Choices (MVP)

- DHT22: barato, fácil de usar, suficiente para MVP de temperatura/umidade.
- BME280: recomendado se precisão e pressão forem necessárias.
- Pluviômetro (reed switch): simples e resiliente para contagem de eventos de chuva.
- Ultrassônico: usado para detectar água parada em reservatórios com leitura de distância.

## Communication

- MQTT: leve, já amplamente adotado em IoT; padrão para envio de telemetria.
- LoRaWAN: usar quando Wi-Fi não estiver disponível e cobertura LoRa for viável; exige gateway.

## Backend

- PostGIS para consultas espaciais e agregações por área.
- TimescaleDB opcional para retenção e compressão de séries temporais se escala justificar.

## Risk Index (initial heuristic)

Risco = (Peso_Temp × Score_Temp) + (Peso_Umid × Score_Umid) + (Peso_Chuva × Score_Chuva)

Initial weights (suggested):
- Peso_Temp = 0.4 (score baseado em 25–30°C)
- Peso_Umid = 0.3 (score baseado em >70% sendo favorável)
- Peso_Chuva = 0.3 (score baseado em contagem recente e possibilidade de água parada)

Classification:
- Baixo: 0–3
- Médio: 4–6
- Alto: 7–8
- Crítico: 9–10

## Field Validation Strategy

- Pilot em 5–10 estações por 4 semanas
- Comparar mapas de risco diários com notificações da vigilância local
- Ajustar pesos e limiares com base nas correlações observadas

## References

- Documentos sobre ecologia do Aedes aegypti (temperatura, umidade, chuva)
- Boas práticas de LGPD para dados de saúde pública

