import random

from .exceptions import SensorDisconnectedError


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


class FaultyTemperatureSensor(TemperatureSensor):
    def __init__(
        self,
        name: str,
        pin: int,
        disconnection_probability: float = 0.1,
        implausible_value_probability: float = 0.1,
    ) -> None:
        super().__init__(name, pin)
        self.disconnection_probability = disconnection_probability
        self.implausible_value_probability = implausible_value_probability

    def read(self) -> float:
        sample = random.random()
        if sample < self.disconnection_probability:
            raise SensorDisconnectedError(f"{self.name} is disconnected.")
        elif (
            sample < self.implausible_value_probability + self.disconnection_probability
        ):
            self.last_value = -999.0  # Implausible value
        else:
            super().read()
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

    faulty_temp_sensor = FaultyTemperatureSensor(
        "faulty_temp",
        36,
        disconnection_probability=0.2,
        implausible_value_probability=0.2,
    )
    for _ in range(20):
        try:
            faulty_value = faulty_temp_sensor.read()
        except SensorDisconnectedError as e:
            print(e)
        else:
            print(faulty_temp_sensor, faulty_value, faulty_temp_sensor.unit)
