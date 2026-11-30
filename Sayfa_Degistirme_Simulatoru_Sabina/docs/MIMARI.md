# Mimari ve modül entegrasyonu

```text
Tarayıcı (Arayuz/index.html + app.js + styles.css)
     │ POST /api/simulate, /api/analyze, /api/generate, /api/report
     ▼
web_app.py (127.0.0.1:8765, JSON HTTP)
     ▼
simulator/core.py (Step, SimulationResult, run_all, ortak HIT/MISS)
     ├── FIFO/fifo.py
     ├── LRU/lru.py
     ├── Optimal/optimal.py
     ├── Clock/clock.py
     ├── LFU/lfu.py
     └── Aging/aging.py
     ▼
simulator/analysis.py, simulator/export.py, simulator/html_report.py
     ▼
JSON, CSV, HTML rapor, bellek adımları, hata grafikleri
```

**Ayrım:** `simulator/core.py` çerçeve tablosunu, sayfa varlığını, yüklemeyi ve sonuç kaydını yönetir. Altı algoritma yalnız kendi politika durumunu ve `choose_victim` kararını sağlar. Bu nedenle aynı arayüz bütün algoritmalarla çalışır.

**Teknik ortam:** Python 3.10+, yalnız Python standart kütüphanesi; web tarafında HTML/CSS/JavaScript. Sunucu varsayılan olarak yalnız `127.0.0.1` arayüzüne bağlanır. Sanal bellek politikalarını modelleyen eğitim yazılımıdır.

**Bağımsız katkı:** Proje kendi altı politika modülünü içerir. Ortak depodaki başka algoritma klasörlerine otomatik bağlandığını iddia etmez. Başka öğrencilerin kodlarını veya Git geçmişini değiştirmez.
