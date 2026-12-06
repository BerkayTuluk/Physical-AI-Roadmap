try:
    x = 10 / 2
except ZeroDivisionError:
    print("A")
else:
    print("B")
finally:
    print("C")