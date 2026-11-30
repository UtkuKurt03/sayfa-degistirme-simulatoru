# Sunum rehberi — Sabina

**Giriş:** “Bu proje, işletim sistemlerinde sayfa hatasını etkileyen FIFO, LRU, Optimal, Clock, LFU ve Aging politikalarını aynı referans dizisinde karşılaştırıyor. Her erişimde bellek içeriğini, çıkarılan sayfayı ve algoritmanın karar nedenini gösteriyor. Web arayüzü Python çekirdeğinden gelen gerçek simülasyon verilerini kullanıyor.”

**Demo akışı:** Windows başlatıcısını aç → 20 erişim / 3 çerçeve senaryosunu çalıştır → 8. adıma git → algoritma karar farklarını göster → tabloyu değerlendir → Belady örneğine geç → terminalde testleri çalıştır.

**Sık sorular:**

- *FIFO ve LRU farklı mı?* FIFO en önce yüklenen sayfayı, LRU en eski erişime sahip sayfayı çıkarır.
- *Optimal gerçek sistemde neden kullanılmaz?* Gelecekte hangi sayfanın ne zaman kullanılacağını bilmeyi gerektirir.
- *Clock'un mantığı?* Referans biti 1 olan sayfalara ikinci şans verir; 0 olan uygun kurbanı çıkarır.
- *Belady anomalisi?* Çerçeve sayısı arttığında hata sayısının da artabildiği durum.
- *Bu gerçek RAM mi?* Hayır, sayfa değiştirme politikalarını modelleyen eğitim simülasyonu.
- *Web tarafı hesaplamayı yapıyor mu?* Hayır; API gerçek Python algoritmalarını çalıştırır, JavaScript sonuçları görselleştirir.
