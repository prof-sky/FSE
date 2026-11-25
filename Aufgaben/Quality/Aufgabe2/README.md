# Aufgabe 2: Integrationstest spezifizieren und mit OpenCode umsetzen

Ein Integrationstest prueft das Zusammenspiel: Anwendung, Datenbank und
Benachrichtigung. In dieser Aufgabe wird das Soll-Verhalten zuerst als
Spezifikation festgehalten, dann setzt OpenCode daraus die Tests um.

## Szenario

Eine Kamera bewertet Ereignisse mit einem Score zwischen `0.0` und `1.0`.
Ab einer Schwelle entsteht ein Alarm: Er wird in einer Datenbank gespeichert
und genau eine Benachrichtigung geht heraus. Der Leitstand ruft den zuletzt
gemeldeten Alarm einer Kamera ab.

Die Fachregeln (Schwelle, Prioritaet, gueltige Scores) sind aus Aufgabe 1
bekannt (siehe Folien zu Aufgabe 1)

## Testumgebung (im Code so vorbereitet)

- SQLite im Hauptspeicher (`:memory:`); jede Testfunktion startet mit einer
  leeren Datenbank.
- Die Benachrichtigung wird durch ein Test-Double ersetzt, das die Aufrufe nur
  aufzeichnet (kein echtes Mail).
- Die Zeitstempel werden fest vorgegeben statt mit der Systemuhr genommen.
- Die Tests muessen in beliebiger Reihenfolge laufen koennen.

## Dateien

| Datei | Rolle |
|---|---|
| `alarmsystem.py` | Ein Modul: Fachregeln, SQLite-Speicher, Anwendungsfall, Benachrichtigung |
| `README.md` | diese Beschreibung |
| `SPEC.md` | schreibst du in Schritt 1 |
| `test_alarmsystem.py` | erzeugt OpenCode in Schritt 2 |

## Aufgaben

1. `SPEC.md` schreiben: je Fall eine Given/When/Then-Beschreibung mit
   konkreten Werten (Scores, Kamera-IDs, Zeitpunkte) und erwartetem Ergebnis.
   Die Faelle ergeben sich aus dem Szenario und den Fachregeln aus Aufgabe 1;
   die Spezifikation wird **vor dem Lesen des Codes** geschrieben.
2. `SPEC.md` an OpenCode uebergeben (der Agent liest das Repository) mit dem
   Auftrag, aus der Spezifikation eine Testdatei `test_alarmsystem.py` zu
   erzeugen. Implementierungscode wird nicht kopiert.
3. `pytest -q` ausfuehren und die generierten Tests begutachten: Prueft ein
   Test das Soll-Verhalten oder die Implementierung? Sind Grenzen und
   Ausnahmen enthalten?
4. Bei Abweichungen gezielt per Prompt nachsteuern (Test oder
   Implementierung), nicht von Hand umschreiben.
5. Abgabe: `SPEC.md`, `test_alarmsystem.py` und eine kurze Review-Notiz
   (3 bis 5 Saetze: was schlug die KI vor, wie wurde nachgesteuert).

## Kontrolle

```bash
pip install pytest
pytest -q
```