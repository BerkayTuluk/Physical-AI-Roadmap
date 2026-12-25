from physical_ai.robot import (
    FaultyTemperatureSensor,
    Motor,
    ReadingOutOfRangeError,
    Robot,
    SensorDisconnectedError,
    read_sensor,
)

if __name__ == "__main__":
    left_motor = Motor("left", 25, 3000)
    right_motor = Motor("right", 26, 3000)
    rover = Robot("rover", left_motor, right_motor)

    faulty_temp_sensor = FaultyTemperatureSensor(
        "faulty_temp",
        32,
        disconnection_probability=0.3,
        implausible_value_probability=0.1,
    )

    successful_values = 0
    skipped_values = 0
    disconnected_values = 0
    total_disconnected_values = 0

    rover.drive(1500)
    try:
        for _ in range(30):
            try:
                reading = read_sensor(faulty_temp_sensor, low=-40, high=125)
            except ReadingOutOfRangeError:
                skipped_values += 1
            except SensorDisconnectedError as e:
                disconnected_values += 1
                total_disconnected_values += 1
                if disconnected_values >= 3:
                    runtime_error_message = (
                        f"{faulty_temp_sensor.name} has been disconnected 3 times. "
                        "Stopping the robot."
                    )
                    raise RuntimeError(runtime_error_message) from e
            else:
                successful_values += 1
                disconnected_values = 0
    finally:
        rover.stop()
        print(
            f"Stopped the motors. Left motor RPM: {left_motor.current_rpm}, "
            f"Right motor RPM: {right_motor.current_rpm}"
        )
        print(
            f"Successful readings: {successful_values}, "
            f"Skipped readings: {skipped_values}, "
            f"Disconnected readings: {total_disconnected_values}"
        )
