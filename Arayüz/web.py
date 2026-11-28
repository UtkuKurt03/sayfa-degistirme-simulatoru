import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from simulator import ALGORITHMS, simulate


def sonuclari_hazirla(sorgu):
    dizi = sorgu.get("sayfalar", [""])[0]
    algoritma = sorgu.get("algoritma", ["hepsi"])[0]
    try:
        sayfalar = [int(sayfa) for sayfa in dizi.replace(",", " ").split()]
        cerceve = int(sorgu.get("cerceve", [""])[0])
    except ValueError:
        raise ValueError("Sayfa numaralarını ve çerçeve sayısını tam sayı olarak girin.") from None

    if not 1 <= len(sayfalar) <= 200 or any(sayfa < 0 or sayfa > 999999 for sayfa in sayfalar):
        raise ValueError("0 ile 999999 arasında en fazla 200 sayfa numarası girin.")
    if not 1 <= cerceve <= 30:
        raise ValueError("Çerçeve sayısı 1 ile 30 arasında olmalı.")

    if algoritma == "belady":
        secimler = [("fifo", 3), ("fifo", 4)]
    elif algoritma == "hepsi":
        secimler = [(ad, cerceve) for ad in ALGORITHMS]
    elif algoritma in ALGORITHMS:
        secimler = [(algoritma, cerceve)]
    else:
        raise ValueError("Bir algoritma seçin.")

    sonuclar = []
    for ad, kapasite in secimler:
        adimlar = list(simulate(ad, kapasite, sayfalar))
        isabet = sum(adim.hit for adim in adimlar)
        sonuclar.append({"ad": ad, "cerceve": kapasite, "isabet": isabet,
                          "hata": len(adimlar) - isabet, "adimlar": [asdict(adim) for adim in adimlar]})
    return sonuclar


class WebArayuzu(BaseHTTPRequestHandler):
    def do_GET(self):
        adres = urlsplit(self.path)
        if adres.path == "/":
            sayfa = Path(__file__).with_name("web.html").read_bytes()
            self.yanitla(200, "text/html", sayfa)
        elif adres.path == "/api/simulasyon":
            try:
                sonuc = sonuclari_hazirla(parse_qs(adres.query))
            except ValueError as hata:
                self.yanitla(400, "application/json", json.dumps({"hata": str(hata)}).encode())
            else:
                self.yanitla(200, "application/json", json.dumps(sonuc).encode())
        else:
            self.send_error(404)

    def yanitla(self, durum, tur, veri):
        self.send_response(durum)
        self.send_header("Content-Type", f"{tur}; charset=utf-8")
        self.send_header("Content-Length", str(len(veri)))
        self.end_headers()
        self.wfile.write(veri)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), WebArayuzu) as sunucu:
        print(f"Arayüzü tarayıcıda açın: http://127.0.0.1:{sunucu.server_port}", flush=True)
        try:
            sunucu.serve_forever()
        except KeyboardInterrupt:
            pass
