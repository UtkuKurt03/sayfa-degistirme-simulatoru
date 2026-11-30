# Ortak GitHub deposuna güvenli ekleme

1. GitHub Desktop'ta **doğru ortak depoyu** seçin. **Fetch origin → Pull origin** yapın.
2. Güncel `main` üzerinden `feature/sabina-sayfa-simulatoru` adlı yeni bir branch oluşturun.
3. ZIP içindeki `Sayfa_Degistirme_Simulatoru_Sabina` klasörünü **ortak deponun kök klasörüne** kopyalayın.
4. İsterseniz `.github/workflows/sabina-page-simulator.yml` dosyasını da aynı relatif yolla ekleyin. Var olan workflow'ları değiştirmeyin.
5. GitHub Desktop **Changes** ekranında sadece yeni dosyaların eklendiğinden emin olun.
6. Commit mesajı: `BIM361: Sabina sayfa degistirme simulatoru ve arayuz`.
7. **Push origin → Create Pull Request** yapın; gerekli inceleme sonrasında birleştirin.

**Asla** `git push --force` kullanmayın. Ortak depodaki mevcut klasörleri, ana README'yi ve geçmiş commit'leri değiştirmeyin. Bu ZIP'ten oluşturulan yeni klasörde yalnızca algoritma adları ve proje adı bulunur. Ortak depoda daha önce var olan ekip klasörleri bu ZIP ile ortadan kalkmaz.

Yerel test: `cd Sayfa_Degistirme_Simulatoru_Sabina` ardından `python -m unittest discover -s tests`.
