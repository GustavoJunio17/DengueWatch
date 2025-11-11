# DengueWatch

DengueWatch is a project to build an environmental monitoring system for dengue vector
(Aedes aegypti) surveillance. It integrates low-cost IoT stations, a backend with
a geospatial database, and a dashboard to visualize risk maps and generate alerts.

See `specs/001-dengue-monitoramento/plan.md` and `specs/001-dengue-monitoramento/quickstart.md`
for the implementation plan and quickstart instructions.

Constitution: `.specify/memory/constitution.md` (project principles and governance).

Getting started (developer):

1. Start local services (Postgres + PostGIS, Mosquitto) with Docker Compose:

   docker-compose -f docker-compose.dev.yml up

2. Run the station emulator to publish sample messages:

   python examples/station_emulator.py --broker localhost --port 1883 --topic sensors/dengue

3. Follow `specs/001-dengue-monitoramento/quickstart.md` for more details.

