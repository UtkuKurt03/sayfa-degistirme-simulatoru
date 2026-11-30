#!/usr/bin/env python3
"""Yerel web arayüzü: mevcut simulator/ çekirdeğine bağlı HTTP sunucusu.

Harici Python paketi gerektirmez. Sadece localhost'a bağlanır.
  python web_app.py
  python web_app.py --port 8766 --no-browser
"""
from __future__ import annotations

import argparse
import json
import webbrowser
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from simulator import SimulationError, analysis, html_report, run_all
from simulator.input_io import generate, parse_references, read_reference_file

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "Arayuz"
MAX_REFS = 500
MAX_FRAMES = 24
MAX_BODY = 100_000
FILES = {
    "/": (WEB / "index.html", "text/html; charset=utf-8"),
    "/index.html": (WEB / "index.html", "text/html; charset=utf-8"),
    "/styles.css": (WEB / "styles.css", "text/css; charset=utf-8"),
    "/app.js": (WEB / "app.js", "text/javascript; charset=utf-8"),
    "/favicon.svg": (WEB / "favicon.svg", "image/svg+xml"),
}


def valid_refs(raw: Any) -> list[int]:
    if not isinstance(raw, str):
        raise SimulationError("Sayfa referansları metin olarak girilmelidir.")
    if len(raw) > 10_000:
        raise SimulationError("Referans dizisi metni çok uzun.")
    refs = parse_references(raw, source="Web arayüzü")
    if len(refs) > MAX_REFS:
        raise SimulationError(f"Web arayüzünde en fazla {MAX_REFS} erişim kullanılabilir.")
    return refs


def valid_frames(raw: Any) -> int:
    if isinstance(raw, bool) or not isinstance(raw, int) or not (1 <= raw <= MAX_FRAMES):
        raise SimulationError(f"Çerçeve sayısı 1–{MAX_FRAMES} arasında tam sayı olmalıdır.")
    return raw


def simulation_payload(data: dict[str, Any]) -> dict[str, Any]:
    refs = valid_refs(data.get("references"))
    frames = valid_frames(data.get("frames"))
    results = run_all(refs, frames)
    opt = next(r.faults for r in results if r.short_name == "OPT")
    return {
        "references": refs,
        "frames": frames,
        "total": len(refs),
        "source": "simulator.core.run_all",
        "algorithms": [{
            "name": r.short_name,
            "full_name": r.algorithm,
            "faults": r.faults,
            "hits": r.hits,
            "hit_ratio": r.hit_ratio,
            "fault_ratio": r.fault_ratio,
            "gap_to_opt": r.faults - opt,
            "steps": [{
                "index": s.index,
                "page": s.page,
                "frames": list(s.frames),
                "hit": s.hit,
                "evicted": s.evicted,
                "loaded_into": s.loaded_into,
                "note": s.note,
            } for s in r.steps],
        } for r in results],
    }


def analysis_payload(data: dict[str, Any]) -> dict[str, Any]:
    refs = valid_refs(data.get("references"))
    lo = valid_frames(data.get("min_frames", 1))
    hi = valid_frames(data.get("max_frames", 8))
    if hi < lo or hi - lo > 19:
        raise SimulationError("Analiz aralığı geçersiz veya çok geniş (en fazla 20 değer).")
    table = analysis.frame_range(refs, lo, hi)
    anomalies = analysis.detect_belady(table, lo)
    return {
        "frame_counts": list(range(lo, hi + 1)),
        "series": table,
        "anomalies": [asdict(a) for a in anomalies],
        "optimal_lower_bound": analysis.optimal_is_lower_bound(table),
    }


def generated_payload(data: dict[str, Any]) -> dict[str, Any]:
    kind = data.get("kind", "locality")
    if kind not in ("uniform", "locality", "loop", "mixed"):
        raise SimulationError("Geçersiz iş yükü türü.")
    length, pages, seed = data.get("length", 30), data.get("pages", 8), data.get("seed", 361)
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (length, pages, seed)):
        raise SimulationError("Uzunluk, sayfa sayısı ve tohum tam sayı olmalıdır.")
    if not (1 <= length <= MAX_REFS) or not (1 <= pages <= 50) or not (0 <= seed <= 2**32 - 1):
        raise SimulationError("Uzunluk 1–500, sayfa sayısı 1–50, tohum 0–4294967295 olmalı.")
    return {"references": generate(kind, length, pages, seed), "kind": kind, "seed": seed}


def report_html(data: dict[str, Any]) -> str:
    refs = valid_refs(data.get("references"))
    frames = valid_frames(data.get("frames"))
    results = run_all(refs, frames)
    hi = max(frames, min(len(set(refs)), 10))
    table = analysis.frame_range(refs, 1, hi)
    found = analysis.detect_belady(table, 1)
    return html_report.build(results, table, 1, found, source="Web arayüzü")


class WebHandler(BaseHTTPRequestHandler):
    server_version = "SayfaSimPro/2.0"

    def _reply(self, data: bytes, code: int = 200, mime: str = "application/json; charset=utf-8") -> None:
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, obj: Any, status: int = 200) -> None:
        self._reply(json.dumps(obj, ensure_ascii=False).encode("utf-8"), status)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path == "/api/health":
            self._json({"status": "ok", "service": "sayfasim-pro", "engine": "simulator", "version": "2.0", "algorithms": ["FIFO", "LRU", "OPT", "CLOCK", "LFU", "AGING"]})
            return
        if path == "/api/examples":
            self._json({
                "example": read_reference_file(str(ROOT / "data/ornek.txt")),
                "belady": read_reference_file(str(ROOT / "data/belady.txt")),
                "max_references": MAX_REFS,
                "max_frames": MAX_FRAMES,
            })
            return
        item = FILES.get(path)
        if item:
            file, mime = item
            self._reply(file.read_bytes(), mime=mime)
        else:
            self._json({"error": "Sayfa bulunamadı."}, 404)

    def do_POST(self) -> None:
        length = self.headers.get("Content-Length", "")
        if not length.isdecimal() or not (0 < int(length) <= MAX_BODY):
            self._json({"error": "Geçersiz istek boyutu."}, 413)
            return
        if self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
            self._json({"error": "Content-Type application/json olmalıdır."}, 415)
            return
        try:
            data = json.loads(self.rfile.read(int(length)))
            if not isinstance(data, dict):
                raise SimulationError("Geçersiz JSON içeriği.")
            if self.path == "/api/simulate":
                self._json(simulation_payload(data))
            elif self.path == "/api/analyze":
                self._json(analysis_payload(data))
            elif self.path == "/api/generate":
                self._json(generated_payload(data))
            elif self.path == "/api/report":
                self._reply(report_html(data).encode("utf-8"), mime="text/html; charset=utf-8")
            else:
                self._json({"error": "API adresi bulunamadı."}, 404)
        except (SimulationError, ValueError, TypeError, UnicodeDecodeError) as exc:
            self._json({"error": str(exc)}, 400)

    def log_message(self, fmt: str, *args: Any) -> None:
        print("[Web]", self.address_string(), fmt % args)


def make_server(host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), WebHandler)


def main() -> None:
    parser = argparse.ArgumentParser(description="BİM 361 – Yerel simülatör web arayüzü")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true", help="Tarayıcıyı otomatik açma")
    args = parser.parse_args()
    if not (1 <= args.port <= 65535):
        parser.error("Port 1–65535 arasında olmalıdır.")
    try:
        with make_server(port=args.port) as server:
            url = f"http://127.0.0.1:{server.server_address[1]}/"
            print("\nBİM 361 – Sayfa Değiştirme Simülatörü")
            print("Arayüz:", url)
            print("Durdurmak için Ctrl+C. İnternet gerekmez.\n")
            if not args.no_browser:
                webbrowser.open(url)
            server.serve_forever()
    except OSError as exc:
        parser.error(f"Sunucu başlatılamadı: {exc} (8765 portu kullanılıyorsa --port 8766 deneyin)")
    except KeyboardInterrupt:
        print("\nSunucu durduruldu.")


if __name__ == "__main__":
    main()
