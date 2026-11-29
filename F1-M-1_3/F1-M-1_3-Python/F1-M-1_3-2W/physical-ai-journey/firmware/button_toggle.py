from machine import Pin
import time

led = Pin(2, Pin.OUT)
button = Pin(4, Pin.IN, Pin.PULL_UP)

previous_button = button.value()
led_state = False

while True:
    current_button = button.value()

    if previous_button == 1 and current_button == 0:

        led_state = not led_state

        if led_state:
            led.on()
        else:
            led.off()

        time.sleep(0.05)

    previous_button = current_button

    time.sleep(0.01)
