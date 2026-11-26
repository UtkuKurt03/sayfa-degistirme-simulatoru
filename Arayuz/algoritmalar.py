"""Arayüzün kullandığı ortak algoritma katmanı.

LRU (LRUİlayda/main.py) ve Optimal (Optimal/optimal.py) kendi dosyalarından yüklenir.
FIFO dosyaları (FIFOUtku/) betik olarak yazıldığı için içe aktarılınca hemen çalışır;
bu yüzden FIFO, aynı mantıkla burada fonksiyon olarak yazılmıştır.

Tüm algoritmalar aynı biçimde sonuç döndürür:
    (adımlar, toplam_sayfa_hatası)
Her adım: {"step", "page", "frames", "result" ("hit"/"miss"), "evicted", "faults"}
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Callable, Sequence

PROJE_KOKU = Path(__file__).resolve().parent.parent

Step = dict[str, object]
Simulator = Callable[[Sequence[int], int], tuple[list[Step], int]]


def _modul_yukle(ad: str, yol: Path):
    spec = importlib.util.spec_from_file_location(ad, yol)
    if spec is None or spec.loader is None:
        raise ImportError(f"{yol} yüklenemedi")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def simulate_fifo(pages: Sequence[int], frame_count: int) -> tuple[list[Step], int]:
    """FIFO: bellek doluyken belleğe en önce giren sayfa çıkarılır."""
    if frame_count <= 0:
        raise ValueError("Çerçeve sayısı 1 veya daha büyük olmalı.")
    if not pages:
        raise ValueError("Sayfa dizisi boş olamaz.")

    frames: list[int | None] = [None] * frame_count
    queue: list[int] = []  # belleğe giriş sırası
    page_faults = 0
    steps: list[Step] = []

    for time, page in enumerate(pages):
        evicted: int | None = None
        if page in frames:
            result = "hit"
        else:
            result = "miss"
            page_faults += 1
            if None in frames:
                frames[frames.index(None)] = page
            else:
                evicted = queue.pop(0)
                frames[frames.index(evicted)] = page
            queue.append(page)

        steps.append({
            "step": time + 1,
            "page": page,
            "frames": frames.copy(),
            "result": result,
            "evicted": evicted,
            "faults": page_faults,
        })

    return steps, page_faults


_lru = _modul_yukle("lru_ilayda", PROJE_KOKU / "LRUİlayda" / "main.py")
_optimal = _modul_yukle("optimal", PROJE_KOKU / "Optimal" / "optimal.py")

ALGORITMALAR: dict[str, Simulator] = {
    "FIFO": simulate_fifo,
    "LRU": _lru.simulate_lru,
    "Optimal": _optimal.simulate_optimal,
}


def sayfa_dizisini_coz(metin: str) -> list[int]:
    """'6, 7 8' gibi virgül/boşlukla ayrılmış metni tam sayı listesine çevirir."""
    parcalar = metin.replace(",", " ").split()
    if not parcalar:
        raise ValueError("Sayfa dizisi boş olamaz.")
    try:
        sayfalar = [int(p) for p in parcalar]
    except ValueError:
        raise ValueError("Sayfa dizisi yalnızca tam sayılardan oluşmalı.") from None
    if any(s < 0 for s in sayfalar):
        raise ValueError("Sayfa numaraları negatif olamaz.")
    return sayfalar


def belady_anomalisi(pages: Sequence[int], simulator: Simulator, en_fazla: int) -> list[tuple[int, int, int]]:
    """Çerçeve sayısı artınca hatanın da arttığı (n, hata(n), hata(n+1)) durumlarını döndürür."""
    hatalar = [simulator(pages, n)[1] for n in range(1, en_fazla + 1)]
    return [
        (n, hatalar[n - 1], hatalar[n])
        for n in range(1, en_fazla)
        if hatalar[n] > hatalar[n - 1]
    ]
