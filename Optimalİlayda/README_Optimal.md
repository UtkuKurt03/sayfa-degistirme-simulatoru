# Sayfa Değiştirme Algoritmaları: Optimal

Bu depo, FIFO, LRU ve Optimal algoritmalarını aynı sayfa dizisi ve çerçeve sayısı üzerinde karşılaştırmayı amaçlayan terminal tabanlı bir Python uygulamasıdır. Bu dosya, İlayda'nın geliştirdiği **Optimal (OPT)** bölümüdür. (Bu bölüm başlangıçta İlayza'ya aitti; İlayza gruptan ayrıldığı için İlayda üstlendi.)

## Proje kapsamı

- Python 3.10 veya üzeri gerekir.
- Girdiler sayfa referans dizisi ve bellek çerçevesi sayısıdır.
- Her erişimde çerçeveler, `hit`/`miss` sonucu, çıkarılan sayfa ve o ana kadarki toplam miss gösterilir.
- Çalışma sonunda toplam erişim, miss, hit ve hit oranı gösterilir.
- Varsayılan olarak örnek dizi hem 3 hem 6 çerçeveyle art arda çalıştırılır.

## Algoritma

Optimal, bellek doluyken **gelecekte en geç kullanılacak** sayfayı çıkarır. Bellekteki bir sayfa bir daha hiç kullanılmayacaksa önce o çıkarılır; birden fazla böyle sayfa varsa çerçeve sırasında en soldaki seçilir.

Optimal, en az sayfa hatasını veren algoritmadır; ama gelecekteki erişimleri bilmeyi gerektirdiği için gerçek bir işletim sisteminde uygulanamaz. FIFO ve LRU'nun ne kadar iyi çalıştığını ölçmek için karşılaştırma ölçütü olarak kullanılır.

## Çalıştırma

Önce terminali açıp Python sürümünü kontrol edin:

```bash
python --version
```

Ana proje klasörüne girin ve terminale şu kodu yazın:

```bash
python "Optimalİlayda/optimal.py"
```

Farklı bir dizi ve çerçeve sayısıyla:

```bash
python "Optimalİlayda/optimal.py" --pages "7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1" --frames 3 4
```

## Örnek çıktı: 3 çerçeve

```text
Sayfa dizisi: 6 7 8 9 6 7 2 6 7 8 9 2
Çerçeve sayısı: 3

Adım  Sayfa   Çerçeveler            Sonuç     Çıkarılan   Toplam miss
--------------------------------------------------------------------------------
1     6       [6, -, -]             miss      -           1
2     7       [6, 7, -]             miss      -           2
3     8       [6, 7, 8]             miss      -           3
4     9       [6, 7, 9]             miss      8           4
5     6       [6, 7, 9]             hit       -           4
6     7       [6, 7, 9]             hit       -           4
7     2       [6, 7, 2]             miss      9           5
8     6       [6, 7, 2]             hit       -           5
9     7       [6, 7, 2]             hit       -           5
10    8       [8, 7, 2]             miss      6           6
11    9       [9, 7, 2]             miss      8           7
12    2       [9, 7, 2]             hit       -           7

Toplam erişim: 12
Toplam sayfa hatası (miss): 7
Toplam isabet (hit): 5
İsabet oranı: %41.67
```

## Örnek çıktı: 6 çerçeve

```text
Sayfa dizisi: 6 7 8 9 6 7 2 6 7 8 9 2
Çerçeve sayısı: 6

Adım  Sayfa   Çerçeveler            Sonuç     Çıkarılan   Toplam miss
--------------------------------------------------------------------------------
1     6       [6, -, -, -, -, -]    miss      -           1
2     7       [6, 7, -, -, -, -]    miss      -           2
3     8       [6, 7, 8, -, -, -]    miss      -           3
4     9       [6, 7, 8, 9, -, -]    miss      -           4
5     6       [6, 7, 8, 9, -, -]    hit       -           4
6     7       [6, 7, 8, 9, -, -]    hit       -           4
7     2       [6, 7, 8, 9, 2, -]    miss      -           5
8     6       [6, 7, 8, 9, 2, -]    hit       -           5
9     7       [6, 7, 8, 9, 2, -]    hit       -           5
10    8       [6, 7, 8, 9, 2, -]    hit       -           5
11    9       [6, 7, 8, 9, 2, -]    hit       -           5
12    2       [6, 7, 8, 9, 2, -]    hit       -           5

Toplam erişim: 12
Toplam sayfa hatası (miss): 5
Toplam isabet (hit): 7
İsabet oranı: %58.33
```

## Test sonuçlarının özeti

| Çerçeve sayısı | Toplam erişim | Sayfa hatası (miss) | İsabet (hit) | İsabet oranı |
|---:|---:|---:|---:|---:|
| 3 | 12 | 7 | 5 | %41,67 |
| 6 | 12 | 5 | 7 | %58,33 |

Ek kontrol olarak ders kitaplarındaki klasik `7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1` dizisi 3 çerçeveyle çalıştırıldığında 9 sayfa hatası verir; bu, kaynaklardaki sonuçla aynıdır.

Çerçeveler soldan sağa fiziksel çerçeve sırasıyla gösterilir.

> Not: Optimal kodu ve README hazırlanırken Claude'dan (yapay zekâ) destek alınmıştır.
