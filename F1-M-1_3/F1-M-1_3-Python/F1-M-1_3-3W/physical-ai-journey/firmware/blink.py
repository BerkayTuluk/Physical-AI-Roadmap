from machine import Pin
import time

led = Pin(18, Pin.OUT)

while True:
    led.on()
    time.sleep(0.2)
    led.off()
    time.sleep(0.2)