# Hafta 1 notları

## C# ile Python arasında dikkatimi çeken 5 fark

1. **String'ler değiştirilemez.** `kelime.strip()` kelimeyi değiştirmez,
   yeni bir string döndürür; sonucu bir değişkene atamak gerekir.
   C#'taki `s = s.Trim()` ile aynı mantık.
2. **Varsayılan değer bir kez oluşturulur.** `def f(liste=[])` yazınca
   tüm çağrılar aynı listeyi paylaşır. Doğrusu: `liste=None`.
3. **Negatif indeks sondan sayar.** `liste[-1]` son eleman,
   `liste[:-5]` son 5 hariç hepsi. Dilimleme sınırı aşınca hata vermez.
   C#'ta sınırı aşmak hata verirdi.
4. **Tip yazmak zorunlu değil.** Bir değişken önce `str`, sonra `list`
   olabilir. Python izin veriyor, ama okunabilirlik için yapmamalıyım.
5. **Boş değerler `False` sayılır.** `""`, `[]`, `{}` ve `0` koşulda
   `False` olur. `if kelime != "":` yerine `if kelime:` yeterli.

Diğerleri:
- `sys.argv[0]` script'in kendi adı, argümanlar 1'den başlıyor.
- İsimlendirme `snake_case`; `PascalCase` sadece sınıflar için.
- Fonksiyon birden fazla değeri `tuple` olarak döndürebiliyor.
- `with open(...)`, C#'taki `using` gibi dosyayı otomatik kapatıyor.

## Bu hafta yaptığım hatalar ve öğrendiğim ders

| Hata | Ders |
|---|---|
| `strip()` metnin tamamına uyguladım | Önce böl, sonra her kelimeyi ayrı temizle |
| `strip()` sonucunu atamadım | String değişmez, sonucu yakalamam lazım |
| `say()` boş listede `print` yapıp `None` döndürdü | Fonksiyon her durumda aynı türü döndürmeli, yardımcı fonksiyon `print` yapmamalı |
| Tekrarları `count()` ile buldum | `count()` listeyi her seferinde baştan gezer; `set` ile tek geçiş yeterli |
| PyCharm Run butonunda `IndexError` aldım | Run butonu argüman göndermez, terminalden çalıştırmalıyım |
| `-5` adet girince anlamsız sonuç aldım | Girdide hem tür hem değer kontrol edilmeli |
| Matrisi satır satır okudum | `i` ve `j`'nin gittiği yeri sütunlar gösterir |
| Kopyaladığım `−` işareti hata verdi | `invalid character` hatasında görünmeyen karakterlere bak |

## Matematik

- **Seviye tespiti:** Temel sağlam, hatalar kavramsal değil kural uygulama hatası.
  Tekrar testinde eğim, negatif üs ve logaritma kuralları oturdu.
- **Vektör ve lineer kombinasyon:** Rahat geçti.
- **Span:** İlk anlatımda anlamadım, tren rayı benzetmesiyle oturdu.
  Tek yön çizgi, iki farklı yön düzlem.
- **Lineer bağımlılık:** Yeni yer açmayan vektör bağımlıdır.
  Düzlemde 3 vektör her zaman bağımlı.
- **Matris:** İlk anlatımda takıldım, sütunları okumayı öğrenince çözüldü.
  Matris · vektör = sütunların lineer kombinasyonu.

## Proje: Metin analiz aracı

- Fonksiyonları `metin_araclari.py` modülüne ayırdım, `analiz.py` import ediyor.
- `sys.argv`, `try / except`, `sys.exit(1)` ile komut satırı aracı yazdım.
- README yazıp repoya gönderdim.
- Bilinen sınırlama: Türkçe ekler (`zeka` ve `zekanın` ayrı sayılıyor).

## Kendi yorumum

- Bu hafta en çok zorlandığım şey: [ Python söz dizimine alışmak ve bazı matamatiksel konuları hatırlamak. Ve bu matematik konularını python ile koda yansıtmak]
- En keyif aldığım kısım: [ Matematik ile pythonu birleştirmek ve koda dökmek]
- C# geçmişimin işime yaradığı yer: [ Algortima kurarken ve kodsal açıdan düşünmekte işime yaradı.]

