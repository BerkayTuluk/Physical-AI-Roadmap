import random

def generate_temps ():
    sicakliklar = []
    for i in range(50):
        sicaklik = round(random.uniform(20, 25), 2)
        sicakliklar.append(sicaklik)
    return sicakliklar

#comprehension
def generate_temps2(n=50, low=20, high=25):
    return [round(random.uniform(low, high), 2) for _ in range(n)]

#def min_temp(sicaklik_listesi):
#    return min(sicaklik_listesi)

def min_temp(values):
    if not values: return None
    smallest = values[0]
    for value in values:
        if value < smallest:
            smallest = value
    return smallest

#def max_temp(sicaklik_listesi):
#    return max(sicaklik_listesi)

def max_temp(values):
    if not values: return None
    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest

def avg_temp(sicaklik_listesi):
    if not sicaklik_listesi: return None
    return  round((sum(sicaklik_listesi) / len(sicaklik_listesi)), 2)

def analyze_temps(sicaklik_listesi):
    minimum = min_temp(sicaklik_listesi)
    maximum = max_temp(sicaklik_listesi)
    ort = avg_temp(sicaklik_listesi)
    return  {"minimum": minimum, "maximum": maximum, "avg": ort}


if __name__ == "__main__":
    temps = generate_temps()
    print(temps)
    print(min_temp(temps))
    print(max_temp(temps))
    print(avg_temp(temps))
    print(analyze_temps(temps))

    assert min_temp(temps) == min(temps)
    assert max_temp(temps) == max(temps)

print("---------------1------------")
# 1
pts = {}
pts[(2, 3)] = "hedef"
print(pts[(2, 3)])
print("---------------2------------")
# 2
t = 7,
print(type(t), len(t))
print("---------------3------------")
# 3
r = [5, 2, 9]
yeni = sorted(r)
r.reverse()
print(yeni, r)