import time
from dataclasses import dataclass, field
from datetime import datetime

from .exceptions import ReadingOutOfRangeError, SensorDisconnectedError
from .sensors import FaultyTemperatureSensor, Sensor


@dataclass(frozen=True)
class SensorReading:
    sensor: str
    value: float
    unit: str
    timestamp: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        if not self.sensor:
            raise ValueError("Sensor name cannot be empty")


def read_sensor(sensor: Sensor, low: float, high: float) -> SensorReading:
    value = sensor.read()
    if not (low <= value <= high):
        raise ReadingOutOfRangeError(sensor.name, value, low, high)
    sensor_reading = SensorReading(sensor=sensor.name, value=value, unit=sensor.unit)
    return sensor_reading


if __name__ == "__main__":
    reading = SensorReading(sensor="Temperature", value=25.5, unit="°C")
    print(reading)
    time.sleep(1)  # Simulate a delay
    reading2 = SensorReading(sensor="Temperature", value=26.0, unit="°C")
    print(reading2)
    time.sleep(1)  # Simulate a delay
    # reading3 = SensorReading(sensor="Temperature", value=27.0, unit="°C")
    # reading3.value = 28.0  # This will raise an error because the dataclass is frozen
    # print(reading3)
    faulty_sensor = FaultyTemperatureSensor(
        "FaultyTemp",
        36,
        disconnection_probability=0.2,
        implausible_value_probability=0.2,
    )
    for _ in range(20):
        try:
            reading = read_sensor(faulty_sensor, low=-40, high=125)
        except ReadingOutOfRangeError as e:
            print(f"value skipped: {e}")
        except SensorDisconnectedError as e:
            print(e)
        else:
            print(reading)
