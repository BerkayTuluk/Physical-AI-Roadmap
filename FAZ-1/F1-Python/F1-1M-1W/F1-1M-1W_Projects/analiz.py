import sys

from metin_araclari import kelimeleri_ayir, say, en_sik


def main():
    dosya_adi = sys.argv[1]

    with open(dosya_adi, encoding="utf-8") as dosya:
        metin = dosya.read()

    kelimeler = kelimeleri_ayir(metin)
    sayilar = say(kelimeler)

    print("Toplam kelime:", len(kelimeler))
    print("Farklı kelime:", len(sayilar))

    print()
    print("En sık geçen kelimeler:")
    for kelime, sayi in en_sik(sayilar):
        print(f"{kelime}: {sayi}")


#if __name__ == "__main__":
    #main()

import sys

from metin_araclari import kelimeleri_ayir, say, en_sik


def main2():
    if len(sys.argv) < 2:
        print("Kullanım: python analiz.py <dosya_adi> [adet]")
        sys.exit(1)

    dosya_adi = sys.argv[1]

    if len(sys.argv) > 2:
        try:
            adet = int(sys.argv[2])
        except ValueError:
            print(f"Adet bir sayı olmalı: {sys.argv[2]}")
            sys.exit(1)
        if adet < 1:
            print("Adet en az 1 olmalı.")
            sys.exit(1)
    else:
        adet = 10

    try:
        with open(dosya_adi, encoding="utf-8") as dosya:
            metin = dosya.read()
    except FileNotFoundError:
        print(f"Dosya bulunamadı: {dosya_adi}")
        sys.exit(1)

    kelimeler = kelimeleri_ayir(metin)
    if not kelimeler:
        print("Dosyada hiç kelime yok.")
        return

    sayilar = say(kelimeler)

    print("Toplam kelime:", len(kelimeler))
    print("Farklı kelime:", len(sayilar))

    print()
    print(f"En sık geçen {adet} kelime:")
    for kelime, sayi in en_sik(sayilar, adet):
        print(f"{kelime}: {sayi}")


if __name__ == "__main__":
    main2()