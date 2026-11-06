#FUNCTION
from itertools import count


def cember_cevre_hesapla(r, pi=3.14159):
    """Burada pi yi tanımlarken bir değer verdik default bir değer"""
    output = 2*pi*r
    return output

sonuc = cember_cevre_hesapla(2)
print(sonuc)

def hesapla(boy, kilo, *args):
    """Burada args gönderilsede olur gönderilmesede olur nekadar değer girerseniz o kadar eleman alır. Flexible function denir."""
    print("flexible: " + str(args))
    output = (boy+kilo)*args[0]
    return output

sonuc2 = hesapla(1.85, 95, 5, 10, 20)
print(sonuc2)

#Lambda Function
sonuc3 = lambda x: x*x
print(sonuc3(3))


#LIST
listem =[1, 2, 3, 4, 5]
print(listem)
print(type(listem))

gunlerListesi = ["pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
print(gunlerListesi[2])
print(gunlerListesi[-1])
print(gunlerListesi[0:4])

print(dir(listem)) # dir ile içerisine verilenin type algılanır ve bu tipte ki veriler ile hangi işlemleri yapabileceğimiz görülür
help(listem.append) #help ile dir functionundan baktığımız kullanılabilir şeylerin ne işe yaradığını görebiliriz.

listem.append(6)
print(listem)
listem.remove(2)
print(listem)
listem.reverse()
print(listem)


#TUPLE
tupleListem = (10, 20, 20, 50, 1, 2, 2, 3, 4, 5)
print(tupleListem)
print(tupleListem.count(20))
print(tupleListem.index(20))


#DICTIONERY
listemD = {"Ali":32, "Veli": 45, "Ayse":18}
print(listemD)
print(listemD["Ali"])
print(listemD.keys())
print(listemD.values())

#SET
#Tekrar olmaz: İkinci "kırmızı" otomatik olarak düştü.
#Sıra yoktur: Çıktının sırası değişebilir. Bu yüzden renkler[0] gibi indeksle erişim hata verir.
#Elemanlar değiştirilemez türden olmalıdır: str, int ve tuple eleman olabilir, list olamaz.
renkler = {"kırmızı", "mavi", "kırmızı", "yeşil"}
print(renkler)   # {'mavi', 'yeşil', 'kırmızı'}


#KODLAMA
#Telefon Rehberi
TelefonRehberi = {"Ali Tel": 111222222, "Veli Tel": 22223333} #telefon rehberini dictionery olarak tasarladım.
#Kelime Sıklığı
metin = "python java python csharp java python"
metinParcala = metin.split()
kelime_sayilar = {}
for i in metinParcala:
    if i in kelime_sayilar:
        kelime_sayilar[i] += 1
    else:
        kelime_sayilar[i] = 1

print(kelime_sayilar)
Kilmeler = ["Embedded", "Embedded", "Embedded", "YZ", "YZ", "LLM", "Robotik", "Robotik", "AI"]
tekrarlar = {}
for i in Kilmeler:
    if i in tekrarlar:
        tekrarlar[i] += 1
    else:
        tekrarlar[i] = 1

for kelime, sayi in tekrarlar.items():
    if sayi > 1:
        print(kelime, sayi)

#Claude kod örnekleri
# Telefon rehberi
telefon_rehberi = {"Ali": "05321112233", "Veli": "05334445566"}

telefon_rehberi["Ayşe"] = "05357778899"          # ekleme
print(telefon_rehberi.get("Ali", "Kayıt yok"))   # güvenli arama
telefon_rehberi.pop("Veli", None)                # güvenli silme


def say(elemanlar):
    sayilar = {}
    for eleman in elemanlar:
        sayilar[eleman] = sayilar.get(eleman, 0) + 1
    return sayilar


# Kelime sıklığı
metin = "python java python csharp java python"
print(say(metin.split()))

# Tekrar edenleri bulma
konular = ["Embedded", "Embedded", "Embedded", "YZ", "YZ",
           "LLM", "Robotik", "Robotik", "AI"]

for konu, sayi in say(konular).items():
    if sayi > 1:
        print(konu, sayi)

from collections import Counter
#Gerçek projelerde ise Counter kullan.
sayilar = Counter(metin.split())
print(sayilar)                 # Counter({'python': 3, 'java': 2, 'csharp': 1})
print(sayilar.most_common(1))  # [('python', 3)]

print("Bak")
#print(telefon_rehberi["Zeynep"]) #Burada hata verdi bulamadı
print(telefon_rehberi.get("Zeynep")) #Burada hata vermeden None diye cevap döndü

tekrar_edenler = set()
for i in set(konular):
    tekrar_sayilari = konular.count(i)
    if tekrar_sayilari > 1:
        tekrar_edenler.add((i, tekrar_sayilari))

print(tekrar_edenler)

gorulenler = set()
tekrar_edenler = set()

for konu in konular:
    if konu in gorulenler:
        tekrar_edenler.add(konu)
    else:
        gorulenler.add(konu)

print(tekrar_edenler)   # {'Embedded', 'YZ', 'Robotik'}
