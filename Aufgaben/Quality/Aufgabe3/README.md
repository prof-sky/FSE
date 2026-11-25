# Aufgabe 3: Eigene Mini-Pipeline als Skript (Block V, Vorlesung 1)

Eine Pipeline ist eine feste Reihenfolge von Pruefschritten, die bei jedem
Integrationsschritt laeuft. Auf bwJupyter steht kein GitHub-Runner, deshalb wird
die Pipeline hier als Skript gebaut - dieselben Befehle stehen spaeter im
GitHub-Actions-Workflow.

## Vorbereitung

```bash
pip install ruff mypy coverage pytest
```

## Aufgaben

1. **Stufen ausfuehren:** `pipeline.py` ergaenzen, sodass die fuenf Stufen in der
   angegebenen Reihenfolge laufen.
2. **Fail-Fast:** bricht eine Stufe ab, stoppt die Pipeline; die restlichen
   Stufen laufen nicht mehr.
3. **Bericht:** je Stufe Name, Ergebnis (`OK` oder `FEHLER`) und Dauer ausgeben;
   am Ende eine Zeile mit der Gesamtdauer.
4. **Rueckgabecode:** `0` bei gruen, `1` bei rot. Pruefen mit
   `echo $?` (Linux, macOS) oder `echo %errorlevel%` (Windows).
5. **Gate schaerfen:** das Abdeckungs-Gate auf `99` setzen und beobachten, wie die
   Pipeline in der letzten Stufe rot wird.
6. **Uebertragung:** dieselben Schritte in `ci.yml` als GitHub-Actions-Workflow
   formulieren (Lueckentext in dieser Datei).

## Kontrolle

```bash
python pipeline.py
```

Erwartetes Ergebnis der Musterloesung: fuenf gruenen Stufen, Gesamtdauer etwa
drei Sekunden, Rueckgabecode 0.
