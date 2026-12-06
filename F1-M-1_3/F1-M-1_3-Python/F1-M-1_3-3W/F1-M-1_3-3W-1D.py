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
    def __init__(self, name : str, pin : int, max_rpm : int) -> None:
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
    def __init__(self, name : str, pin : int, max_rpm : int) -> None:
        self.name = name
        self.pin = pin
        self.max_rpm = max_rpm
        self.current_rpm = 0

    def set_speed(self, rpm : int) -> None:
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

import random


class Sensor:
    def __init__(self, name, pin, unit):
        self.name = name
        self.pin = pin
        self.unit = unit
        self.last_value = None

    def read(self):
        raise NotImplementedError("Alt sınıf read() metodunu yazmalı")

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


class Motor:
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


left = Motor("left", 25, 3000)
print(left)                  # Motor(name='left', pin=25, max_rpm=3000)
left.set_speed(5000)
print(left.current_rpm)      # 3000
left.set_speed(1200)
print(left.current_rpm)      # 1200
left.stop()
print(left.current_rpm)      # 0

class Robot:
    def __init__(self, name):
        self.name = name
        self.left = Motor("left", 25, 3000)      # Robot'un bir motoru VAR
        self.right = Motor("right", 26, 3000)    # bir tane daha
        self.sensors = []                        # sensör listesi VAR

    def add_sensor(self, sensor):
        self.sensors.append(sensor)

    def drive(self, rpm):
        self.left.set_speed(rpm)
        self.right.set_speed(rpm)

    def turn_left(self, rpm):
        self.left.set_speed(rpm // 2)            # sol yavaş
        self.right.set_speed(rpm)                # sağ hızlı → sola döner

    def stop(self):
        self.left.stop()
        self.right.stop()


rover = Robot("rover")
rover.add_sensor(TemperatureSensor("temp1", 34))
rover.turn_left(2000)
print(rover.left.current_rpm, rover.right.current_rpm)    # 1000 2000

class A:
    def hello(self):
        return "A"

class B(A):
    def hello(self):
        return "B + " + super().hello()

class C(B):
    pass

print(C().hello())

class ServoMotor(Motor2):
    def __init__(self, name, pin, max_rpm, angle=90):
        super().__init__(name, pin, max_rpm)
        self.angle = angle

    def set_angle(self, degrees):
        self.angle = max(0, min(degrees, 180))
        return self.angle
s = ServoMotor("gripper", 13, 60)
print(s)                 # ServoMotor(name='gripper', pin=13, max_rpm=60)
print(s.angle)           # 90
print(s.set_angle(200))  # 180
print(s.set_angle(-30))  # 0
print(s.set_angle(45))   # 45

class Lamp:
    def __init__(self, pin):
        self.pin = pin
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False


class Car:
    def __init__(self, name):
        self.name = name
        self.lamp = Lamp(12)

    def headlight(self):
        self.lamp.turn_on()