#1. FUNCTION
def alan(genislik, yukseklik):
    return genislik * yukseklik

print(alan(3, 4))   # 12

def min_max(sayilar):
    return min(sayilar), max(sayilar)

en_kucuk, en_buyuk = min_max([4, 1, 9])
print(en_kucuk, en_buyuk)

def selamla(isim, mesaj="Merhaba"):
    return f"{mesaj}, {isim}"

selamla("Ali")             # 'Merhaba, Ali'
selamla("Ali", "Selam")    # 'Selam, Ali'

def ekle(eleman, liste=[]):      # YANLIŞ
    liste.append(eleman)
    return liste

ekle(1)   # [1]
ekle(2)   # [1, 2]  ← beklenmedik

def ekle(eleman, liste=None):           #DOGRU
    if liste is None:
        liste = []
    liste.append(eleman)
    return liste

#2. MODULLER VE IMPORT
#Modül nedir?
#Her .py dosyası bir modüldür. Dosyayı başka bir dosyadan içeri alabilirsin.

#Import çeşitleri
#import math                       # math.sqrt(16)
#from math import sqrt             # sqrt(16)
#import numpy as np                # np.array(...)
#from metin_araclari import say    # kendi modülün

def bol(a, b):
    return a // b, a % b

x = bol(7, 2)
print(type(x))

#Burada list [] şeklinde verildiği için her çağrımda liste değeşmez once ki cagrımlarında ne gonderilmişse içinde bulundurmaya devam eder.
# Bu da hataya neden olur
def ekle(eleman, liste=[]):
    liste.append(eleman)
    return liste

ekle(1)
print(ekle(2))