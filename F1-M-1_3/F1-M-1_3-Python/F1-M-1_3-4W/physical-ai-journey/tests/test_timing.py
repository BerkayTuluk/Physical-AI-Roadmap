import pytest

from physical_ai.timing import timed, timer


def test_timer_keeps_return_value_and_name(capsys):
    @timer
    def add(a, b):
        return a + b

    result = add(2, 3)

    assert result == 5
    assert add.__name__ == "add"  # functools.wraps adı korur
    assert "add" in capsys.readouterr().out  # süre satırı ekrana yazıldı


def test_timed_prints_label(capsys):
    with timed("bekleme"):
        pass

    assert "bekleme" in capsys.readouterr().out


def test_timed_prints_even_when_block_raises(capsys):
    with pytest.raises(ZeroDivisionError):
        with timed("hatalı blok"):
            1 / 0

    assert "hatalı blok" in capsys.readouterr().out
