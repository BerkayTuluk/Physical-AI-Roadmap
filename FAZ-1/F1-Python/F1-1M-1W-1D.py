#1. Değişkenler (Variables)
Yas = 25 #int
isim = "Berkay" #string
kilo = 95.2 #float
EvliMi = True #Boolean
hobiler = ["Robotik", "Embedded", "AI"] #list
fobiler = ("fobi1", "fobi2") #tuple (bunlar değiştirilemez listelerdir.)
kelimeler = {"isim" : "Berkay", "Soyad" : "Tuluk"} #Dictionery
print(type(kelimeler))

#2. Sayılar (Numbers)
#Temel operatör işlemleri
# + Toplama
# - Çıkarma
# * Çarpma
# / Bolme
# // Tam Bolme
# % Kalan Bulma
# ** Üs Alma

#3. String İşlemleri (Metin İşlemleri)
isim = "Berkay"
soyisim = "Tuluk"

tam_isim = isim + " " + soyisim
print(tam_isim)
print(tam_isim.upper()) #Büyük Harfe Çevirme
print(tam_isim.lower()) #Küçük Harfe Çevirme
print(tam_isim.capitalize()) #İlk Harfi Büyütme
print(len(tam_isim)) #Uzunluk bulma
print(tam_isim[2]) #Metinde ki karaktere ulaşma metin içerisinde ki 2. harfe ulaşır. sayımlar 0 1 2 3 diye gider
#!! ÖNEMLİ F-STRING
print(f"Benim adım {isim}, yaşım {Yas}") #F-string, metinlerin içine değişkenleri ve hesaplama sonuçlarını yerleştirmemizi sağlar.
fiyat = 125.5678
print(f"Fiyat: {fiyat:.2f} TL") #Buradaki .2f, virgülden sonra iki basamak gösterilmesini sağlar.

#5. Kontrol Akışı (Control Flow)
if Yas >= 18:
    print("Reşitsiniz.")
else:
    print("Reşit değilsiniz.")


notu = 75
if notu >= 85:
    print("Çok iyi")
elif notu >= 70:
    print("İyi")
elif notu >= 50:
    print("Geçtiniz")
else:
    print("Kaldınız")
#Karşılaştırma operatörleri
# ==	Eşit mi?
# !=	Eşit değil mi?
# >	Büyük mü?
# <	Küçük mü?
# >=	Büyük veya eşit mi?
# <=	Küçük veya eşit mi?

yas = 25
ehliyet = True
if yas >= 18 and ehliyet == True:
    print("Araç kullanabilirsiniz.")

#Döngüler
for sayi in range(1, 6):
    print(sayi)

sayi = 1
while sayi <= 5:
    print(sayi)
    sayi += 1