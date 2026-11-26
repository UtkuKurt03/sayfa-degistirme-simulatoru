def optimal(sayfalar, cerceve_sayisi):
    if cerceve_sayisi < 1:
        raise ValueError("Çerçeve sayısı en az 1 olmalı.")

    bellek = []
    adimlar = []
    hata_sayisi = 0
    sira = 0

    for sayfa in sayfalar:
        sira += 1
        isabet = sayfa in bellek
        cikan_sayfa = None

        if not isabet:
            hata_sayisi += 1
            if len(bellek) == cerceve_sayisi:
                kalan_sayfalar = sayfalar[sira:]
                en_gec = -1

                for eski_sayfa in bellek:
                    sonraki = len(kalan_sayfalar)
                    if eski_sayfa in kalan_sayfalar:
                        sonraki = kalan_sayfalar.index(eski_sayfa)
                    if sonraki > en_gec:
                        en_gec = sonraki
                        cikan_sayfa = eski_sayfa
                bellek.remove(cikan_sayfa)
            bellek.append(sayfa)

        adimlar.append({
            "sayfa": sayfa,
            "isabet": isabet,
            "cikan_sayfa": cikan_sayfa,
            "bellek": bellek.copy(),
        })

    isabet_sayisi = len(sayfalar) - hata_sayisi
    return {"adimlar": adimlar, "hata_sayisi": hata_sayisi, "isabet_sayisi": isabet_sayisi}


if __name__ == "__main__":
    sayfalar = [6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2]
    for cerceve in [3, 6]:
        sonuc = optimal(sayfalar, cerceve)
        print(f"\n{cerceve} çerçeve")
        for adim in sonuc["adimlar"]:
            durum = "İsabet" if adim["isabet"] else "Sayfa hatası"
            cikan = adim["cikan_sayfa"]
            print(adim["sayfa"], durum, "| Bellek:", adim["bellek"],
                  "| Çıkan:", "yok" if cikan is None else cikan)
        print("Sayfa hatası:", sonuc["hata_sayisi"], "| İsabet:", sonuc["isabet_sayisi"])
