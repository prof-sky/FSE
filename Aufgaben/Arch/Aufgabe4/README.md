# Aufgabe 4: Resilienter Client gegen einen Mock-Server (Block IV, Vorlesung 2)

Der mitgelieferte `mock_server.py` simuliert einen externen Dienst. Er nutzt nur
die Python-Standardbibliothek, es ist keine Installation noetig.

## Verhalten des Mock-Servers

| Endpunkt | Verhalten |
|---|---|
| `GET /alarme` | Anfrage 1 und 2: `503`, Anfrage 3: `429` mit `Retry-After: 1`, ab Anfrage 4: `200` mit drei Alarmen |
| `POST /ereignisse` | `201` mit einer laufenden Id |
| `POST /__reset` | setzt den Anfragezaehler zurueck |

Jede Anfrage wartet zusaetzlich 200 ms (Latenz).

## Start

```bash
python client.py
```

Der Client startet den Mock-Server selbst im Hintergrund (Port wird automatisch
gewaehlt). Wer den Server lieber allein beobachtet:

```bash
python mock_server.py 8080
# dann im Browser: http://127.0.0.1:8080/alarme (dreimal neu laden)
```

## Aufgaben

Die Funktionen `wartezeit` und `rufe_ab` enthalten TODO-Kommentare, die den
Ort der Aenderung vorgeben. Der Rest von `client.py` ist vorgegeben:
Konstanten (`TIMEOUT`, `MAX_VERSUCHE`, `MAX_WARTEZEIT`, `TRANSIENT`),
die Hilfsfunktion `retry_after_aus` (liest den Header `Retry-After` und
wandelt ihn bereits in int um), die Retry-Schleife in `rufe_ab` mit
Backoff, `wartezeit`-Aufruf und Protokoll.

1. **Wartezeit (`wartezeit`):** der Parameter `retry_after` ist bereits als int
   umgewandelt (Sekunden), z. B. `1` bei `Retry-After: 1`. Liegt er vor, gilt
   genau dieser Wert: 1 s warten, ohne eigene Rechnung. Ohne Header exponentiell
   wachsen (`2**(versuch-1)`: 1, 2, 4, 8 ... bis `MAX_WARTEZEIT`), jeweils mit
   kleinem Zufallsanteil (`random.uniform(0, 0.3)`).
2. **Wiederholung (`rufe_ab`):** Fehler, die nicht transient sind
   (`fehler.code not in TRANSIENT`, z. B. `400`, `401`, `403`, `404`), nicht
   wiederholen - das Programm mit einer Fehlermeldung beenden
   (`raise RuntimeError(...)`). Nur `429`, `5xx` und Netzwerkfehler laufen in
   der vorgegebenen Schleife weiter.

## Erwartetes Ergebnis (Musterprotokoll)

```
Wiederholung gegen GET /alarme
  Versuch 1: 503 -> Wartezeit 1.1 s
  Versuch 2: 503 -> Wartezeit 2.3 s
  Versuch 3: 429 -> Wartezeit 1.0 s
  Versuch 4: 200 -> {'alarme': [...], 'anzahl': 3}
  Ergebnis: 3 Alarme
```

Die Wartezeiten schwanken durch den Jitter leicht.