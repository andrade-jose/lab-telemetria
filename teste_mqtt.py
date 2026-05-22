import paho.mqtt.client as mqtt

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("192.168.15.48", 1883)
client.publish("sensores/teste", "hello from notebook")
client.disconnect()

print("✅ Mensagem enviada!")