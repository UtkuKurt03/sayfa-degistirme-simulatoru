# LFU (Least Frequently Used)

En az erisilen sayfayi cikarir; esitte yukleme sirasi uygulanir.

Proje klasorunde ornek komut:

```bash
python main.py -f data/ornek.txt -k 3 --algo lfu --summary
```

Bu kod, `simulator/core.py` uzerindeki ortak sayfa ve cerceve modelini kullanir.
