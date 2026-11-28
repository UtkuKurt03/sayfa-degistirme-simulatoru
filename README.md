# Sayfa Değiştirme Simülatörü

BİM361 İşletim Sistemleri dersi dönem projesi. FIFO, LRU ve Optimal sayfa değiştirme algoritmalarını aynı sayfa dizisi ve çerçeve sayısıyla karşılaştırır. Her erişimde isabet veya sayfa hatası oluştuğunu, bellekteki sayfaları ve varsa çıkarılan sayfayı gösterir.

## Tarayıcı arayüzünü çalıştırma

Python 3.10 veya üzeri önerilir. Arayüz Windows’ta Python 3.14.3 ile çalıştırılmıştır.

Ana proje klasöründe PowerShell’i açın ve şu komutu çalıştırın.

```powershell
python ".\Arayüz\web.py"
```

PowerShell’de **Arayüzü tarayıcıda açın** yazısının ardından çıkan adresi tarayıcınıza yapıştırın. Port numarası her başlatmada değişebilir.

Arayüzü kullanırken PowerShell’i açık bırakın. Kapatmak için `Ctrl+C` tuşlarına basın. İnternet bağlantısı veya ek Python paketi gerekmez.

## Arayüzü kullanma

1. Sayfa numaralarını virgül veya boşlukla ayırarak girin ve çerçeve sayısını belirleyin.
2. Bir algoritma seçin veya **Tümü** seçeneğiyle üç algoritmayı karşılaştırın.
3. **Çalıştır** düğmesine basın. Sonuç kartlarında hata ve isabet sayılarını, erişim tablosunda belleğin adım adım nasıl değiştiğini görebilirsiniz.
4. **Belady örneği** düğmesine basarak FIFO’nun 3 ve 4 çerçevedeki sonuçlarını karşılaştırabilirsiniz.

## Algoritmalar

| Algoritma | Bellek doluyken sayfa hatası oluşursa |
| --- | --- |
| FIFO | Belleğe ilk yüklenen sayfayı çıkarır. |
| LRU | En uzun süredir kullanılmayan sayfayı çıkarır. |
| Optimal | Bir daha kullanılmayacak sayfayı çıkarır. Tüm sayfalar tekrar kullanılacaksa bir sonraki erişimi en geç olanı seçer. |

## Örnek sonuçlar

Örnek sayfa dizisi `6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2` toplam 12 erişim içerir.

| Algoritma | 3 çerçevede hata | 3 çerçevede isabet | 6 çerçevede hata | 6 çerçevede isabet |
| --- | ---: | ---: | ---: | ---: |
| FIFO | 9 | 3 | 5 | 7 |
| LRU | 10 | 2 | 5 | 7 |
| Optimal | 7 | 5 | 5 | 7 |

### Belady anomalisi

FIFO’da aynı dizi 3 çerçevede 9, 4 çerçevede 10 sayfa hatası verir. Çerçeve sayısı arttığı hâlde sayfa hatası sayısının da artmasına **Belady anomalisi** denir. LRU ve Optimal bu davranışı göstermez.

## Güncel durum

FIFO, LRU ve Optimal ortak tarayıcı arayüzünde çalışır. Üç algoritmanın bağımsız terminal örnekleri de depoda yer alır. Örnek dizi ve arayüz hazırlanırken ChatGPT desteği kullanılmıştır.

## Görev dağılımı

- **Utku** — FIFO, Belady anomalisi örneği ve Optimal algoritması
- **İlayda** — LRU ve Optimal algoritması
- **Sabina** — Proje öneri formu ve ortak kod yapısı ve birleştirme
