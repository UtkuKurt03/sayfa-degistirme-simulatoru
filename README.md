# Sayfa Değiştirme Simülatörü

BİM361 İşletim Sistemleri dersi dönem projesi. FIFO, LRU ve Optimal sayfa değiştirme algoritmalarını aynı sayfa dizisi ve çerçeve sayılarıyla karşılaştırıyoruz.

## Görev Dağılımı

- **Utku** — FIFO, Belady anomalisi örneği ve Optimal algoritması
- **İlayda** — LRU algoritması
- **Sabina** — Proje öneri formu, ortak kod yapısı ve arayüzde birleştirme

## Çalıştırma

Projenin ana klasöründe terminali açın ve denemek istediğiniz örneğin komutunu çalıştırın.

```powershell
python "FIFOUtku/fifoalgoritmasıutku.py"
python "FIFOUtku/fifobeladyutku.py"
python "LRUİlayda/main.py"
python "OptimalUtkuİlayda/optimal.py"
```

FIFO, Belady ve LRU örnekleri Windows’ta Python 3.14.3 ile test edildi.

## Örnek Sonuçlar

Tüm örneklerde `6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2` dizisi kullanılır. Örnek dizi ChatGPT desteğiyle hazırlandı.

| Algoritma | 3 çerçevede hata | 6 çerçevede hata |
| --- | ---: | ---: |
| FIFO | 9 | 5 |
| LRU | 10 | 5 |
| Optimal | 7 | 5 |

**Belady anomalisi örneğinde** aynı dizi FIFO ile 3 ve 4 çerçevede çalıştırılır. Çerçeve sayısı 3’ten 4’e çıktığında sayfa hatası 9’dan 10’a yükselir.

**Optimal**, sayfa hatası olduğunda ve bellek doluysa bir daha kullanılmayacak sayfayı çıkarır. Tüm sayfalar tekrar kullanılacaksa bir sonraki erişimi en geç olan sayfayı seçer.

## Güncel Durum

FIFO ve LRU sınıfta sunuldu. Optimal algoritması da eklendi. Üç algoritma ve Belady anomalisi örneği terminalden ayrı ayrı çalıştırılabilir. Sonraki adım, Sabina’nın algoritmaları ortak bir arayüzde birleştirmesi.
