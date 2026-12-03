class Sensor:
    def __init__(self, name, pin, unit="°C"):
        self.name = name
        self.pin = pin
        self.unit = unit
        self.last_value = None


#temp = Sensor("temp1", 34)              # unit = "°C"
#light = Sensor("light1", 35, "lux")     # unit = "lux"


a = Sensor("a", 1)
b = Sensor("b", 2)
a.last_value = 10
b.last_value = a.last_value + 5
a.last_value = 0
print(a.last_value, b.last_value)

class Motor:
    def __init__(self, name, pin, max_rpm):
        self.name = name
        self.pin = pin
        self.max_rpm = max_rpm
        self.current_rpm = 0


left = Motor("left", 25, 3000)
right = Motor("right", 26, 3000)

left.current_rpm = 1500
print(left.current_rpm, right.current_rpm)


import random


class Sensor:
    def __init__(self, name, pin, unit="°C"):
        self.name = name
        self.pin = pin
        self.unit = unit
        self.last_value = None
        self.offset = 0.0

    def read(self):
        raw = random.uniform(20, 25)      # şimdilik simülasyon
        self.last_value = round(raw + self.offset, 2)
        return self.last_value

    def calibrate(self, offset):
        self.offset = offset


temp = Sensor("temp1", 34)
temp.calibrate(-0.5)
print(temp.read())
print(temp.last_value)


class Counter:
    total = 0
    def __init__(self):
        self.total += 1

a = Counter()
b = Counter()
print(Counter.total, a.total, b.total)


class Motor2:
    def __init__(self, name, pin, max_rpm):
        self.name = name
        self.pin = pin
        self.max_rpm = max_rpm
        self.current_rpm = 0

    def set_speed(self, rpm):
        self.current_rpm = min(rpm, self.max_rpm)

    def stop(self):
        self.current_rpm = 0

    def __repr__(self):
        return f"Motor(name={self.name!r}, pin={self.pin}, max_rpm={self.max_rpm})"


left = Motor2("left", 25, 3000)
print(left)                  # Motor(name='left', pin=25, max_rpm=3000)
left.set_speed(5000)
print(left.current_rpm)      # 3000
left.set_speed(1200)
print(left.current_rpm)      # 1200
left.stop()
print(left.current_rpm)      # 0