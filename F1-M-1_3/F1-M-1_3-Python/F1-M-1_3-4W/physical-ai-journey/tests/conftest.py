import pytest

from physical_ai.robot import Motor, Robot


@pytest.fixture
def left_motor():
    return Motor("left", 25, 3000)


@pytest.fixture
def right_motor():
    return Motor("right", 26, 3000)


@pytest.fixture
def rover(left_motor, right_motor):
    return Robot("rover", left_motor, right_motor)
