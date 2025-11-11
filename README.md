a geospatial database, and a dashboard to visualize risk maps and generate alerts.
# DengueWatch

Projeto de monitoramento ambiental para apoiar a vigilância do Aedes aegypti.
O objetivo é oferecer um sistema barato e replicável para gerar mapas de risco e
alertas que ajudem equipes de saúde pública a priorizar ações.

Principais recursos neste repositório:
- Documentação do plano e especificação: `specs/001-dengue-monitoramento/`
- Exemplos de firmware/emulador: `examples/`
- Esqueleto do backend e scripts de integração (Phase 1)

Constituição do projeto (princípios e governança): `.specify/memory/constitution.md`.

Como começar (desenvolvedor):

1. Subir serviços locais (Postgres+PostGIS e Mosquitto) com Docker Compose:

   docker compose -f docker-compose.dev.yml up -d

2. Rodar o emulador de estação para enviar leituras de exemplo:

   python examples/station_emulator.py --broker localhost --port 1883 --topic sensors/dengue --count 10

3. Ver `specs/001-dengue-monitoramento/quickstart.md` para instruções detalhadas.

Contato / autores

Se este repositório for usado por sua equipe, adicione aqui os nomes/chats de contato
e mantenha um registro das alterações importantes no `CHANGELOG.md` (ainda a criar).

