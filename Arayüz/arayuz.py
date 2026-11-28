import tkinter as tk
from tkinter import font, ttk

from simulator import simulate


ALGORITMALAR = {"FIFO": "fifo", "LRU": "lru", "Optimal": "optimal"}
ORNEK_DIZI = "6, 7, 8, 9, 6, 7, 2, 6, 7, 8, 9, 2"
ZEMIN = "#eef2f7"
BEYAZ = "#ffffff"
LACIVERT = "#14243e"
SOLUK = "#4c5e76"
MAVI = "#2056c8"
VURGULAR = {"FIFO": "#2056c8", "LRU": "#8a3b29", "Optimal": "#08685b"}


def girdileri_oku(dizi, cerceve):
    try:
        sayfalar = [int(sayfa) for sayfa in dizi.replace(",", " ").split()]
    except ValueError:
        raise ValueError("Sayfa numaralarını virgül veya boşlukla ayırın.") from None
    if not sayfalar or any(sayfa < 0 for sayfa in sayfalar):
        raise ValueError("En az bir sayfa numarası girin. Numaralar 0 veya daha büyük olmalı.")

    try:
        cerceve_sayisi = int(cerceve)
    except ValueError:
        raise ValueError("Çerçeve sayısı pozitif tam sayı olmalı.") from None
    if cerceve_sayisi < 1:
        raise ValueError("Çerçeve sayısı pozitif tam sayı olmalı.")
    return sayfalar, cerceve_sayisi


def gorunumu_ayarla(pencere):
    aile = "Segoe UI" if "Segoe UI" in font.families(pencere) else "DejaVu Sans"
    font.nametofont("TkDefaultFont").configure(family=aile, size=10)
    font.nametofont("TkTextFont").configure(family=aile, size=11)
    stil = ttk.Style(pencere)
    stil.theme_use("clam")
    stil.configure(".", background=BEYAZ, foreground=LACIVERT)
    stil.configure("Zemin.TFrame", background=ZEMIN)
    stil.configure("Durum.TLabel", background=ZEMIN, foreground="#a32121")
    stil.configure("TEntry", padding=7)
    stil.configure("TCombobox", padding=6)
    stil.configure("Vurgu.TButton", background=MAVI, foreground=BEYAZ,
                   borderwidth=0, padding=(16, 8))
    stil.map("Vurgu.TButton", background=[("pressed", "#133d9b"), ("active", "#1949b2")])
    stil.configure("TNotebook", background=ZEMIN, borderwidth=0)
    stil.configure("TNotebook.Tab", background="#e0e8f3", padding=(15, 8))
    stil.map("TNotebook.Tab", background=[("selected", BEYAZ)],
             foreground=[("selected", MAVI)])
    stil.configure("Treeview", rowheight=30, borderwidth=0)
    stil.configure("Treeview.Heading", background="#e8eef8", padding=8,
                   font=(aile, 10, "bold"))
    stil.map("Treeview", background=[("selected", MAVI)],
             foreground=[("selected", BEYAZ)])
    return aile


def sonuc_karti(alan, ad, hata, isabet, aile):
    renk = VURGULAR[ad]
    kart = tk.Frame(alan, bg="#f5f8fd", highlightbackground="#dbe4f0", highlightthickness=1)
    tk.Frame(kart, bg=renk, height=4).pack(fill="x")
    icerik = tk.Frame(kart, bg="#f5f8fd", padx=16, pady=14)
    icerik.pack(fill="both", expand=True)
    tk.Label(icerik, text=ad, font=(aile, 12, "bold"),
             fg=renk, bg="#f5f8fd").pack(anchor="w")
    tk.Label(icerik, text=str(hata), font=(aile, 30, "bold"),
             fg=LACIVERT, bg="#f5f8fd").pack(anchor="w")
    tk.Label(icerik, text=f"Sayfa hatası   ·   {isabet} isabet",
             fg=SOLUK, bg="#f5f8fd").pack(anchor="w")
    return kart


def ana_pencere():
    pencere = tk.Tk()
    pencere.title("Sayfa Değiştirme Simülatörü")
    pencere.geometry("920x650")
    pencere.minsize(720, 530)
    aile = gorunumu_ayarla(pencere)

    ust = tk.Frame(pencere, bg=LACIVERT, padx=24, pady=18)
    ust.pack(fill="x")
    tk.Label(ust, text="Sayfa Değiştirme Simülatörü",
             font=(aile, 22, "bold"), fg=BEYAZ, bg=LACIVERT).pack(anchor="w")
    tk.Label(ust, text="BİM361 İşletim Sistemleri", fg="#bfd2ee",
             bg=LACIVERT).pack(anchor="w", pady=(4, 0))

    alan = ttk.Frame(pencere, style="Zemin.TFrame", padding=(20, 16))
    alan.pack(fill="both", expand=True)
    alan.columnconfigure(0, weight=1)
    alan.rowconfigure(2, weight=1)

    girdi = ttk.Frame(alan, padding=14)
    girdi.grid(row=0, column=0, sticky="ew")
    girdi.columnconfigure(0, weight=1)
    ttk.Label(girdi, text="Sayfa dizisi").grid(row=0, column=0, sticky="w", pady=(0, 4))
    dizi = tk.StringVar(value=ORNEK_DIZI)
    ttk.Entry(girdi, textvariable=dizi).grid(row=1, column=0, sticky="ew")

    secimler = ttk.Frame(girdi)
    secimler.grid(row=2, column=0, sticky="ew", pady=(12, 0))
    ttk.Label(secimler, text="Çerçeve sayısı").pack(side="left")
    cerceve = tk.StringVar(value="3")
    ttk.Entry(secimler, textvariable=cerceve, width=7).pack(side="left", padx=(6, 16))
    ttk.Label(secimler, text="Algoritma").pack(side="left")
    secim = tk.StringVar(value="Tümü")
    ttk.Combobox(secimler, textvariable=secim, values=("Tümü", *ALGORITMALAR),
                 state="readonly", width=10).pack(side="left", padx=6)

    durum = tk.StringVar()
    ttk.Label(alan, textvariable=durum, style="Durum.TLabel").grid(
        row=1, column=0, sticky="w", pady=4)
    sonuclar = ttk.Notebook(alan)
    sonuclar.grid(row=2, column=0, sticky="nsew")

    def calistir():
        try:
            sayfalar, cerceve_sayisi = girdileri_oku(dizi.get(), cerceve.get())
        except ValueError as hata:
            durum.set(str(hata))
            return

        durum.set("")
        for sekme in sonuclar.tabs():
            sonuclar.nametowidget(sekme).destroy()

        algoritmalar = tuple(ALGORITMALAR) if secim.get() == "Tümü" else (secim.get(),)
        ozet = ttk.Frame(sonuclar, padding=16)
        sonuclar.add(ozet, text="Özet")
        ttk.Label(ozet, text=f"{cerceve_sayisi} çerçeve   ·   {len(sayfalar)} sayfa erişimi",
                  foreground=SOLUK).grid(row=0, column=0, columnspan=len(algoritmalar),
                                         sticky="w", pady=(0, 12))

        for sutun, ad in enumerate(algoritmalar):
            adimlar = list(simulate(ALGORITMALAR[ad], cerceve_sayisi, sayfalar))
            isabet = sum(adim.hit for adim in adimlar)
            ozet.columnconfigure(sutun, weight=1, uniform="kart")
            kart = sonuc_karti(ozet, ad, len(adimlar) - isabet, isabet, aile)
            kart.grid(row=1, column=sutun, sticky="ew", padx=5)

            ayrinti = ttk.Frame(sonuclar, padding=12)
            sonuclar.add(ayrinti, text=ad)
            adim_tablosu = tablo(
                ayrinti, ("Adım", "Sayfa", "Sonuç", "Çıkan sayfa", "Bellek"),
                (55, 65, 120, 100, 340),
            )
            for adim in adimlar:
                adim_tablosu.insert("", "end", tags=("isabet" if adim.hit else "hata",), values=(
                    adim.number, adim.page, "İsabet" if adim.hit else "Sayfa hatası",
                    "—" if adim.evicted is None else adim.evicted,
                    ", ".join(map(str, adim.memory)),
                ))

    ttk.Button(secimler, text="Çalıştır", style="Vurgu.TButton",
               command=calistir).pack(side="right")
    pencere.bind("<Return>", lambda olay: calistir())
    calistir()
    pencere.mainloop()


def tablo(alan, basliklar, genislikler):
    alan.columnconfigure(0, weight=1)
    alan.rowconfigure(0, weight=1)
    satirlar = ttk.Treeview(alan, columns=basliklar, show="headings")
    satirlar.tag_configure("isabet", background="#e7f5ee", foreground="#15563d")
    satirlar.tag_configure("hata", background="#fff1ec", foreground="#842e25")
    for baslik, genislik in zip(basliklar, genislikler):
        satirlar.heading(baslik, text=baslik)
        satirlar.column(baslik, width=genislik, anchor="center",
                        stretch=baslik == basliklar[-1])
    dikey = ttk.Scrollbar(alan, orient="vertical", command=satirlar.yview)
    yatay = ttk.Scrollbar(alan, orient="horizontal", command=satirlar.xview)
    satirlar.configure(yscrollcommand=dikey.set, xscrollcommand=yatay.set)
    satirlar.grid(row=0, column=0, sticky="nsew")
    dikey.grid(row=0, column=1, sticky="ns")
    yatay.grid(row=1, column=0, sticky="ew")
    return satirlar


if __name__ == "__main__":
    ana_pencere()
