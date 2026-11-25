# Fraktal-Explorer (Block KI, Projekt Teil 1)

Ein Fraktal entsteht aus einer einfachen Vorschrift: Ein Punkt wird immer wieder
nach derselben Formel verschoben, und gezählt wird, wann er „entkommt". Aus
dieser Zählung entsteht ein Bild.

Der Fraktal-Explorer verbindet drei Sprachen:

- Ein **Rechenkern in C++** rechnet die Fluchtiteration für jeden Pixel.
- Eine **Steuerung in Python** prüft die Konfiguration, ruft den Kern auf und
  bettet das Ergebnis in eine HTML-Zelle ein.
- Eine **Oberfläche in JavaScript** zeigt das Bild auf einer Zeichenfläche,
  färbt es und nimmt den Zoom entgegen.

Datenfluss (einseitig, ohne Rückkanal in den Browser):

```text
C++-Kern  ->  Python-Steuerung  ->  base64-Puffer in HTML  ->  JavaScript-Canvas
```

Der Zoom wird über die Eingabefelder der Oberfläche an Python zurückgegeben.

## Grobe Struktur

| Datei | Rolle |
|---|---|
| `SPEC.md` | **zu schreiben**: der Vertrag (Parameter, Ergebnis, Fehler) |
| `fractalkern.hpp` | vorgegeben: Schnittstelle des Kerns |
| `fractalkern.cpp` | **zu bauen**: parametrischer Fluchtkern |
| `bindung.cpp` | vorgegeben: nanobind-Bindung des Kerns |
| `CMakeLists.txt` | vorgegeben: Bau des Erweiterungsmoduls |
| `kern_pruefen.cpp` | vorgegeben: Kontrollprogramm für den Kern |
| `steuerung.py` | teilweise vorgegeben: zwei Stellen **zu bauen** |
| `steuerung.js` | teilweise vorgegeben: zwei Adapter **zu bauen** |
| `fraktal_explorer.ipynb` | vorgegeben: Bau des Moduls und Bedienfeld |
| `AGENTS.md` | **zu schreiben**: Regeln für den Agenten |
| `opencode.jsonc` | **zu schreiben**: Stilregeln und `SPEC.md` per `instructions` einbinden, Berechtigungen |
| `styles-cpp.md`, `styles-python.md`, `styles-js.md` | **zu schreiben**: Stilregeln je Sprache |

## Was gebaut wird (Stubs)

Die **eine Formel** aus der Spezifikation (Pixel auf die komplexe Ebene) wird in
allen drei Sprachen gebraucht. Sie ist der gemeinsame Prüfstein:

| Sprache | Stelle | Aufgabe |
|---|---|---|
| C++ | `fractalkern.cpp`: `bildpunkt` | Pixel auf die komplexe Ebene abbilden |
| C++ | `fractalkern.cpp`: `fluchtschritte`, `eingabe_pruefen`, `berechne` | Iteration, Prüfung, Feld füllen |
| Python | `steuerung.py`: `konfiguration_pruefen` | Konfiguration gegen die Spezifikation prüfen |
| Python | `steuerung.py`: `zoom_auf` | Pixel-Rechteck in einen Ausschnitt umrechnen |
| JavaScript | `steuerung.js`: `pixelAufKomplex` | Pixel auf die komplexe Ebene abbilden |
| JavaScript | `steuerung.js`: `hslZuRgb` | Farbe für eine Iterationsstufe berechnen |

Vorgegeben und **nicht** zu bauen sind die heiklen Stellen: die Base64-
Übertragung, die Zuordnung der Mausposition zur Zeichenfläche, die Rückmeldung
der Auswahl an Python (`feldEingabeSetzen`, `auswahlUebernehmen`) und das
gesamte Bedienfeld mit ipywidgets.

## Akzeptanzkriterien

1. Ein Bild mit `800 × 600` Pixeln und `max_iter = 200` entsteht in unter drei
   Sekunden.
2. Der Zoom verändert den Ausschnitt, ohne dass die Steuerung neu gestartet
   wird.

## Vorgehen

| Schritt | Aufgabe | Kontrolle |
|---|---|---|
| 1 | `SPEC.md` schreiben: Parameter, Ergebnisformat, Fehlerfälle, Beispiele | Konkrete Werte und Einheiten sind genannt |
| 2 | Stilregeln festlegen: `styles-python.md` (typisiert), `styles-cpp.md` und `styles-js.md` (je ein **benannter** Standard-Styleguide mit Fundstelle) | Die Standards sind verlinkt |
| 3 | `AGENTS.md` und `opencode.jsonc` schreiben: Rolle, Grenzen, Bau und Prüfung; Stile und `SPEC.md` über `instructions` einbinden (wie in FSE_LLM_2) | `opencode.jsonc` nennt die drei Stilregeln und `SPEC.md` |
| 4 | `fractalkern.cpp` bauen (Stubs füllen) | `kern_pruefen.cpp` meldet alle Prüfungen bestanden |
| 5 | Modul bauen und importieren | `import fractalkern` gelingt |
| 6 | `steuerung.py` und `steuerung.js` vervollständigen | Konfiguration wird geprüft, Hover zeigt Koordinaten, Farben stimmen |
| 7 | Zusammenspiel im Notebook | Beide Akzeptanzkriterien sind erfüllt |

Die Spezifikation wird **vor** dem Code geschrieben und dem Agenten übergeben.
Was dort fehlt, entscheidet später der Zufall.

## Zeitplan (90 Minuten)

| Abschnitt | Minuten |
|---|---|
| Einführung und Zielbild | 10 |
| Spezifikation schreiben | 10 |
| Stilregeln und `AGENTS.md` | 5 |
| Kern in C++ | 25 |
| Anschluss und Steuerung | 15 |
| Oberfläche und Zusammenspiel | 15 |
| Puffer | 10 |

## Ausführung

Kontrollprogramm für den Kern (ohne Python):

```bash
g++ -std=c++17 -O2 -o kern_pruefen kern_pruefen.cpp fractalkern.cpp
./kern_pruefen
```

Modul bauen:

```bash
pip install nanobind
cmake -B build -S .
cmake --build build
```

Auf bwJupyter das C/C++-Kernel-Image wählen; das Notebook
`fraktal_explorer.ipynb` enthält dieselben Schritte als Zellen.

## Abgabe

`SPEC.md`, die Stilregeln, `AGENTS.md`, `opencode.jsonc`, die Quellen von Kern und Steuerung, das
Notebook sowie eine kurze Notiz zur Bedienung.
