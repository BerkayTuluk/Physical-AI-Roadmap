# Metin Analiz Aracı

Bir metin dosyasındaki kelimeleri sayan ve en sık geçen kelimeleri listeleyen komut satırı aracı.

F1 · Hafta 1 mini projesi. Physical AI yol haritamda Python'a geçişin bir parçası olarak yazıldı.

## Özellikler

- Toplam ve farklı kelime sayısı
- En sık geçen kelimeler, sayıları seçilebilir
- Büyük-küçük harf ve noktalama farklarını yok sayma
- Hatalı kullanımda anlaşılır mesajlar

## Kullanım

Harici bir kütüphane gerekmez, Python 3 yeterli.

```bash
python analiz.py <dosya_adi> [adet]
```

- `dosya_adi`: Analiz edilecek metin dosyası (UTF-8)
- `adet`: Listelenecek kelime sayısı, isteğe bağlı, varsayılan 10

## Örnek

```bash
python analiz.py ornek.txt 3
```

```text
Toplam kelime: 26
Farklı kelime: 19

En sık geçen 3 kelime:
python: 3
veri: 3
yapay: 2
```

## Proje yapısı

```text
├── analiz.py          # Komut satırı arayüzü
├── metin_araclari.py  # Metin işleme fonksiyonları
└── ornek.txt          # Örnek metin
```

| Fonksiyon | Görevi |
|---|---|
| `kelimeleri_ayir(metin)` | Metni küçük harfe çevirir, noktalamayı temizler, kelimelere ayırır |
| `say(kelimeler)` | Her kelimenin kaç kez geçtiğini sözlük olarak döndürür |
| `en_sik(sayilar, adet=10)` | En sık geçen kelimeleri çoktan aza sıralar |

## Bilinen sınırlamalar

- Türkçe ekleri ayırmaz: `zeka` ve `zekanın` farklı kelimeler sayılır.
- Yalnızca kelimenin başındaki ve sonundaki noktalamayı temizler. `C++` gibi kelimeler olduğu gibi kalır.
- Büyük `İ` harfi küçültülürken Türkçe kurallarına göre dönüşmeyebilir.

## Öğrendiklerim

- Fonksiyonlar, varsayılan argümanlar ve modüller
- `if __name__ == "__main__":` ile modülü hem import edilebilir hem çalıştırılabilir yapmak
- `dict.get()` ile sayma, `sorted()` ve `lambda` ile sıralama
- String'lerin değiştirilemez olması: `strip()` yeni bir string döndürür
- `sys.argv` ile komut satırı argümanları
- `try / except` ile hata yakalama, girdide tür ve değer kontrolü