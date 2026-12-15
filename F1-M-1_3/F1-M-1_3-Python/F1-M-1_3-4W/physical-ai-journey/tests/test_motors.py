import pytest
from physical_ai.robot.motors import ServoMotor

@pytest.mark.parametrize(
    "requested_speed, expected_rpm",
    [
        (1500, 1500),
        (5000, 3000),
        (-200, 0),
        (0, 0),
        (3000, 3000)
    ],
    ids=[
        "normal_speed",
        "above_max_rpm",
        "negative_speed",
        "minimum_speed",
        "maximum_speed",
    ],
)
def test_motor_speed_limits(left_motor, requested_speed, expected_rpm):
    left_motor.set_speed(requested_speed)

    assert left_motor.current_rpm == expected_rpm


@pytest.mark.parametrize(
    "requested_angle, expected_angle",
    [
        (45, 45),
        (200, 180),
        (-30, 0),
        (0, 0),
        (180, 180),
    ],
    ids=[
        "normal_angle",
        "above_max_angle",
        "negative_angle",
        "minimum_angle",
        "maximum_angle",
    ]
)
def test_servo_angle_clamping(requested_angle, expected_angle):
    servo = ServoMotor("gripper", 13, 60)
    servo.set_angle(requested_angle)

    assert servo.angle == expected_angle


def test_rover_drive_straight(rover):
    rover.drive(1500)

    assert rover.left.current_rpm == 1500
    assert rover.right.current_rpm == 1500


def test_rover_turn_left(rover):
    rover.turn_left(2000)

    assert rover.left.current_rpm == 1000
    assert rover.right.current_rpm == 2000


def test_rover_stop(rover):
    rover.drive(1500)
    rover.stop()

    assert rover.left.current_rpm == 0
    assert rover.right.current_rpm == 0