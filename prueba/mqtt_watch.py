import time
import json
import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "reloj/hora"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

while True:
    # obtener hora actual
    ahora = time.localtime()
    
    mensaje = {
        "hora": f"{ahora[3]:02}:{ahora[4]:02}:{ahora[5]:02}"
    }

    payload = json.dumps(mensaje)

    client.publish(TOPIC, payload)
    print(f"Publicado: {payload}")

    time.sleep(1)