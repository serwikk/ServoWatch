from machine import Pin, PWM
import time

servo = PWM(Pin(18), freq=50)
led = Pin(5, Pin.OUT)

def set_angle(angle):
    # rango típico servo SG90
    min_us = 500
    max_us = 2400

    us = min_us + (max_us - min_us) * angle / 180

    # ESP32: duty 0–1023, periodo 20ms (50Hz)
    duty = int(us / 20000 * 1023)

    servo.duty(duty)

while True:
    # set_angle(0)
    # led.value(1)
    # time.sleep(1)
    # set_angle(90)
    # led.value(0)
    # time.sleep(1)
    # set_angle(180)
    # time.sleep(1)

    pass