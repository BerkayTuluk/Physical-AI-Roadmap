#Selam, başlayalım. Bugünün iki konusu var:

#1. **Comprehension:** Listeyi, sözlüğü ve kümeyi tek satırda oluşturmak (60 dk)
#2. **Generator:** Veriyi ihtiyaç duyuldukça üretmek (60 dk)

#Önce comprehension'ı işleyip soruları çözelim, sonra generator'a geçeriz.

# Konu 1: Comprehension

## Neden gerekli?

#Bir listeden yeni bir liste üretmek çok sık yapılan bir iş:

#```python
#kareler = []
#for x in range(5):
#    kareler.append(x ** 2)
# [0, 1, 4, 9, 16]
#```

#Comprehension aynı işi tek satırda yapar:

#```python
#kareler = [x ** 2 for x in range(5)]
#```

#Soldan sağa şöyle oku: "`range(5)` içindeki her `x` için `x ** 2` değerini listeye koy."

## Yapı

#```text
#[ ifade   for eleman in kaynak   if koşul ]
#   ↑            ↑                   ↑
# ne konacak   neyi gezecek     hangilerini alacak (isteğe bağlı)
#```

## Filtreleme: sonda `if`

#```python
#sayilar = [-2, 3, -1, 5]

#pozitifler = [x for x in sayilar if x > 0]
# [3, 5]
#```

#`if` koşulu sonda olursa **eleman seçer**: koşulu sağlamayan elemanlar listeye girmez.

## Dönüştürme: başta `if / else`

#```python
#sifirla = [x if x > 0 else 0 for x in sayilar]
# [0, 3, 0, 5]
#```

#`if / else` başta olursa **her eleman listeye girer**, yalnızca değeri değişir. Liste uzunluğu aynı kalır.

#| Yazım | Uzunluk | Ne yapar? |
#|---|---|---|
#| `[x for x in L if x > 0]` | Kısalabilir | Filtreler |
#| `[x if x > 0 else 0 for x in L]` | Aynı kalır | Dönüştürür |

#İkinci örneğe dikkat: Negatifleri 0 yapıp pozitifleri olduğu gibi bırakmak, sinir ağlarında en çok kullanılan aktivasyon fonksiyonu olan **ReLU**'dur. F3'te bunu NumPy ve PyTorch ile yapacaksın, ama mantığı bu kadar.

## Dict ve set comprehension

#```python
#kelimeler = ["ai", "robot", "llm"]

#uzunluklar = {k: len(k) for k in kelimeler}
# {'ai': 2, 'robot': 5, 'llm': 3}

#ilk_harfler = {k[0] for k in kelimeler}
# {'a', 'r', 'l'}  — set: tekrar yok, sıra yok
#```

#- **Süslü parantez ve `anahtar: değer`:** dict
#- **Süslü parantez ve tek ifade:** set

## İç içe comprehension

#Matris konusunu hatırla: `M = [[3, 1], [0, 2]]` matrisinin satırları liste halinde yazılıyor. Bir sütunu okumak için:

#```python
#M = [[3, 1],
#     [0, 2]]

#ilk_sutun = [satir[0] for satir in M]
# [3, 0]
#```

#Matrisi düz bir listeye çevirmek (flatten) için iki `for` kullanılır:

#```python
#duz = [x for satir in M for x in satir]
# [3, 1, 0, 2]
#```

#İki `for`'u, normal iç içe döngü yazıyormuş gibi **soldan sağa** oku: önce dıştaki döngü (`satir`), sonra içteki (`x`).

# Ne zaman kullanmamalı?

#- **Mantık karmaşıksa:** Üç koşul ve iki döngü tek satıra sığıyorsa bile okunmaz. Normal döngü yaz.
#- **Amaç liste oluşturmak değilse:** Ekrana yazdırmak gibi işler için comprehension kullanma. Örneğin `[print(x) for x in L]` çalışır ama yanlış bir kullanımdır.

#Kural: Comprehension **yeni bir koleksiyon oluşturmak** içindir ve tek bakışta okunabilmelidir.

## Bu alanda nerede karşına çıkacak?

#- **Veri hazırlama:** Dosya isimlerini filtrelemek, etiketleri dönüştürmek
#- **ML:** Sözlükten kelime-indeks eşlemesi kurmak: `{k: i for i, k in enumerate(kelimeler)}`
#- **Robotik:** Sensör okumalarından geçersiz değerleri ayıklamak

## Sorular

#**Çıktıyı tahmin et** (önce kafanda bul, sonra çalıştırıp kontrol et):

#1. `[x * 2 for x in range(5)]`
#2. `{k: len(k) for k in ["ai", "robot", "llm"]}`
#3. `{x % 3 for x in range(10)}`
#4. `L = [-2, 3, -1, 5]` için:
#   - `[x for x in L if x > 0]`
#   - `[x if x > 0 else 0 for x in L]`
#5. `[x for satir in [[1, 2], [3, 4]] for x in satir]`

#**Kendin yaz:**

#6. 1'den 10'a kadar (10 dahil) **çift** sayıların karelerini içeren listeyi tek satırda yaz.
#7. `M = [[1, 2], [3, 4]]` matrisinin **ikinci sütununu** comprehension ile al.
#8. `sicakliklar = [21.5, -999, 22.1, 23.0, -999]` bir sensörden geliyor ve `-999` hatalı okuma demek. Hatalı değerleri çıkaran comprehension'ı yaz.

print({x % 3 for x in range(10)})
L = [-2, 3, -1, 5]
print([x for x in L if x > 0])

kelimeler = ["Robot", "ai", "Jetson", "ros"]
print([ x.upper() for x in kelimeler if len(x) > 2])

print([x * y for x in [1, 2] for y in [10, 20]])

print([(x, y) for x in [1, 2] for y in ["a", "b"]])


#-----------------------------------------------------------------------------------------------------------------------

#Doğru. İç içe `for` mantığı oturdu, comprehension konusu tamam.

# Konu 2: Generator

## Önce: `for` döngüsü aslında nasıl çalışır?

#`for` döngüsü listeyi, string'i ve dosyayı aynı şekilde gezebilir. Çünkü hepsi **iterable**, yani "sıradaki elemanı ver" isteğine cevap verebilen nesnelerdir. Arka planda iki fonksiyon çalışır:

#```python
#sayilar = [10, 20, 30]

#it = iter(sayilar)   # gezici (iterator) oluştur
#print(next(it))      # 10
#print(next(it))      # 20
#print(next(it))      # 30
#print(next(it))      # StopIteration hatası: eleman bitti
#```

#`for x in sayilar:` yazdığında Python bunu senin yerine yapar: `next()` çağırır, `StopIteration` gelince durur.

## Generator nedir?

#**Generator, elemanları önceden hazırlamak yerine istendiği anda tek tek üreten bir iterator'dır.** En kolay yolu, `return` yerine `yield` kullanan bir fonksiyon yazmaktır:

#```python
#def geri_sayim(n):
#    while n > 0:
#        yield n
#        n -= 1

#for sayi in geri_sayim(3):
#    print(sayi)   # 3, 2, 1
#```

## `yield` ile `return` farkı

#| | `return` | `yield` |
#|---|---|---|
#| Ne yapar? | Değeri döndürür ve fonksiyon **biter** | Değeri verir ve fonksiyon **duraklar** |
#| Sonraki çağrı | Fonksiyon baştan başlar | Kaldığı yerden devam eder |
#| Kaç değer? | Bir | İstendiği kadar |

#Adım adım bakalım:

#```python
#g = geri_sayim(3)   # henüz hiçbir kod çalışmadı, sadece generator oluştu
#next(g)             # 3 → yield'da duraklar, n hâlâ 3
#next(g)             # 2 → kaldığı yerden devam: n -= 1, döngü, yield
#next(g)             # 1
#next(g)             # StopIteration
#```

#Fonksiyon her `yield`'da bir fotoğraf karesi gibi donar ve bir sonraki `next()` çağrısında kaldığı yerden devam eder.

## Generator ifadesi

#Comprehension'ı köşeli yerine **normal parantezle** yazarsan generator olur:

#```python
#liste = [x ** 2 for x in range(5)]   # [0, 1, 4, 9, 16]
#gen   = (x ** 2 for x in range(5))   # <generator object ...>
#```

#Generator yazdırınca değerleri değil, nesnenin kendisini görürsün; çünkü değerler henüz üretilmedi. Bir fonksiyona tek argüman olarak verirken parantez bile gerekmez:

#```python
#toplam = sum(x ** 2 for x in range(5))   # 30
#```

## Neden kullanılır? Bellek

#```python
#import sys

#liste = [x for x in range(1_000_000)]
#gen   = (x for x in range(1_000_000))

#print(sys.getsizeof(liste))   # yaklaşık 8 MB
#print(sys.getsizeof(gen))     # yaklaşık 200 bayt
#```

#Liste bir milyon sayıyı bellekte tutar. Generator ise yalnızca "sıradakini nasıl üreteceğini" bilir. Buna **tembel değerlendirme** (*lazy evaluation*) denir.

## Dikkat: Generator tek kullanımlıktır

#```python
#gen = (x * 10 for x in range(3))

#print(list(gen))   # [0, 10, 20]
#print(list(gen))   # []  ← tükendi
#```

#Generator bir kere gezildikten sonra boşalır. Veriyi birden fazla kez kullanacaksan listeye çevir.

## Liste mi, generator mi?

#| Durum | Seçim |
#|---|---|
#| Veri küçük, tekrar tekrar kullanılacak | Liste |
#| İndeksle erişim gerekiyor (`veri[5]`) | Liste |
#| Veri çok büyük, bir kez gezilecek | Generator |
#| Veri sonsuz veya sürekli geliyor | Generator |

## Bu alanda nerede karşına çıkacak?

#**Büyük dosya okuma (bu Cumartesi):**

#```python
#def satirlari_oku(dosya_adi):
#    with open(dosya_adi, encoding="utf-8") as dosya:
#        for satir in dosya:
#            yield satir.strip()
#```

#10 GB'lık bir dosya bile belleği doldurmadan satır satır işlenir.

#**Batch üretmek (F3):** Model eğitiminde veri, küçük paketler (batch) halinde verilir. PyTorch'un `DataLoader` aracı da özünde bir iterator'dır:

#```python
#def batchler(veri, boyut):
#    for i in range(0, len(veri), boyut):
#        yield veri[i:i + boyut]

#list(batchler([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]
#```

#**Sensör akışı (robotik):** Bir sensörden gelen sürekli veri sonsuz bir akıştır. Generator bunu doğal olarak modeller: Her `next()` çağrısında yeni bir okuma gelir.

## Sorular

#**Çıktıyı tahmin et:**

#```python
#def onlar(n):
#    for i in range(n):
#        yield i * 10
#```

#1. `list(onlar(3))`
#2. `g = onlar(3)` yazdıktan sonra art arda `next(g)` ve `next(g)` çağırırsan ne döner?
#3. `g = onlar(3)` için `print(list(g))` iki kez yazılırsa ne yazdırılır?
#4. `sum(x * x for x in range(4))`
#5. `print([x * 2 for x in range(3)])` ile `print((x * 2 for x in range(3)))` farklı ne yazdırır?

#**Kendin yaz:**

#6. `n` sayısına kadar (n dahil) **çift sayıları** üreten `cift_sayilar(n)` generator fonksiyonunu yaz. `list(cift_sayilar(10))` sonucu `[0, 2, 4, 6, 8, 10]` olmalı.

#**Karar ver:**

#7. Aşağıdaki durumların her birinde liste mi, generator mı kullanırsın? Neden?
#   - a) 50 GB'lık bir robot log dosyasındaki hata satırlarını saymak
#   - b) 5 elemanlı bir menüyü programın farklı yerlerinde tekrar tekrar göstermek
#   - c) Kameradan sürekli gelen görüntü kareleri



def onlar(n):
    for i in range(n):
        yield i * 10


print(list(onlar(3)))

#def cift_sayilar(n):
#    return [cift_sayi_uret for cift_sayi_uret in range(n + 1) if cift_sayi_uret % 2 == 0]
# range'in 3. parametresi adım büyüklüğü: 0'dan başla, 2'şer atla
#def cift_sayilar(n):
#    yield from range(0, n + 1, 2)

# generator ifadesi döndürmek de geçerli
def cift_sayilar(n):
    return (sayi for sayi in range(n + 1) if sayi % 2 == 0)

print(list(cift_sayilar(10)))



print([x * 2 for x in range(3)])   # [0, 2, 4]
print((x * 2 for x in range(3)))   # <generator object <genexpr> at 0x10a3b...>

def kareler(n):
    for i in range(1, n + 1):
        yield i ** 2

print("Kareler 1 fonksiyonu")
print(list(kareler(1)))
def kareler(n):
    return  (i ** 2 for i in range(1, n + 1))
print("Kareler 2 fonksiyonu")
print(list(kareler(1)))

for k in kareler(4):
    print(k)
