"""Yeni yerel web arayüzünün mevcut çekirdekle entegrasyon testleri."""
from __future__ import annotations

import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from web_app import analysis_payload, generated_payload, make_server, simulation_payload
from simulator import SimulationError


class PayloadTests(unittest.TestCase):
    def test_example_matches_existing_algorithms(self):
        result = simulation_payload({"references": "3 5 3 0 5 6 5 1 5 1 3 1 4 2 1 0 5 2 0 5", "frames": 3})
        self.assertEqual({x["name"]: x["faults"] for x in result["algorithms"]},
                         {"FIFO": 13, "LRU": 11, "OPT": 8, "CLOCK": 12, "LFU": 10, "AGING": 12})
        self.assertTrue(all(len(x["steps"]) == 20 for x in result["algorithms"]))

    def test_step_matches_core(self):
        result = simulation_payload({"references": "3 5 3 0 5 6 5 1 5 1 3 1 4 2 1 0 5 2 0 5", "frames": 3})
        self.assertEqual({x["name"]: x["steps"][7]["evicted"] for x in result["algorithms"]},
                         {"FIFO": 5, "LRU": 0, "OPT": 6, "CLOCK": 0, "LFU": 6, "AGING": 3})

    def test_belady_anomaly(self):
        data = analysis_payload({"references": "5 2 3 4 5 2 1 5 2 3 2 4 1", "min_frames": 3, "max_frames": 4})
        self.assertEqual(data["series"]["FIFO"], [9, 10])
        self.assertTrue(any(a["algorithm"] == "FIFO" for a in data["anomalies"]))
        self.assertTrue(data["optimal_lower_bound"])

    def test_invalid_input_rejected(self):
        for data in ({"references": "3 -1 2", "frames": 3}, {"references": "1 2 3", "frames": 0},
                     {"references": "1 2 3", "frames": True}, {"references": "", "frames": 3}):
            with self.subTest(data=data), self.assertRaises(SimulationError):
                simulation_payload(data)

    def test_generation_reproducible(self):
        inp = {"kind": "locality", "length": 30, "pages": 8, "seed": 361}
        self.assertEqual(generated_payload(inp), generated_payload(inp))
        self.assertEqual(len(generated_payload(inp)["references"]), 30)


class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(port=0)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=4)

    def call(self, path, payload):
        req = Request(self.base+path, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
        with urlopen(req,timeout=5) as response:
            return response.status, response.headers.get("Content-Type"), response.read()

    def test_serves_web_files(self):
        for path, keyword in (("/",b"SayfaSim"),( "/app.js",b"/api/simulate"),("/styles.css",b".panel")):
            with self.subTest(path=path), urlopen(self.base+path, timeout=5) as response:
                self.assertEqual(response.status, 200)
                self.assertIn(keyword, response.read())

    def test_post_simulate_matches_core(self):
        status, content_type, body = self.call('/api/simulate', {"references": "1 2 1 3 2", "frames": 2})
        self.assertEqual(status, 200)
        self.assertIn("application/json", content_type)
        result = json.loads(body)
        self.assertEqual(len(result["algorithms"]), 6)
        self.assertEqual(result["total"], 5)

    def test_report_is_downloadable_html(self):
        status, content_type, body = self.call('/api/report', {"references": "3 5 3 0 5 6 5", "frames": 3})
        self.assertEqual(status, 200)
        self.assertIn("text/html", content_type)
        self.assertIn(b"<!DOCTYPE html>", body)

    def test_malformed_request_is_400(self):
        req = Request(self.base+'/api/simulate',data=b'{"references":"3 -1","frames":2}',headers={'Content-Type':'application/json'})
        with self.assertRaises(HTTPError) as cm:
            urlopen(req,timeout=5)
        self.assertEqual(cm.exception.code,400)


    def test_get_health_metadata(self):
        with urlopen(self.base + "/api/health", timeout=5) as response:
            result = json.loads(response.read())
            self.assertEqual(result["status"], "ok")
            self.assertEqual(result["version"], "2.0")
            self.assertEqual(len(result["algorithms"]), 6)

    def test_static_favicon_and_security_headers(self):
        with urlopen(self.base + "/favicon.svg", timeout=5) as response:
            self.assertIn("image/svg+xml", response.headers["Content-Type"])
            self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
            self.assertIn(b"<svg", response.read())

    def test_post_content_type_is_checked(self):
        req = Request(self.base + "/api/simulate", data=b"{}", headers={"Content-Type": "text/plain"})
        with self.assertRaises(HTTPError) as cm:
            urlopen(req, timeout=5)
        self.assertEqual(cm.exception.code, 415)

    def test_invalid_json_is_400(self):
        req = Request(self.base + "/api/simulate", data=b"{not valid", headers={"Content-Type": "application/json"})
        with self.assertRaises(HTTPError) as cm:
            urlopen(req, timeout=5)
        self.assertEqual(cm.exception.code, 400)

    def test_nonwhitelisted_local_file_cannot_be_served(self):
        with self.assertRaises(HTTPError) as cm:
            urlopen(self.base + "/README.md", timeout=5)
        self.assertEqual(cm.exception.code, 404)

    def test_generate_http_is_reproducible(self):
        req = {"kind": "mixed", "length": 18, "pages": 7, "seed": 361}
        _, _, first = self.call("/api/generate", req)
        _, _, second = self.call("/api/generate", req)
        self.assertEqual(first, second)
        self.assertEqual(len(json.loads(first)["references"]), 18)

    def test_unexpected_file_404(self):
        with self.assertRaises(HTTPError) as cm:
            urlopen(self.base+'/../../README.md',timeout=5)
        self.assertEqual(cm.exception.code,404)


if __name__ == '__main__':
    unittest.main()
