# Sayfa Değiştirme Simülatörü — Sabina

**BİM 361 · İşletim Sistemleri**  
**Proje sahibi / geliştirici:** Sabina Gasimova

Altı farklı sayfa değiştirme algoritmasını **aynı referans dizisi ve aynı çerçeve sayısı** ile karşılaştıran; bellek içeriğini, HIT/MISS kararını, çıkarılan sayfayı ve performans metriklerini gösteren Python + web tabanlı eğitim simülatörü.

## Proje yapısı

```text
Sayfa_Degistirme_Simulatoru_Sabina/
├── FIFO/          # FIFO uygulaması
├── LRU/           # LRU uygulaması
├── Optimal/       # Optimal uygulaması
├── Clock/         # Clock / Second Chance uygulaması
├── LFU/           # LFU uygulaması
├── Aging/         # Aging uygulaması
├── Arayuz/        # HTML, CSS ve JavaScript
├── simulator/      # Ortak veri modeli, kayıt, analiz ve raporlama
├── data/           # Örnek girdi dizileri
├── tests/          # Birim, entegrasyon ve HTTP API testleri
├── docs/           # Teknik dokümanlar ve GitHub yükleme rehberi
├── main.py         # Komut satırı uygulaması
├── web_app.py      # HTTP sunucusu ve web API
├── WEB_BASLAT_WINDOWS.bat
└── README.md
```

## Hızlı başlatma — Windows

1. Python **3.10+** kurun (PATH'e eklensin).
2. Bu proje klasörünü açın.
3. `WEB_BASLAT_WINDOWS.bat` dosyasına çift tıklayın.
4. Tarayıcı kendiliğinden açılmazsa `http://127.0.0.1:8765` adresine girin.
5. Sunucuyu kapatmak için terminalde `Ctrl+C` kullanın.

Terminalden alternatif:

```powershell
python web_app.py
```

Port kullanımda ise: `python web_app.py --port 8766`.
**Not:** HTML dosyasını tek başına çift tıklamak API olmadan hesaplamaları çalıştırmaz.

## Terminalden demo ve test

```powershell
python -m unittest discover -s tests -v
python main.py -f data/ornek.txt -k 3 --summary --no-color
python main.py -f data/ornek.txt -k 3 --step
python main.py -f data/belady.txt --range 1 6
```

### Doğrulama için örnek sonuçlar

20 erişim, 3 çerçeve (`data/ornek.txt`):

| Algoritma | Sayfa hatası | İsabet |
|---|---:|---:|
| FIFO | 13 | 7 |
| LRU | 11 | 9 |
| Optimal | 8 | 12 |
| Clock | 12 | 8 |
| LFU | 10 | 10 |
| Aging | 12 | 8 |

Belady örneği: FIFO 3 çerçevede **9**, 4 çerçevede **10** sayfa hatası oluşturur.

## Sistem nasıl çalışıyor?

1. Kullanıcı referans dizisini ve çerçeve sayısını girer.
2. `Arayuz/app.js`, `POST /api/simulate` ile `web_app.py` sunucusuna istek yapar.
3. `simulator/core.py` ortak çerçeve yönetimini yapar, altı klasördeki algoritmalar kendi sayfa çıkarma kurallarını uygular.
4. Sunucu sonuçları JSON olarak gönderir; arayüz adımları, karşılaştırmaları ve grafikleri gösterir.

## Özellikler

- Referans dizisi, hazır senaryo ve TXT dosyası ile giriş
- Altı algoritmayı aynı anda çalıştırma ve adım adım oynatıcı
- Sayfa hatası, isabet, çıkarılan sayfa ve politika karar gerekçesi
- Çerçeve aralığına göre karşılaştırma ve Belady anomalisi tespiti
- CSV, JSON ve HTML sonuç dosyaları oluşturma
- Python standart kütüphanesiyle **internetsiz yerel çalıştırma**

## Dokümantasyon

- [Sistem mimarisi](docs/MIMARI.md)
- [API açıklaması](docs/API.md)
- [Test ve kalite kontrol](docs/TESTLER.md)
- [Sunum / canlı demo](docs/SUNUM.md)
- [Ortak GitHub deposuna ekleme](docs/GITHUB_AKTARIM.md)

## Kapsam ve sınırlamalar

Bu bir **eğitim simülatörüdür**; fiziksel RAM'e müdahale etmez. Web girişinde en fazla 500 sayfa referansı ve 1–24 çerçeve bulunabilir. GitHub Pages, Python sunucusunu doğrudan çalıştırmadığı için web arayüzünün yerelde `web_app.py` ile başlatılması gerekir.

**Ortak depo uyumu:** Bu klasör ortak depoya bağımsız bir proje bölümü olarak eklenir; başka klasörlerdeki kodları değiştirmez veya içe aktarmaz. Ortak depo ana README'sini değiştirmeden kendi README'si üzerinden kurulabilir.
