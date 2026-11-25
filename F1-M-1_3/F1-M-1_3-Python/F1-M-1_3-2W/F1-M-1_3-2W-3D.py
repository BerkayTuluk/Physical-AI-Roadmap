import functools


def f(*args):
    print(type(args), len(args))
f(10, 20, 30)

def g(**kwargs):
    print(kwargs)
g(x=1, y=2)


def max_temp(*temps):
    if not temps:
         return None
    return max(temps)

temps = [10, 20, 30, 40, 50]
print(max_temp(*temps))


def hello():
    return "hi"

a = hello
b = hello()
print(type(a))
print(b)

def make_adder(n):
    def add(x):
        return x + n
    return add

plus10 = make_adder(10)
print(plus10(5))
print(make_adder(3)(4))

def make_greeter(name):
    def greet():
        return f"Merhaba {name}"
    return greet()

g = make_greeter("Berkay")
# print(g())

def make_threshold(x):
    def threshold(n):
        if n > x:
            return True
        else:
            return False
    return threshold

def make_threshold2(limit):
    def is_above(value):
        return value > limit
    return is_above

is_hot = make_threshold(30)
print(is_hot(35))    # True
print(is_hot(25))    # False

def twice(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        result2 = func(*args, **kwargs)
        return result, result2
    return wrapper


def twice2(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)              # ilk çalıştırma, sonucu kullanmıyoruz
        return func(*args, **kwargs)       # ikinci çalıştırmanın sonucunu döndür
    return wrapper

@twice
def say(msg):
    print(msg)

say("ölçüm alındı")     # iki kez yazdırmalı


with open("data.txt", "w", encoding="utf-8") as f:
    f.write("22.5")
f.write("23.0")