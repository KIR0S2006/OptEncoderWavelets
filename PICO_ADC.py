from machine import ADC, Pin
from time import sleep, ticks_us, ticks_diff

sensor = ADC(Pin(26))

while True:
    command = input()

    if command == "START":
        start_time = ticks_us()

        for i in range(1024):
            value = sensor.read_u16() >> 4
            value_time = ticks_diff(ticks_us(), start_time)

            print(value, value_time, sep=";")
            sleep(0.01)