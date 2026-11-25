"""Mock-Server fuer die Resilienz-Uebung (Block IV, Vorlesung 2).

Der Server simuliert einen externen Dienst mit Latenz und Fehlern.
Er verwendet ausschliesslich die Python-Standardbibliothek.

Start als eigenes Programm:   python mock_server.py [port]
Start im Client:              from mock_server import starte_server

Endpunkte:
  GET  /alarme      Fehlerprogramm: zweimal 503, dann 429 mit Retry-After,
                    danach 200 mit der Alarm-Liste
  POST /ereignisse  nimmt ein Ereignis an und antwortet mit 201
  POST /__reset     setzt den Anfragezaehler zurueck
"""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LATENZ = 0.20
ALARME = [
    {"kamera": 2, "score": 0.97, "zeit": "2026-09-15T10:00:00"},
    {"kamera": 5, "score": 0.99, "zeit": "2026-09-15T10:04:00"},
    {"kamera": 7, "score": 0.93, "zeit": "2026-09-15T10:09:00"},
]

FEHLERPROGRAMM = {1: 503, 2: 503, 3: 429}


class MockHandler(BaseHTTPRequestHandler):
    anfragen = 0
    sperre = threading.Lock()

    def _naechste_nummer(self) -> int:
        with MockHandler.sperre:
            MockHandler.anfragen += 1
            return MockHandler.anfragen

    def _sende(self, status: int, payload: dict, retry_after: int | None = None) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if retry_after is not None:
            self.send_header("Retry-After", str(retry_after))
        self.end_headers()
        self.wfile.write(body)

    def _fehler(self, status: int, meldung: str) -> None:
        self._sende(status, {"fehler": meldung, "status": status})

    def do_GET(self) -> None:
        time.sleep(LATENZ)
        if self.path.startswith("/alarme"):
            nummer = self._naechste_nummer()
            status = FEHLERPROGRAMM.get(nummer, 200)
            if status == 429:
                self._sende(429, {"fehler": "Rate Limit erreicht", "status": 429}, retry_after=1)
            elif status != 200:
                self._fehler(status, "Dienst voruebergehend nicht verfuegbar")
            else:
                self._sende(200, {"alarme": ALARME, "anzahl": len(ALARME)})
        else:
            self._fehler(404, "Unbekannter Pfad")

    def do_POST(self) -> None:
        time.sleep(LATENZ)
        if self.path.startswith("/__reset"):
            with MockHandler.sperre:
                MockHandler.anfragen = 0
            self._sende(200, {"zurueckgesetzt": True})
        elif self.path.startswith("/ereignisse"):
            self._sende(201, {"angenommen": True, "id": self._naechste_nummer()})
        else:
            self._fehler(404, "Unbekannter Pfad")

    def log_message(self, fmt: str, *args) -> None:
        print(f"[mock] {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}",
              file=__import__("sys").stderr)


def starte_server(port: int = 0) -> tuple[ThreadingHTTPServer, str]:
    """Startet den Server im Hintergrund und liefert (Server, Basis-URL)."""
    server = ThreadingHTTPServer(("127.0.0.1", port), MockHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, aktiver_port = server.server_address[0], server.server_address[1]
    return server, f"http://{host}:{aktiver_port}"


if __name__ == "__main__":
    import sys

    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    server, url = starte_server(port)
    print(f"Mock-Server auf {url} (Strg+C zum Beenden)")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        server.shutdown()
