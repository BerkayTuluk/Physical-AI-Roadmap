class SensorError(Exception):
    """A general category encompassing all sensor errors."""


class SensorDisconnectedError(SensorError):
    """The sensor is not responding."""


class ReadingOutOfRangeError(SensorError):
    """The sensor reading is outside the expected range."""

    def __init__(self, sensor: str, value: float, low: float, high: float) -> None:
        self.sensor = sensor
        self.value = value
        self.low = low
        self.high = high
        super().__init__(f"{sensor} reading {value} is out of range ({low}, {high})")
