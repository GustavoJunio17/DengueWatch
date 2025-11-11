# Examples

This folder contains example scripts to help develop and test the DengueWatch system.

- `station_emulator.py`: a simple MQTT publisher to emulate ESP32 stations.

Dependencies:

- paho-mqtt (pip install paho-mqtt)

Usage:

python examples/station_emulator.py --broker localhost --port 1883 --topic sensors/dengue
