class Motor:
    def __init__(self, name, pin, max_rpm):
        self.name = name
        self.pin = pin
        self.max_rpm = max_rpm
        self.current_rpm = 0

    def set_speed(self, speed):
        self.current_rpm = max(0, min(speed, self.max_rpm))

    def stop(self):
        self.current_rpm = 0

    def __repr__(self):
        return (
            f"{type(self).__name__}(name={self.name!r}, "
            f"pin={self.pin}, max_rpm={self.max_rpm})"
        )


class ServoMotor(Motor):
    def __init__(self, name, pin, max_rpm, angle=90):
        super().__init__(name, pin, max_rpm)
        self.angle = angle

    def set_angle(self, degrees):
        self.angle = max(0, min(degrees, 180))
        return self.angle


if __name__ == "__main__":
    motor = Motor("left", 25, 3000)
    print(motor)

    motor.set_speed(5000)
    print("5000 istendi:", motor.current_rpm)

    motor.set_speed(-200)
    print("-200 istendi:", motor.current_rpm)

    motor.set_speed(1500)
    print("1500 istendi:", motor.current_rpm)

    motor.stop()
    print("Durduruldu:", motor.current_rpm)

    print()

    servo = ServoMotor("gripper", 13, 60)
    print(servo)
    print("Başlangıç açısı:", servo.angle)
    print("200 istendi:", servo.set_angle(200))
    print("-30 istendi:", servo.set_angle(-30))
    print("45 istendi:", servo.set_angle(45))
