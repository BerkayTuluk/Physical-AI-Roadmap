from physical_ai.robot import LightSensor, Motor, Robot, TemperatureSensor

if __name__ == "__main__":
    left = Motor("left", 25, 3000)
    right = Motor("right", 26, 3000)
    rover = Robot("rover", left, right)

    rover.add_sensor(TemperatureSensor("temp1", 34))
    rover.add_sensor(LightSensor("light1", 35))

    print(rover)
    print("Sensörler:", rover.read_all())

    rover.drive(1500)
    print("Düz:", rover.left.current_rpm, rover.right.current_rpm)

    rover.turn_left(2000)
    print("Sola dönüş:", rover.left.current_rpm, rover.right.current_rpm)

    rover.stop()
    print("Durdu:", rover.left.current_rpm, rover.right.current_rpm)
