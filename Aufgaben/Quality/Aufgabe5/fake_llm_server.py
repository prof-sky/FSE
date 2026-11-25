"""Lokaler Fake-Server fuer Aufgabe 5 (keine echte API noetig).

Start:
    python fake_llm_server.py
Dann den eigenen, sanierten Client gegen diese Basis-URL richten:
    http://127.0.0.1:11435/v1  (Endpunkt POST /chat/completions)

Mit FAKE_LLM_FAIL_ONCE=1 liefert der Server einmalig 429, um die
Wiederholung im Client zu ueben.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any

_PORT = int(os.environ.get("FAKE_LLM_PORT", "11435"))


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        laenge = int(self.headers.get("Content-Length", "0"))
        self.rfile.read(laenge)
        server = self.server
        if os.environ.get("FAKE_LLM_FAIL_ONCE") and not getattr(server, "schon_fehlgeschlagen", False):
            server.schon_fehlgeschlagen = True
            self.send_response(429)
            self.send_header("Retry-After", "1")
            self.end_headers()
            self.wfile.write(b"")
            return
        antwort = {
            "choices": [
                {
                    "message": {
                        "content": json.dumps({"kernaussage": "Beispiel", "punkte": ["eins", "zwei"]})
                    }
                }
            ],
            "usage": {"prompt_tokens": 5, "completion_tokens": 8, "total_tokens": 13},
        }
        body = json.dumps(antwort).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format: str, *args: Any) -> None:
        print(f"{self.command} {self.path}", flush=True)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", _PORT), Handler).serve_forever()
