# Aufgabe 3: Type Hints und mypy

Ein Typfehler wird gefunden, bevor der Code läuft.

## Ablauf (Terminal in bwJupyter)

1. mypy installieren und die Datei unverändert prüfen; mypy meldet noch nichts:

   ```bash
   pip install mypy
   mypy aufgabe3.py
   ```

2. In `aufgabe3.py` Type Hints (`int`) für Parameter und Rückgabe ergänzen.
3. Erneut `mypy aufgabe3.py` ausführen und die Meldung lesen.

## Frage

Warum sind Typverträge in großen Teams vor dem Deployment wichtig?
