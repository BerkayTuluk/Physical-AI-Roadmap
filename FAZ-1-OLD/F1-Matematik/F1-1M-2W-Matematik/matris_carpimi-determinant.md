# Hafta 2 · Salı: Matris çarpımı ve determinant

## Matris çarpımı = iki dönüşüm art arda
- Önce A, sonra B → B · A (önce uygulanan sağda, f(g(x)) gibi)
- Sütun yöntemi: A'nın her sütununa B'yi uygula → sonucun sütunları
- Formül: her hücre = soldaki matrisin satırı · sağdaki matrisin sütunu
  | a b |   | e f |   | ae+bg  af+bh |
  | c d | · | g h | = | ce+dg  cf+dh |
- Sıra önemli: çoğu zaman A · B ≠ B · A
  - İstisna: her yönde eşit büyütme ve birim matris I sırayla değişmez
  - Yalnızca yatayda büyütme + döndürme → sonuçlar farklı
- Boyut: (m × n) · (n × p) = (m × p), iç boyutlar eşit olmalı
- I · A = A · I = A
- NumPy: A @ B matris çarpımı, A * B eleman eleman çarpım

## Determinant = karonun yeni alanı
- Birim karonun (i, j) dönüşümden sonra kaç karo büyüklüğünde olduğu
- Formül: det [[a, b], [c, d]] = a·d − b·c
- [[3, 0], [0, 2]] → 6: karo 3 × 2'lik dikdörtgen
- Her yönde 2 kat → 4, her yönde 3 kat → 9 (alan, uzunluk değil)
- Döndürme ve eğme → 1: alan değişmez
- Negatif → ayna gibi ters döner (sağ el ↔ sol el); −2 = 2 kat alan + ters
- 0 → sütunlar lineer bağımlı, düzlem çizgiye ezilir
  - Geri alınamaz: farklı noktalar aynı yere düşer, bilgi kaybolur
  - Örnek: [[1, 2], [2, 4]] ile (2, 0) ve (0, 1) ikisi de (2, 4)'e gider
- det(A · B) = det(A) · det(B)
- NumPy: np.linalg.det(A), küçük yuvarlama hataları normal

## Nerede kullanacağım?
- Sinir ağları: katmanlar art arda çarpılan dönüşümler (F3)
- Robot kolu: eklem dönüşümlerinin çarpımı (F6)
- Jacobian determinantı 0'a yaklaşınca robot kolu tekil konuma girer (F6)
- Pazar: ters matris yalnızca det ≠ 0 iken vardır