# Yerel HTTP API

Sunucu: `python web_app.py` → `http://127.0.0.1:8765`.

| Yöntem | Yol | Sonuç |
|---|---|---|
| GET | `/` | Web arayüzü |
| GET | `/api/health` | Sunucu sağlık kontrolü |
| GET | `/api/examples` | Hazır referans dizileri |
| POST | `/api/simulate` | Altı algoritma ve ayrıntılı adımlar |
| POST | `/api/analyze` | Çerçeve aralığı analizi ve Belady tespiti |
| POST | `/api/generate` | Tekrarlanabilir örnek iş yükü |
| POST | `/api/report` | HTML rapor |

Örnek istek (`/api/simulate`, `application/json`):

```json
{"references":"3 5 3 0 5 6 5 1 5 1 3 1 4 2 1 0 5 2 0 5","frames":3}
```

Örnek yanıt nesnesi `references`, `frames`, `total`, `algorithms` alanlarını içerir. Her algoritma için `faults`, `hits`, `hit_ratio`, `gap_to_opt`, `steps`; her adım için `frames`, `hit`, `evicted`, `loaded_into`, `note` bulunur. Uzunluk ve veri doğrulama `web_app.py` içinde uygulanır.
