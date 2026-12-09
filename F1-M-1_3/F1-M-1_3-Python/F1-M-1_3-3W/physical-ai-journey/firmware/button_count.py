from machine import Pin
import time

DEBOUNCE_TIME_MS = 50
button_push_time = 0

button = Pin(4, Pin.IN, Pin.PULL_UP)

button_count = 0
previous_button = button.value()

while True:
    current_button = button.value()
    
    if previous_button == 1 and current_button == 0:
        new_time_ms = time.ticks_ms()
        elapsed_time = time.ticks_diff(new_time_ms, button_push_time)
        if elapsed_time > DEBOUNCE_TIME_MS:
            button_count = button_count + 1
            print(button_count)
            button_push_time = new_time_ms
    previous_button = current_button