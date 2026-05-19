import sys

sys.path.append("/drivers")
from machine import Pin, I2C
from pca9685 import PCA9685
from servo import Servos

from time import sleep


print("Inicializando I2C...")

# D21 = SCL
# D22 = SDA
i2c = I2C(
    0,
    scl=Pin(21),
    sda=Pin(22)
)

print("Escaneo I2C:")
print(i2c.scan())

# Crear PCA
pca = PCA9685(i2c)

# Crear controlador servos
servos = Servos(pca)

print("Moviendo a posición inicial")

servos.position(0, degrees=90)
servos.position(1, degrees=90)

sleep(2)

while True:

    print("0 grados")

    servos.position(0, degrees=0)
    servos.position(1, degrees=0)

    sleep(2)

    print("90 grados")

    servos.position(0, degrees=90)
    servos.position(1, degrees=90)

    sleep(2)

    print("180 grados")

    servos.position(0, degrees=180)
    servos.position(1, degrees=180)

    sleep(2)

    print("90 grados")

    servos.position(0, degrees=90)
    servos.position(1, degrees=90)

    sleep(2)