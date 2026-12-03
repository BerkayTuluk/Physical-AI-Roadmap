import random

class Sensor:
    def __init__(self, name, pin, unit):
        self.name = name
        self.pin = pin
        self.unit = unit
        self.last_value = None

    def read(self):
        raise NotImplementedError("The subclass must implement the read() method.")

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r}, pin={self.pin})"

class TemperatureSensor(Sensor):
    def __init__(self, name, pin):
        super().__init__(name, pin, "°C")

    def read(self):
        self.last_value = round(random.uniform(20, 25), 2)
        return self.last_value

class LightSensor(Sensor):
    def __init__(self, name, pin, max_lux=1000):
        super().__init__(name, pin, "lux")
        self.max_lux = max_lux

    def read(self):
        self.last_value = round(random.uniform(0, self.max_lux), 2)
        return self.last_value

if __name__ == "__main__":
    sensors = [TemperatureSensor("temp1", 34), LightSensor("light1", 35)]
    for s in sensors:
        print(s, s.read(), s.unit)