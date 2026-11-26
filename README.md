# Sayfa Değiştirme Simülatörü

BİM361 İşletim Sistemleri dersi dönem projesi.

FIFO, LRU ve Optimal sayfa değiştirme algoritmalarını karşılaştırmayı planlıyoruz.

## Görev Dağılımı

- Sabina: Ortak kod yapısı, proje öneri formu ve birleştirme.
- Utku: FIFO algoritması.
- İlayda: LRU algoritması.
- İlayda: Optimal algoritması ve grafik arayüz (İlayza gruptan ayrıldığı için Optimal kısmını İlayda üstlendi).

FIFO, Belady ve LRU örnekleri Windows’ta Python 3.14.3 ile test edilmiştir.
Optimal ve arayüz Windows’ta Python 3.12.10 ile test edilmiştir.
Algoritmalar terminalden ayrı ayrı çalışır; üçü birlikte grafik arayüzden de çalıştırılabilir.

## Normal FIFO Örneği 
Önce proje klasörü açılıp sağ tıklayıp terminal açılacak . 
python --version yazarak 3.10 ve üzeri olduğu kontrol edilecek ardından python "FIFOUtku/fifoalgoritmasıutku.py" yazılacak.
Bu demoda kullanılan "6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2" sayfa dizisi 3 ve 6 çerçeveyle çalıştırılır. (Bu örnekteki sayıları ChatGPT ile aldım.)

## BeladyAnomalisi içeren FIFO Örneği
Önce proje klasörü açılıp sağ tıklayıp terminal açılacak . 
python --version yazarak 3.10 ve üzeri olduğu kontrol edilecek ardından python "FIFOUtku/fifobeladyutku.py" yazılacak.
"6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2" sayfa dizisinde FIFO, 3 çerçeveyle 9, 4 çerçeveyle 10 sayfa hatası verir. Bu örnekte çerçeve sayısı arttığında sayfa hatası da artar. (Bu örnekteki sayıları ChatGPT ile aldım.)

## LRU Örneği
Önce proje klasörü açılıp sağ tıklayıp terminal açılacak .
python --version yazarak 3.10 ve üzeri olduğu kontrol edilecek ardından python "LRUİlayda/main.py" yazılacak.
Aynı diziyle 3 çerçevede 10 sayfa hatası oluşur. FIFO ve LRU örnekleri şu anda ayrı ayrı çalışır.

## Optimal Örneği
Önce proje klasörü açılıp sağ tıklayıp terminal açılacak.
python --version yazarak 3.10 ve üzeri olduğu kontrol edilecek ardından python "Optimal/optimal.py" yazılacak.
Optimal algoritma, bellek doluyken gelecekte en geç kullanılacak (ya da hiç kullanılmayacak) sayfayı çıkarır.
Aynı diziyle 3 çerçevede 7, 6 çerçevede 5 sayfa hatası oluşur.
Farklı bir dizi için: python "Optimal/optimal.py" --pages "7 0 1 2 0 3 0 4" --frames 3 4

## Grafik Arayüz
Önce proje klasörü açılıp sağ tıklayıp terminal açılacak.
python "Arayuz/arayuz.py" yazılacak. (Tkinter Python ile birlikte gelir, ek kurulum gerekmez.)

Arayüzde:
- Sayfa dizisi ve çerçeve sayısı girilip "Simüle et" (ya da Enter) ile çalıştırılır.
- FIFO, LRU ve Optimal için ayrı sekmelerde adım adım tablo gösterilir: sayfa hatası kırmızı, isabet yeşil, yeni yerleşen sayfa vurgulu, çıkarılan sayfa üstü çizili.
- "İleri / Geri / Oynat" düğmeleriyle algoritma adım adım izlenebilir; alt satırda her adımın açıklaması yazar.
- "Karşılaştırma" sekmesinde üç algoritmanın sayfa hatası/isabet tablosu, çerçeve sayısına göre sayfa hatası grafiği ve Belady anomalisi kontrolü bulunur.
- "Proje dizisi", "Klasik (20 sayfa)" ve "Belady anomalisi" düğmeleri hazır örnekleri yükler.

LRU ve Optimal, arayüzde kendi dosyalarından (LRUİlayda/main.py, Optimal/optimal.py) çağrılır. FIFO dosyaları betik olarak yazıldığı için FIFO, aynı mantıkla Arayuz/algoritmalar.py içinde fonksiyon olarak yazılmıştır.

## Güncel Durum
FIFO, Belady anomalisi örneği, LRU ve Optimal algoritmaları terminalden bağımsız olarak çalışmaktadır; grafik arayüz üçünü birlikte karşılaştırır.

| Algoritma | 3 çerçeve | 4 çerçeve | 6 çerçeve |
|---|---:|---:|---:|
| FIFO | 9 | 10 | 5 |
| LRU | 10 | 8 | 5 |
| Optimal | 7 | 6 | 5 |

(Dizi: 6 7 8 9 6 7 2 6 7 8 9 2, değerler sayfa hatası sayısıdır.) FIFO'da 3'ten 4 çerçeveye geçince sayfa hatası 9'dan 10'a çıkar (Belady anomalisi); LRU ve Optimal'da böyle bir artış olmaz.

> Not: Optimal algoritması ve grafik arayüz hazırlanırken Claude'dan (yapay zekâ) destek alınmıştır.
