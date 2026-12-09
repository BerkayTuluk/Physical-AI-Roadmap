from machine import ADC, Pin
import time

ALPHA_EMA = 0.2
SAMPLE_DELAY_MS = 100

adc = ADC(Pin(15))
adc.atten(ADC.ATTN_11DB)

filtered_value = adc.read_u16()

while True:
    raw_value = adc.read_u16()
    
    filtered_value = ALPHA_EMA * raw_value + (1 - ALPHA_EMA) * filtered_value
    print(raw_value, round(filtered_value))
    time.sleep_ms(SAMPLE_DELAY_MS)