"""Sayfa Değiştirme Algoritmaları Simülatörü — Tkinter arayüzü.

Çalıştırma (proje klasöründen):
    python Arayuz/arayuz.py
"""
from __future__ import annotations

import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parent))

from algoritmalar import ALGORITMALAR, belady_anomalisi, sayfa_dizisini_coz  # noqa: E402

ORNEK_DIZI = "6 7 8 9 6 7 2 6 7 8 9 2"
KLASIK_DIZI = "7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1"
BELADY_DIZI = "1 2 3 4 1 2 5 1 2 3 4 5"

RENKLER = {
    "FIFO": "#2563eb",
    "LRU": "#d97706",
    "Optimal": "#059669",
}
MISS_RENK = "#fde2e2"
HIT_RENK = "#dcfce7"
YENI_RENK = "#fca5a5"
CIKAN_RENK = "#6b7280"
KENAR = "#cbd5e1"
YAZI = "#0f172a"
SOLUK = "#64748b"


class TabloCizici(tk.Frame):
    """Bir algoritmanın adımlarını ders kitabındaki gibi tablo şeklinde çizer."""

    HUCRE_G = 42
    HUCRE_Y = 30
    SOL = 92

    def __init__(self, master: tk.Misc, ad: str) -> None:
        super().__init__(master, bg="white")
        self.ad = ad
        self.adimlar: list[dict] = []
        self.gosterilen = 0

        ust = tk.Frame(self, bg="white")
        ust.pack(fill="x", padx=10, pady=(10, 4))
        self.ozet = tk.Label(ust, text="", bg="white", fg=YAZI, font=("Segoe UI", 10, "bold"))
        self.ozet.pack(side="left")

        kontrol = tk.Frame(ust, bg="white")
        kontrol.pack(side="right")
        ttk.Button(kontrol, text="⏮ Baş", width=7, command=self.basa).pack(side="left", padx=2)
        ttk.Button(kontrol, text="◀ Geri", width=7, command=self.geri).pack(side="left", padx=2)
        ttk.Button(kontrol, text="İleri ▶", width=7, command=self.ileri).pack(side="left", padx=2)
        ttk.Button(kontrol, text="Tümü ⏭", width=8, command=self.tumu).pack(side="left", padx=2)
        self.oynat_dugme = ttk.Button(kontrol, text="▶ Oynat", width=8, command=self.oynat)
        self.oynat_dugme.pack(side="left", padx=2)
        self._oynatiliyor = False

        cerceve = tk.Frame(self, bg="white")
        cerceve.pack(fill="both", expand=True, padx=10)
        self.tuval = tk.Canvas(cerceve, bg="white", highlightthickness=0)
        kaydir_x = ttk.Scrollbar(cerceve, orient="horizontal", command=self.tuval.xview)
        kaydir_y = ttk.Scrollbar(cerceve, orient="vertical", command=self.tuval.yview)
        self.tuval.configure(xscrollcommand=kaydir_x.set, yscrollcommand=kaydir_y.set)
        self.tuval.grid(row=0, column=0, sticky="nsew")
        kaydir_y.grid(row=0, column=1, sticky="ns")
        kaydir_x.grid(row=1, column=0, sticky="ew")
        cerceve.rowconfigure(0, weight=1)
        cerceve.columnconfigure(0, weight=1)

        self.aciklama = tk.Label(self, text="", bg="white", fg=SOLUK, anchor="w", justify="left",
                                 font=("Segoe UI", 10))
        self.aciklama.pack(fill="x", padx=10, pady=(4, 10))

    # --- veri ---
    def yukle(self, adimlar: list[dict], cerceve_sayisi: int) -> None:
        self._oynatiliyor = False
        self.oynat_dugme.configure(text="▶ Oynat")
        self.adimlar = adimlar
        self.cerceve_sayisi = cerceve_sayisi
        self.gosterilen = len(adimlar)
        self.ciz()

    # --- adım kontrolü ---
    def basa(self) -> None:
        self._durdur()
        self.gosterilen = 0
        self.ciz()

    def geri(self) -> None:
        self._durdur()
        self.gosterilen = max(0, self.gosterilen - 1)
        self.ciz()

    def ileri(self) -> None:
        self._durdur()
        self.gosterilen = min(len(self.adimlar), self.gosterilen + 1)
        self.ciz()

    def tumu(self) -> None:
        self._durdur()
        self.gosterilen = len(self.adimlar)
        self.ciz()

    def oynat(self) -> None:
        if self._oynatiliyor:
            self._durdur()
            return
        if not self.adimlar:
            return
        if self.gosterilen >= len(self.adimlar):
            self.gosterilen = 0
        self._oynatiliyor = True
        self.oynat_dugme.configure(text="⏸ Durdur")
        self._oynat_adim()

    def _oynat_adim(self) -> None:
        if not self._oynatiliyor:
            return
        if self.gosterilen >= len(self.adimlar):
            self._durdur()
            return
        self.gosterilen += 1
        self.ciz()
        self.after(600, self._oynat_adim)

    def _durdur(self) -> None:
        self._oynatiliyor = False
        self.oynat_dugme.configure(text="▶ Oynat")

    # --- çizim ---
    def ciz(self) -> None:
        t = self.tuval
        t.delete("all")
        if not self.adimlar:
            return

        hg, hy, sol = self.HUCRE_G, self.HUCRE_Y, self.SOL
        n = self.cerceve_sayisi
        ust = 8
        satir_adlari = ["Adım", "Sayfa"] + [f"Çerçeve {i + 1}" for i in range(n)] + ["Sonuç", "Çıkan"]

        for r, ad in enumerate(satir_adlari):
            y = ust + r * hy
            t.create_text(sol - 10, y + hy / 2, text=ad, anchor="e", fill=SOLUK, font=("Segoe UI", 9))

        for i, adim in enumerate(self.adimlar):
            x = sol + i * hg
            gorunur = i < self.gosterilen
            simdiki = i == self.gosterilen - 1

            # başlık satırları her zaman görünür: dizinin tamamı önceden bilinir
            t.create_text(x + hg / 2, ust + hy / 2, text=str(adim["step"]), fill=SOLUK, font=("Segoe UI", 9))
            t.create_rectangle(x + 2, ust + hy + 2, x + hg - 2, ust + 2 * hy - 2,
                               fill="#e0e7ff" if simdiki else "#f1f5f9", outline="")
            t.create_text(x + hg / 2, ust + 1.5 * hy, text=str(adim["page"]), fill=YAZI,
                          font=("Segoe UI", 11, "bold"))

            if not gorunur:
                for r in range(n + 2):
                    y = ust + (r + 2) * hy
                    t.create_rectangle(x, y, x + hg, y + hy, outline=KENAR, fill="white", dash=(2, 3))
                continue

            miss = adim["result"] == "miss"
            for r, sayfa in enumerate(adim["frames"]):
                y = ust + (r + 2) * hy
                yeni = miss and sayfa == adim["page"]
                dolgu = YENI_RENK if yeni else "white"
                t.create_rectangle(x, y, x + hg, y + hy, outline=KENAR, fill=dolgu)
                t.create_text(x + hg / 2, y + hy / 2, text="" if sayfa is None else str(sayfa),
                              fill=YAZI, font=("Segoe UI", 11, "bold" if yeni else "normal"))

            y = ust + (n + 2) * hy
            t.create_rectangle(x, y, x + hg, y + hy, outline=KENAR, fill=MISS_RENK if miss else HIT_RENK)
            t.create_text(x + hg / 2, y + hy / 2, text="Hata" if miss else "İsabet",
                          fill="#b91c1c" if miss else "#15803d", font=("Segoe UI", 8, "bold"))

            y = ust + (n + 3) * hy
            cikan = adim["evicted"]
            t.create_text(x + hg / 2, y + hy / 2, text="" if cikan is None else str(cikan),
                          fill=CIKAN_RENK, font=("Segoe UI", 10, "overstrike"))

            if simdiki:
                t.create_rectangle(x, ust + hy, x + hg, ust + (n + 3) * hy, outline=RENKLER[self.ad], width=2)

        genislik = sol + len(self.adimlar) * hg + 10
        yukseklik = ust + len(satir_adlari) * hy + 10
        t.configure(scrollregion=(0, 0, genislik, yukseklik))

        g = self.gosterilen
        hata = self.adimlar[g - 1]["faults"] if g else 0
        isabet = g - hata
        oran = (isabet / g * 100) if g else 0
        self.ozet.configure(
            text=f"{self.ad}  —  {g}/{len(self.adimlar)} adım   •   Sayfa hatası: {hata}   •   "
                 f"İsabet: {isabet}   •   İsabet oranı: %{oran:.2f}",
            fg=RENKLER[self.ad],
        )
        self.aciklama.configure(text=self._adim_aciklamasi())

    def _adim_aciklamasi(self) -> str:
        g = self.gosterilen
        if g == 0:
            return "Henüz adım işlenmedi. İleri ▶ ile adım adım ilerleyebilirsiniz."
        adim = self.adimlar[g - 1]
        sayfa = adim["page"]
        if adim["result"] == "hit":
            return f"Adım {g}: Sayfa {sayfa} zaten bellekte → isabet."
        if adim["evicted"] is None:
            return f"Adım {g}: Sayfa {sayfa} bellekte yok → sayfa hatası. Boş çerçeveye yerleştirildi."
        neden = {
            "FIFO": "belleğe en önce giren sayfa",
            "LRU": "en uzun süredir kullanılmayan sayfa",
            "Optimal": "gelecekte en geç kullanılacak (ya da hiç kullanılmayacak) sayfa",
        }[self.ad]
        return (f"Adım {g}: Sayfa {sayfa} bellekte yok → sayfa hatası. "
                f"Bellek dolu; {neden} olan {adim['evicted']} çıkarıldı.")


class KarsilastirmaSekmesi(tk.Frame):
    """Seçili algoritmaların özet tablosu, hata grafiği ve Belady analizi."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, bg="white")

        self.tablo = ttk.Treeview(
            self, columns=("alg", "hata", "isabet", "oran"), show="headings", height=4
        )
        for kolon, baslik, gen in (("alg", "Algoritma", 140), ("hata", "Sayfa hatası", 120),
                                   ("isabet", "İsabet", 100), ("oran", "İsabet oranı", 120)):
            self.tablo.heading(kolon, text=baslik)
            self.tablo.column(kolon, width=gen, anchor="center")
        self.tablo.pack(fill="x", padx=10, pady=(10, 6))

        tk.Label(self, text="Çerçeve sayısına göre sayfa hatası", bg="white", fg=YAZI,
                 font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x", padx=10, pady=(6, 0))
        # Belady notu önce (alta) yerleştirilir ki grafik büyüse de kesilmesin.
        self.belady = tk.Label(self, text="", bg="white", fg=YAZI, anchor="w", justify="left",
                               font=("Segoe UI", 10), wraplength=900)
        self.belady.pack(side="bottom", fill="x", padx=10, pady=(4, 10))

        self.grafik = tk.Canvas(self, bg="white", height=220, highlightthickness=0)
        self.grafik.pack(fill="both", expand=True, padx=10)
        self.grafik.bind("<Configure>", lambda _e: self._grafik_ciz())

        self._seriler: dict[str, list[int]] = {}
        self._secili_cerceve = 0

    def yukle(self, sayfalar: list[int], cerceve_sayisi: int, secili: list[str]) -> None:
        self.tablo.delete(*self.tablo.get_children())
        self.tablo.configure(height=len(secili))
        for ad in secili:
            _, hata = ALGORITMALAR[ad](sayfalar, cerceve_sayisi)
            isabet = len(sayfalar) - hata
            self.tablo.insert("", "end", values=(ad, hata, isabet, f"%{isabet / len(sayfalar) * 100:.2f}"))

        en_fazla = max(cerceve_sayisi + 2, min(len(set(sayfalar)) + 1, 12))
        self._seriler = {
            ad: [ALGORITMALAR[ad](sayfalar, n)[1] for n in range(1, en_fazla + 1)] for ad in secili
        }
        self._secili_cerceve = cerceve_sayisi
        self._grafik_ciz()

        satirlar = []
        for ad in secili:
            durumlar = belady_anomalisi(sayfalar, ALGORITMALAR[ad], en_fazla)
            if durumlar:
                metin = ", ".join(f"{n}→{n + 1} çerçeve: {a}→{b} hata" for n, a, b in durumlar)
                satirlar.append(f"⚠ {ad}: Belady anomalisi var ({metin}).")
            else:
                satirlar.append(f"✓ {ad}: Bu dizide Belady anomalisi yok.")
        satirlar.append("Not: LRU ve Optimal yığın (stack) algoritmalarıdır; Belady anomalisi göstermezler.")
        self.belady.configure(text="\n".join(satirlar))

    def _grafik_ciz(self) -> None:
        c = self.grafik
        c.delete("all")
        if not self._seriler:
            return
        gen, yuk = c.winfo_width(), c.winfo_height()
        sol, sag, ust, alt = 50, 130, 15, 35
        en_fazla_n = len(next(iter(self._seriler.values())))
        en_fazla_h = max(max(s) for s in self._seriler.values()) or 1

        def px(n: int) -> float:
            return sol + (n - 1) / max(en_fazla_n - 1, 1) * (gen - sol - sag)

        def py(h: float) -> float:
            return yuk - alt - h / en_fazla_h * (yuk - ust - alt)

        adim_y = max(1, round(en_fazla_h / 6))
        for h in range(0, en_fazla_h + 1, adim_y):
            c.create_line(sol, py(h), gen - sag, py(h), fill="#eef2f7")
            c.create_text(sol - 8, py(h), text=str(h), anchor="e", fill=SOLUK, font=("Segoe UI", 8))
        for n in range(1, en_fazla_n + 1):
            renk = YAZI if n == self._secili_cerceve else SOLUK
            c.create_text(px(n), yuk - alt + 12, text=str(n), fill=renk,
                          font=("Segoe UI", 8, "bold" if n == self._secili_cerceve else "normal"))
        c.create_text((sol + gen - sag) / 2, yuk - 6, text="Çerçeve sayısı", fill=SOLUK, font=("Segoe UI", 9))
        if 1 <= self._secili_cerceve <= en_fazla_n:
            x = px(self._secili_cerceve)
            c.create_line(x, ust, x, yuk - alt, fill="#cbd5e1", dash=(3, 3))

        for i, (ad, seri) in enumerate(self._seriler.items()):
            renk = RENKLER[ad]
            noktalar = [(px(n + 1), py(h)) for n, h in enumerate(seri)]
            if len(noktalar) > 1:
                c.create_line(*[k for p in noktalar for k in p], fill=renk, width=2)
            for x, y in noktalar:
                c.create_oval(x - 3, y - 3, x + 3, y + 3, fill=renk, outline="white")
            ly = ust + 10 + i * 22
            c.create_line(gen - sag + 15, ly, gen - sag + 35, ly, fill=renk, width=3)
            c.create_text(gen - sag + 42, ly, text=ad, anchor="w", fill=YAZI, font=("Segoe UI", 9))


class Uygulama(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Sayfa Değiştirme Algoritmaları Simülatörü — BİM361")
        self.geometry("1100x680")
        self.minsize(820, 560)
        self.configure(bg="#f8fafc")

        stil = ttk.Style(self)
        if "vista" in stil.theme_names():
            stil.theme_use("vista")
        stil.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
        stil.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        self._giris_alani()
        self.sekmeler = ttk.Notebook(self)
        self.sekmeler.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self.tablolar: dict[str, TabloCizici] = {}
        for ad in ALGORITMALAR:
            sekme = TabloCizici(self.sekmeler, ad)
            self.tablolar[ad] = sekme
            self.sekmeler.add(sekme, text=f"  {ad}  ")
        self.karsilastirma = KarsilastirmaSekmesi(self.sekmeler)
        self.sekmeler.add(self.karsilastirma, text="  Karşılaştırma  ")

        self.bind("<Return>", lambda _e: self.simule_et())
        self.simule_et()

    def _giris_alani(self) -> None:
        kutu = tk.Frame(self, bg="#f8fafc")
        kutu.pack(fill="x", padx=12, pady=12)

        tk.Label(kutu, text="Sayfa dizisi:", bg="#f8fafc", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        self.dizi = tk.StringVar(value=ORNEK_DIZI)
        ttk.Entry(kutu, textvariable=self.dizi, width=60, font=("Segoe UI", 10)).grid(
            row=0, column=1, columnspan=4, sticky="we", padx=6)

        tk.Label(kutu, text="Çerçeve sayısı:", bg="#f8fafc", font=("Segoe UI", 10)).grid(
            row=0, column=5, sticky="w", padx=(12, 0))
        self.cerceve = tk.IntVar(value=3)
        ttk.Spinbox(kutu, from_=1, to=20, textvariable=self.cerceve, width=5).grid(row=0, column=6, padx=6)

        ttk.Button(kutu, text="Simüle et", command=self.simule_et).grid(row=0, column=7, padx=(6, 0))

        tk.Label(kutu, text="Algoritmalar:", bg="#f8fafc", font=("Segoe UI", 10)).grid(
            row=1, column=0, sticky="w", pady=(8, 0))
        self.secimler: dict[str, tk.BooleanVar] = {}
        for i, ad in enumerate(ALGORITMALAR):
            degisken = tk.BooleanVar(value=True)
            self.secimler[ad] = degisken
            ttk.Checkbutton(kutu, text=ad, variable=degisken, command=self.simule_et).grid(
                row=1, column=1 + i, sticky="w", pady=(8, 0))

        ornekler = tk.Frame(kutu, bg="#f8fafc")
        ornekler.grid(row=1, column=4, columnspan=4, sticky="e", pady=(8, 0))
        tk.Label(ornekler, text="Örnekler:", bg="#f8fafc", fg=SOLUK, font=("Segoe UI", 9)).pack(side="left")
        ttk.Button(ornekler, text="Proje dizisi",
                   command=lambda: self._ornek(ORNEK_DIZI, 3)).pack(side="left", padx=2)
        ttk.Button(ornekler, text="Klasik (20 sayfa)",
                   command=lambda: self._ornek(KLASIK_DIZI, 3)).pack(side="left", padx=2)
        ttk.Button(ornekler, text="Belady anomalisi",
                   command=lambda: self._ornek(BELADY_DIZI, 3, karsilastir=True)).pack(side="left", padx=2)

        kutu.columnconfigure(4, weight=1)

    def _ornek(self, dizi: str, cerceve: int, karsilastir: bool = False) -> None:
        self.dizi.set(dizi)
        self.cerceve.set(cerceve)
        self.simule_et()
        if karsilastir:
            self.sekmeler.select(self.karsilastirma)

    def simule_et(self) -> None:
        try:
            sayfalar = sayfa_dizisini_coz(self.dizi.get())
            try:
                cerceve_sayisi = int(self.cerceve.get())
            except (tk.TclError, ValueError):
                raise ValueError("Çerçeve sayısı bir tam sayı olmalı.") from None
            if cerceve_sayisi <= 0:
                raise ValueError("Çerçeve sayısı 1 veya daha büyük olmalı.")
        except ValueError as hata:
            messagebox.showerror("Geçersiz giriş", str(hata), parent=self)
            return

        secili = [ad for ad, d in self.secimler.items() if d.get()]
        if not secili:
            messagebox.showwarning("Algoritma seçin", "En az bir algoritma seçmelisiniz.", parent=self)
            return

        for ad, sekme in self.tablolar.items():
            durum = "normal" if ad in secili else "hidden"
            self.sekmeler.tab(sekme, state=durum)
            if ad in secili:
                adimlar, _ = ALGORITMALAR[ad](sayfalar, cerceve_sayisi)
                sekme.yukle(adimlar, cerceve_sayisi)
        self.karsilastirma.yukle(sayfalar, cerceve_sayisi, secili)

        if self.sekmeler.tab(self.sekmeler.select(), "state") == "hidden":
            self.sekmeler.select(self.tablolar[secili[0]])


def main() -> None:
    Uygulama().mainloop()


if __name__ == "__main__":
    main()
