"""Client-Rumpf fuer die Resilienz-Uebung (Block IV, Vorlesung 2).

Aufgabe: den Client gegen den Mock-Server absichern.
Die Stellen mit TODO sind zu ergaenzen, der Rest ist vorgegeben.

Start:  python client.py
"""

import json
import random
import time
import urllib.error
import urllib.request

from mock_server import starte_server

TIMEOUT = 2.0
MAX_VERSUCHE = 6
MAX_WARTEZEIT = 8.0
TRANSIENT = {429, 500, 502, 503, 504}

# Fehlerprogramm des Mock-Servers: Anfrage 1 und 2 -> 503, Anfrage 3 -> 429
# mit Retry-After: 1, ab Anfrage 4 -> 200.


def retry_after_aus(kopf: dict) -> int | None:
    """Vorbereitet: Header `Retry-After` als int (Sekunden) lesen.

    Liefert None, wenn der Header fehlt. Die Umwandlung in int ist damit
    erledigt: `wartezeit` bekommt den Wert bereits umgewandelt.
    """
    wert = kopf.get("Retry-After")
    return int(wert) if wert else None


def wartezeit(versuch: int, retry_after: int | None = None) -> float:
    """TODO: Wartezeit berechnen.

    - `retry_after` ist bereits als int umgewandelt (Sekunden).
      Liegt er vor (z. B. 1), gilt genau dieser Wert: 1 s warten.
    - Ohne Header exponentiell wachsen: 2**(versuch-1) -> 1, 2, 4, 8 ...
      bis MAX_WARTEZEIT.
    - Jitter ergaenzen (random.uniform(0, 0.3)), damit viele Clients nicht
      gleichzeitig wiederholen.
    """
    raise NotImplementedError


def anfrage(pfad: str, basis_url: str) -> tuple[int, dict, dict]:
    """Ein Versuch mit Timeout fuer Verbindungsaufbau und Lesen."""
    with urllib.request.urlopen(basis_url + pfad, timeout=TIMEOUT) as antwort:
        return antwort.status, dict(antwort.headers), json.loads(antwort.read())


def rufe_ab(basis_url: str, pfad: str) -> dict:
    """Wiederholung mit Backoff und Protokoll (Schleife vorgegeben).

    TODO: Nicht transiente Fehler nicht wiederholen:
    `fehler.code not in TRANSIENT` -> Programm mit Fehler beenden.
    """
    for versuch in range(1, MAX_VERSUCHE + 1):
        try:
            status, kopf, daten = anfrage(pfad, basis_url)
            print(f"  Versuch {versuch}: {status} -> {daten}")
            return daten
        except urllib.error.HTTPError as fehler:
            # TODO: Nicht transiente Fehler nicht wiederholen:
            # `fehler.code not in TRANSIENT` -> Programm mit Fehler beenden.
            pause = wartezeit(versuch, retry_after_aus(fehler.headers))
            print(f"  Versuch {versuch}: {fehler.code} -> Wartezeit {pause:.1f} s")
        except (urllib.error.URLError, TimeoutError):
            pause = wartezeit(versuch)
            print(f"  Versuch {versuch}: Netzwerkfehler -> Wartezeit {pause:.1f} s")
        time.sleep(pause)
    raise RuntimeError(f"nach {MAX_VERSUCHE} Versuchen aufgegeben")


def main() -> None:
    server, basis_url = starte_server()
    print(f"Mock-Server: {basis_url}")

    print("\nWiederholung gegen GET /alarme")
    try:
        daten = rufe_ab(basis_url, "/alarme")
        print(f"  Ergebnis: {daten['anzahl']} Alarme")
    except Exception as fehler:
        print(f"  Abbruch: {fehler}")

    server.shutdown()


if __name__ == "__main__":
    main()