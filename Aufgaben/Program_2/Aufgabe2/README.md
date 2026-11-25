# Aufgabe 2: Python und JavaScript kommunizieren über Pipes

Zwei Prozesse in zwei verschiedenen Sprachen tauschen zeilenweise Daten über
`stdin`/`stdout` (Pipes) aus - ein fortlaufender, bidirektionaler
Datenfluss statt eines einmaligen Aufrufs.

## Dateien

- `server.js` - JavaScript-Programm: liest Zahlen zeilenweise von `stdin`,
  quadriert sie und schreibt das Ergebnis auf `stdout`
- `main.py` - Python-Programm: startet den JavaScript-Prozess und
  kommuniziert über Pipes

Der Code ist vollständig vorgegeben und mit Kommentaren erklärt. Die Aufgabe
ist die Durchführung auf bwJupyter.

## Schritt 1: Node.js installieren

Node.js ist in der Jupyter-Umgebung nicht vorinstalliert. Installieren und
prüfen:

```bash
conda install -y -c conda-forge nodejs
node --version
```

## Schritt 2: Programm ausführen

```bash
python main.py
```

Das Programm fragt im Terminal nach Zahlen. Z. B. `1`, `2`, `3` eintippen -
nach jeder Eingabe erscheint das Quadrat:

```
1.0
4.0
9.0
```

Beenden mit `Ctrl+C`.

(1² = 1, 2² = 4, 3² = 9)

## Schritt 3: Zusatzaufgabe - zweiter Dialog (manuell, parallel)

In einem zweiten Terminal den JavaScript-Prozess direkt starten:

```bash
node server.js
```

Während im ersten Terminal `main.py` läuft, Zahlen eintippen (z. B. `5`,
`7`) - das Quadrat erscheint nach jeder Zeile. Beide Dialoge laufen jetzt
gleichzeitig. Beenden mit `Ctrl+C`.

**Frage:** Erhält `main.py` die Antworten aus dem zweiten Terminal? Das Verhalten erklären.
