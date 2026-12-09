from machine import Pin, ADC, PWM
import time

DEBOUNCE_MS = 50
EMA_ALPHA = 0.2
PRINT_PERIOD_MS = 200
PWM_FREQUENCY_HZ = 1000
LOOP_DELAY_MS = 5

button = Pin(4, Pin.IN, Pin.PULL_UP)

adc = ADC(Pin(15))
adc.atten(ADC.ATTN_11DB)

pwm = PWM(Pin(18), freq=PWM_FREQUENCY_HZ)
pwm.duty_u16(0)

led_on = False
previous_button_value = button.value()
last_press_time_ms = 0
filtered_adc = adc.read_u16()
last_print_time_ms = 0
print("time_ms,raw_adc,filtered_adc,led_state,duty_cycle")

while True:
    new_time_ms = time.ticks_ms()
    
    current_button = button.value()
    
    raw_value = adc.read_u16()
    filtered_adc = EMA_ALPHA * raw_value + (1 - EMA_ALPHA) * filtered_adc
    
    if previous_button_value == 1 and current_button == 0:
        elapsed_press_time_ms = time.ticks_diff(new_time_ms, last_press_time_ms)
        if elapsed_press_time_ms > DEBOUNCE_MS:
            led_on = not led_on
            last_press_time_ms = new_time_ms
    
    if led_on:
        duty_cycle = round(filtered_adc)
    else:
        duty_cycle = 0
        
    pwm.duty_u16(duty_cycle)
    elapsed_print_time_ms = time.ticks_diff(new_time_ms, last_print_time_ms)
    if elapsed_print_time_ms >= PRINT_PERIOD_MS:
        print(f"{new_time_ms},{raw_value},{round(filtered_adc)},{int(led_on)},{duty_cycle}")
        last_print_time_ms = new_time_ms
    
    previous_button_value = current_button

    time.sleep_ms(LOOP_DELAY_MS)