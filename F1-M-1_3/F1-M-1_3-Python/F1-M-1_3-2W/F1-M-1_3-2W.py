import random
from itertools import islice
from collections import deque

def generate_temps(n=50, low=20, high=25):
    return [round(random.uniform(low, high), 2) for _ in range(n)]

temps = generate_temps(n=50, low=20, high=25)

hot = [t for t in temps if t > 24]
fahr = [t * 9/5 + 32 for t in temps]
indexed = {i: t for i, t in enumerate(temps)}
rounded = {round(t) for t in temps}
print(hot)
print(fahr)
print(indexed)
print(rounded)


def sensor_stream():
    while True:                       # sonsuz akış
        yield round(random.uniform(20, 25), 2)

def moving_average(stream, k=5):
    stream_list = []
    for derece in stream:
        stream_list.append(derece)

        if len(stream_list) > k:
            stream_list.pop(0)

        if len(stream_list) == k:
            yield round(sum(stream_list) / k, 2)

def moving_average2(stream, k=5):
    window = deque(maxlen=k)          # bir kez, döngüden önce
    for value in stream:
        window.append(value)          # dolunca en eskisi kendiliğinden düşer
        if len(window) == k:
            yield round(sum(window) / k, 2)


stream = sensor_stream()

averages = moving_average2(stream, k=5)

first_20 = list(islice(averages, 20))

for indeks, ortalama in enumerate(first_20):
    print(f"{indeks + 1}. Ortalama: {ortalama} °C")


g = (x for x in [1, 2, 3])
print(list(g))
print(list(g))

def g():
    print("başladı")
    yield 5
h = g()
print("çağrıldı")
print(next(h))

print(type({}), type({1}))