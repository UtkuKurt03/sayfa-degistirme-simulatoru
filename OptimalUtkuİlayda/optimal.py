def cikarilacak_sayfa(bellek, kalan_sayfalar):
    for sayfa in bellek:
        if sayfa not in kalan_sayfalar:
            return sayfa
    return max(bellek, key=kalan_sayfalar.index)


def optimal(sayfalar, cerceve_sayisi):
    if cerceve_sayisi < 1:
        raise ValueError("Çerçeve sayısı en az 1 olmalı.")

    bellek = []
    adimlar = []
    hata_sayisi = 0

    for sira in range(len(sayfalar)):
        sayfa = sayfalar[sira]
        isabet = sayfa in bellek
        cikan_sayfa = None

        if not isabet:
            hata_sayisi += 1
            if len(bellek) == cerceve_sayisi:
                cikan_sayfa = cikarilacak_sayfa(bellek, sayfalar[sira + 1:])
                bellek.remove(cikan_sayfa)
            bellek.append(sayfa)

        adimlar.append({
            "sayfa": sayfa, "isabet": isabet,
            "cikan_sayfa": cikan_sayfa, "bellek": bellek.copy(),
        })

    isabet_sayisi = len(sayfalar) - hata_sayisi
    return {"adimlar": adimlar, "hata_sayisi": hata_sayisi, "isabet_sayisi": isabet_sayisi}


if __name__ == "__main__":
    sayfalar = [6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2]
    for cerceve in (3, 6):
        sonuc = optimal(sayfalar, cerceve)
        print(f"\n{cerceve} çerçeve")
        for adim in sonuc["adimlar"]:
            durum = "İsabet" if adim["isabet"] else "Sayfa hatası"
            cikan = adim["cikan_sayfa"]
            print(adim["sayfa"], durum, "| Bellek:", adim["bellek"],
                  "| Çıkan:", "yok" if cikan is None else cikan)
        print("Sayfa hatası:", sonuc["hata_sayisi"], "| İsabet:", sonuc["isabet_sayisi"])
