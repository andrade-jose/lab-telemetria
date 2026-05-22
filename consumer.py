from kafka import KafkaConsumer
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import json

KAFKA_BROKER = "localhost:9092"
TOPIC = "sensores"

INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = "meu-token-secreto"
INFLUX_ORG = "lab"
INFLUX_BUCKET = "sensores"

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=KAFKA_BROKER,
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

influx = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = influx.write_api(write_options=SYNCHRONOUS)

print("💾 Consumer Redpanda → InfluxDB iniciado...")

for msg in consumer:
    data = msg.value
    point = (
        Point("leitura_sensor")
        .tag("sensor_id", data["sensor_id"])
        .field("temperatura", data["temperatura"])
        .field("vibracao", data["vibracao"])
    )
    write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
    print(f"💾 Salvo: {data['sensor_id']} | temp={data['temperatura']} | vib={data['vibracao']}")