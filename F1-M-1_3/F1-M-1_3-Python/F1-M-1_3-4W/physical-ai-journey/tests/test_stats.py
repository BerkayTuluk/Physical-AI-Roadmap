import pytest

from physical_ai.stats import summarize


def test_summarize_known_values():
    result = summarize([21.0, 23.0, 22.0, 26.0])

    assert result["count"] == 4
    assert result["min"] == 21.0
    assert result["max"] == 26.0
    assert result["mean"] == pytest.approx(23.0)


def test_summarize_single_value():
    result = summarize([22.5])

    assert result == {"count": 1, "min": 22.5, "max": 22.5, "mean": 22.5}


def test_summarize_negative_values():
    # Min/maks mantığı sıfırın altında da çalışmalı (örneğin -40 °C sensör sınırı)
    result = summarize([-5.0, -1.0, -10.0])

    assert result["min"] == -10.0
    assert result["max"] == -1.0


def test_summarize_empty_raises():
    with pytest.raises(ValueError, match="must not be empty"):
        summarize([])
