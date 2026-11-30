# Test planı ve doğrulama

Proje klasöründe:

```powershell
python -m unittest discover -s tests -v
```

Mevcut otomatik testler algoritma doğruluğunu, eşdeğer referans uygulama karşılaştırmalarını, hata ve isabet metriklerini, sınır değerleri, girdi doğrulama, Belady analizi, iz analizini ve web/API uç noktalarını denetler.

**Elle kabul testi:**

1. `WEB_BASLAT_WINDOWS.bat` açılır; `http://127.0.0.1:8765` erişilebilir.
2. `data/ornek.txt` ile 3 çerçevede 20 erişim, sayfa hataları 13/11/8/12/10/12 olarak görünür.
3. Girdi değiştirilip tekrar çalıştırıldığında JSON sonuçları ve tablolar değişir.
4. Belady girdisi için FIFO 3→4 çerçeve geçişinde 9→10 hatayı gösterir.
5. Geçersiz negatif girdi ve çerçeve sınırı doğru biçimde reddedilir.
6. CSV, JSON, HTML dışa aktarma dosyaları oluşur.

Testlerin geçmesi hedef bilgisayarda çalıştırma gereğini ortadan kaldırmaz. Özellikle Windows'ta Python PATH ve port kontrolü yapılmalıdır.
