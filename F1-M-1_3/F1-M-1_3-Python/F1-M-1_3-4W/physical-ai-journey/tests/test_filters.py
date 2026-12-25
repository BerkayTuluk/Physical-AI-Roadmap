import numpy as np
import pytest

from physical_ai.filters import apply_ema, moving_average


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


@pytest.mark.parametrize(
    "values, k, expected",
    [
        ([1, 2, 3, 4, 5], 2, [1.5, 2.5, 3.5, 4.5]),
        ([1, 2, 3, 4, 5], 3, [2, 3, 4]),
        ([1, 2, 3], 1, [1, 2, 3]),
        ([1, 2, 3], 3, [2]),
    ],
    ids=["window_2", "window_3", "window_1_no_smoothing", "window_equals_length"],
)
def test_moving_average_known_results(values, k, expected):
    assert moving_average(values, k) == pytest.approx(expected)


def test_moving_average_output_is_k_minus_one_shorter():
    values = list(range(20))

    assert len(moving_average(values, 5)) == len(values) - 5 + 1


def test_moving_average_invalid_window_raises():
    with pytest.raises(ValueError, match="at least 1"):
        moving_average([1, 2, 3], 0)
