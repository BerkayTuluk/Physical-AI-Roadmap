from .motors import Motor


class Robot:
    def __init__(self, name, left, right):
        self.name = name
        self.left = left
        self.right = right
        self.sensors = []

    def add_sensor(self, sensor):
        self.sensors.append(sensor)

    def read_all(self):
        return {sensor.name: sensor.read() for sensor in self.sensors}

    def drive(self, speed):
        self.left.set_speed(speed)
        self.right.set_speed(speed)

    def turn_left(self, speed):
        self.left.set_speed(speed // 2)
        self.right.set_speed(speed)

    def stop(self):
        self.left.stop()
        self.right.stop()

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r}, sensors={len(self.sensors)})"


if __name__ == "__main__":
    left = Motor("left", 25, 3000)
    right = Motor("right", 26, 3000)
    rover = Robot("rover", left, right)

    print(rover)

    rover.drive(1500)
    print("Düz:", rover.left.current_rpm, rover.right.current_rpm)

    rover.turn_left(2000)
    print("Sola dönüş:", rover.left.current_rpm, rover.right.current_rpm)

    rover.stop()
    print("Durdu:", rover.left.current_rpm, rover.right.current_rpm)
