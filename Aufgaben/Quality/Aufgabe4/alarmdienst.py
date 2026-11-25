"""Minimaler Alarmdienst fuer die Container-Uebung (Block V, Vorlesung 2).

Der Dienst ist absichtlich klein: Er liefert einen Gesundheitsendpunkt und
prueft, ob der Modellservice erreichbar ist.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests

MODELL_URL = os.environ.get("MODEL_BASE_URL", "http://ollama:11434/v1")
PORT = int(os.environ.get("PORT", "8000"))


def modell_erreichbar() -> bool:
    try:
        antwort = requests.get(f"{MODELL_URL}/models", timeout=2)
        return antwort.status_code == 200
    except requests.RequestException:
        return False


class AlarmHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/health":
            self._sende(200, {"status": "ok", "modell": modell_erreichbar()})
        else:
            self._sende(404, {"fehler": "unbekannter Pfad"})

    def _sende(self, code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args) -> None:
        print(f"{self.command} {self.path} -> {args[1] if len(args) > 1 else ''}", flush=True)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), AlarmHandler).serve_forever()
