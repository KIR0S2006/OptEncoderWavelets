from machine import ADC, Pin
from time import sleep

sensor = ADC(Pin(26))

while True:
    value = sensor.read_u16() >> 4

    print(value)

    sleep(0.01)