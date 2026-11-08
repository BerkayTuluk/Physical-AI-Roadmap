def kelimeleri_ayir(metin):
    parcalar = metin.lower().split()
    kelimeler = []
    for parca in parcalar:
        temiz_kelime = parca.strip(".,!?;:")
        if temiz_kelime:
            kelimeler.append(temiz_kelime)
    return kelimeler

def say(kelimeler):
    kelime_sayisi = {}
    for kelime in kelimeler:
        kelime_sayisi[kelime] = kelime_sayisi.get(kelime, 0) + 1
    return kelime_sayisi

def en_sik(sayilar, adet=10):
    sirali = sorted(sayilar.items(), key=lambda cift: cift[1], reverse=True)
    return sirali[:adet]

if __name__ == "__main__":
    kelimeler = kelimeleri_ayir(
        "Python ve veri. Python ile yapay zeka! Veri, Python ve robotik."
    )
    sayilar = say(kelimeler)
    print(en_sik(sayilar, adet=3))