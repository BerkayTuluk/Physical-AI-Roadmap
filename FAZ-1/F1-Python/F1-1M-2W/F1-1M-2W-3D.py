def goster(*args):
    print(type(args))

goster(1, 2)



#**Kendin yaz:**

#6. İstediğin sayıda sayı alıp ortalamasını döndüren `ortalama(*sayilar)` fonksiyonunu yaz. Hiç sayı verilmezse `None` döndürsün.

#```python
#ortalama(2, 4, 6)   # 4.0
#ortalama()          # None
#```
def ortalama(*sayilar):
    if not sayilar:
        return  None
    return  sum(sayilar) / len(sayilar)

print(ortalama())



from functools import wraps

def log(fonksiyon):
    @wraps(fonksiyon)
    #def sarici(*args, **kwargs):
    #    sonuc = fonksiyon(*args, **kwargs)
    #    print(f"{fonksiyon.__name__}: args:{args}, kwargs:{kwargs}")
    #    return sonuc
    def sarici(*args, **kwargs):
        print(f"{fonksiyon.__name__} çağrıldı: args={args}, kwargs={kwargs}")
        return fonksiyon(*args, **kwargs)
    return sarici

@log
def topla(a, b):
    return a + b

print(topla(2, 3))


def sessiz(fonksiyon):
    def sarici(*args, **kwargs):
        sonuc = fonksiyon(*args, **kwargs)
        return sonuc
    return sarici
print(sessiz(2))

class Kutu:
    def __enter__(self):
        print("aç")
        return self
    def __exit__(self, hata_turu, hata, iz):
        print("kapat")
        return False

print("başla")
with Kutu():
    print("içeride")
print("bitti")

with Kutu():
    print("içeride")
    #x = 1 / 0
    print("bu satır")

print("BASKA BOLUM")

from contextlib import contextmanager
@contextmanager
def etiket(ad):
    print(f"<{ad}>")
    try:
        yield
    finally:
        print(f"</{ad}>")

with etiket("robot"):
    print("hareket")

@contextmanager
def motor_calistir():
    print("Motor çalıştı")
    try:
        yield
    finally:
        print("Motor durdu")

with motor_calistir():
    print("Robot ilerliyor")
    raise RuntimeError("Sensör hatası!")

# Motor çalıştı
# Robot ilerliyor
# Motor durdu
# RuntimeError: Sensör hatası!