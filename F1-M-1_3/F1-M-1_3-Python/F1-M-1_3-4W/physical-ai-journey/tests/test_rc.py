import math

import numpy as np
import pytest

from physical_ai.rc import half_life, voltage


def test_voltage_at_time_zero_equals_initial_voltage():
    assert voltage(0, 3.3, 1) == pytest.approx(3.3)


def test_voltage_after_one_tau():
    # Bir zaman sabiti sonra gerilim, başlangıcın e^-1 katına (~%36.8) düşer
    assert voltage(1, 3.3, 1) == pytest.approx(3.3 * math.exp(-1))


@pytest.mark.parametrize("tau", [0.5, 1.0, 2.0])
def test_voltage_at_half_life_is_half_of_initial(tau):
    t_half = half_life(tau)

    assert voltage(t_half, 3.3, tau) == pytest.approx(3.3 / 2)


def test_voltage_accepts_numpy_array():
    t = np.array([0, 1, 2])

    result = voltage(t, 1, 1)

    assert result.shape == (3,)
    assert np.allclose(result, np.exp([0, -1, -2]))
