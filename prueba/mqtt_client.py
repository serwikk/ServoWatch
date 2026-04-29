
import paho.mqtt.client as mqtt
from config import parameters as p

print(p.BROKER, p.PORT,  p.TOPIC)


def on_connect(client, userdata, flags, rc):
    print("Conectado al broker")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print("=== HORA RECIBIDA ===")
    print(msg.payload.decode())
    print("=====================")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(p.BROKER, p.PORT, 60)
client.loop_forever()