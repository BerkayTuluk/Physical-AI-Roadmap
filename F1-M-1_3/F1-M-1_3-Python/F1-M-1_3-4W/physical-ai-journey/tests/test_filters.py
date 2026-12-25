import numpy as np
import pytest

from physical_ai.filters import apply_ema


@pytest.mark.parametrize(
    "measurements, alpha, expected",
    [
        ([0, 10], 0.5, [0, 5]),
        ([0, 10, 10], 0.5, [0, 5, 7.5]),
        ([1, 2, 3], 1, [1, 2, 3]),
        ([1, 2, 3], 0, [1, 1, 1]),
    ],
    ids=[
        "two_values",
        "three_values",
        "alpha_one_no_smoothing",
        "alpha_zero_stuck_on_first",
    ],
)
def test_apply_ema_known_results(measurements, alpha, expected):
    result = apply_ema(measurements, alpha)

    assert np.allclose(result, expected)


@pytest.mark.parametrize("alpha", [0.1, 0.5, 0.9])
def test_apply_ema_constant_input_stays_constant(alpha):
    measurements = [5, 5, 5, 5, 5]

    result = apply_ema(measurements, alpha)

    assert len(result) == len(measurements)
    assert np.allclose(result, 5)
