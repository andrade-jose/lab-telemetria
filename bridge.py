import paho.mqtt.client as mqtt
from kafka import KafkaProducer
import json

MQTT_BROKER = "192.168.15.48"
KAFKA_BROKER = "localhost:9092"
TOPIC = "sensores"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    producer.send(TOPIC, payload)
    print(f"📨 MQTT → Redpanda: {payload['sensor_id']} | temp={payload['temperatura']}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(MQTT_BROKER, 1883)
client.subscribe("sensores/#")

print("🔁 Bridge MQTT → Redpanda iniciada...")
client.loop_forever()