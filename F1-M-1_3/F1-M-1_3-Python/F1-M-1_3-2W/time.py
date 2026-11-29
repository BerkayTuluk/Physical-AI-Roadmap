from contextlib import contextmanager

import time
import functools


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f'{func.__name__} {elapsed:.4f} s sürdü.')
        return result
    return wrapper


if __name__ == '__main__':
    @timer
    def slow_read():
        time.sleep(0.5)  # yarım saniye bekle, sensör okuması gibi
        return 22.5


    a = slow_read()


    @timer
    def compute_average(values):
        return sum(values) / len(values)


    test = compute_average([21.5, 22.0, 23.1])
    print(a)
    print(test)
    print(slow_read.__name__)


#ContextManager Hali ile yazılışı
@contextmanager
def timer(func):
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    print(f'{func.__name__} {elapsed:.4f} s sürdü.')

#DUZELTILMIS HALI
@contextmanager
def timed(label):                              # fonksiyon değil, etiket
    start = time.perf_counter()
    try:
        yield                                  # with bloğunun içi burada çalışır
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label} {elapsed:.4f} s sürdü")

if __name__ == "__main__":
    with timed("bekleme"):
        time.sleep(0.3)