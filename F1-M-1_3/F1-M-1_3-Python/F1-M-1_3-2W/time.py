import time
import functools


def timer (func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.pref_count()
        result = func(*args, **kwargs)
        return result
    return wrapper