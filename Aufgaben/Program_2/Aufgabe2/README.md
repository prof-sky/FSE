# Aufgabe 2: Python und JavaScript kommunizieren über Pipes

Zwei Prozesse in zwei verschiedenen Sprachen tauschen zeilenweise Daten über
`stdin`/`stdout` (Pipes) aus - ein fortlaufender, bidirektionaler
Datenfluss statt eines einmaligen Aufrufs.

## Dateien

- `server.js` - JavaScript-Programm: liest Zahlen zeilenweise von `stdin`,
  quadriert sie und schreibt das Ergebnis auf `stdout`
- `main.py` - Python-Programm: startet den JavaScript-Prozess mit Bun und
  kommuniziert über Pipes

Der Code ist vollständig vorgegeben und mit Kommentaren erklärt. Die Aufgabe
ist die Durchführung auf bwJupyter (Profil Python).

## Schritt 1: Bun installieren und Kursrepo holen

Terminal öffnen (*File → New → Terminal*). Bun ist eine JavaScript-Laufzeit
(Ersatz für Node.js) und in der Jupyter-Umgebung nicht vorinstalliert:

```bash
curl -fsSL https://bun.sh/install | bash
source ~/.bashrc
bun --version

cd ~/work
git clone https://github.com/prof-sky/FSE.git
cd ~/work/FSE/Aufgaben/Program_2/Aufgabe2
```

## Schritt 2: Programm ausführen (Terminal 1)

```bash
python main.py
```

Das Programm wartet auf Eingaben. Z. B. `1`, `2`, `3` eintippen -
nach jeder Eingabe erscheint das Quadrat:

```
1.0
4.0
9.0
```

(1² = 1, 2² = 4, 3² = 9). Beenden mit `Ctrl+C`.

## Schritt 3: Zweiter Dialog parallel (Terminal 2)

Ein zweites Terminal öffnen (*File → New → Terminal*). Jedes neue Terminal
startet im Home-Ordner, daher zuerst in den Aufgabenordner wechseln und den
JavaScript-Prozess direkt starten:

```bash
cd ~/work/FSE/Aufgaben/Program_2/Aufgabe2
bun server.js
```

Während im ersten Terminal `main.py` läuft, Zahlen eintippen (z. B. `5`,
`7`) - das Quadrat erscheint nach jeder Zeile. Beide Dialoge laufen jetzt
gleichzeitig. Beenden mit `Ctrl+C`.

**Frage:** Erhält `main.py` die Antworten aus dem zweiten Terminal? Das Verhalten erklären.
