# Sayfa Değiştirme Simülatörü

BİM361 İşletim Sistemleri dersi dönem projesi. FIFO, LRU ve Optimal algoritmalarını aynı sayfa dizisi ve çerçeve sayısıyla karşılaştırır.

## Masaüstü Arayüzünü Çalıştırma

Python 3.10 veya üzeri ve Tkinter gerekir. `arayuz.py` ve `simulator.py` dosyaları `Arayüz` klasöründe birlikte bulunmalıdır. Projenin ana klasöründe PowerShell’i açıp şu komutu çalıştırın.

```powershell
python "Arayüz/arayuz.py"
```

Sayfa numaralarını virgül veya boşlukla ayırarak girin. Çerçeve sayısını yazın, bir algoritma veya **Tümü** seçeneğini seçin ve **Çalıştır** düğmesine basın. **Özet** sekmesinde toplam hata ve isabet sayılarını, algoritma sekmelerinde ise her adımda bellekte hangi sayfaların kaldığını ve varsa hangi sayfanın çıkarıldığını görebilirsiniz.

## Terminal Örnekleri

Aşağıdaki komutları projenin ana klasöründen çalıştırabilirsiniz.

```powershell
python "FIFOUtku/fifoalgoritmasıutku.py"
python "FIFOUtku/fifobeladyutku.py"
python "LRUİlayda/main.py"
python "OptimalUtkuİlayda/optimal.py"
```

## Algoritmalar

İstenen sayfa bellekteyse **isabet**, bellekte yoksa **sayfa hatası** oluşur. Boş çerçeve varsa yeni sayfa oraya yüklenir. Bellek doluysa çıkarılacak sayfayı algoritma belirler.

| Algoritma | Hangi sayfayı çıkarır? |
| --- | --- |
| FIFO | Belleğe ilk yüklenen sayfayı çıkarır. |
| LRU | En uzun süredir erişilmeyen sayfayı çıkarır. |
| Optimal | Bir daha kullanılmayacak sayfayı çıkarır. Bütün sayfalar tekrar kullanılacaksa bir sonraki erişimi en geç olanı seçer. |

## Örnek Sonuçlar

Örnek sayfa dizisi `6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2` toplam 12 erişim içerir.

| Algoritma | 3 çerçevede hata | 3 çerçevede isabet | 6 çerçevede hata | 6 çerçevede isabet |
| --- | ---: | ---: | ---: | ---: |
| FIFO | 9 | 3 | 5 | 7 |
| LRU | 10 | 2 | 5 | 7 |
| Optimal | 7 | 5 | 5 | 7 |

### Belady Anomalisi

FIFO, aynı dizide 3 çerçeveyle 9, 4 çerçeveyle 10 sayfa hatası verir. Çerçeve sayısı arttığı hâlde sayfa hatası sayısının da artmasına **Belady anomalisi** denir. LRU ve Optimal’de bu davranış görülmez.

## Proje Durumu

FIFO , belady ve LRU sınıfta sunuldu. Optimal örneği de terminalden çalıştırılabilir. Masaüstü arayüzü, `Arayüz/simulator.py` içindeki ortak simülasyon koduyla üç algoritmayı tek ekranda karşılaştırır. Örnek dizi ve arayüz hazırlanırken ChatGPT desteği kullanıldı.

## Görev Dağılımı

- **Utku** — FIFO, Belady anomalisi örneği ve Optimal
- **İlayda** — LRU ve Optimal
- **Sabina** — Proje öneri formu ve ortak kod yapısı , birleştirme
