import functools
import time
from contextlib import contextmanager


def timer(func):
    """
    Fonksiyonun çalışma süresini ölçüp ekrana yazan decorator.

    Hafta 2'deki time.py'den taşındı. Fonksiyonun dönüş değerini değiştirmez;
    functools.wraps sayesinde fonksiyonun adı ve docstring'i korunur.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} {elapsed:.4f} s sürdü.")
        return result

    return wrapper


@contextmanager
def timed(label):
    """
    with bloğunun süresini ölçüp etiketle birlikte ekrana yazan context manager.

    Hafta 2'deki düzeltilmiş hali. Blok içinde hata olsa bile süre yazılır
    (finally).
    """
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label} {elapsed:.4f} s sürdü")
