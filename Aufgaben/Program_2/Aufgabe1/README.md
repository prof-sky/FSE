# Aufgabe 1: Python ruft ein C++-Programm über das Betriebssystem auf

Zwei Programme in zwei verschiedenen Sprachen sprechen über die
Betriebssystem-Schnittstelle: Python übergibt Parameter, C++ liefert den
Wert über `stdout` zurück.

## Dateien

- `quadrat.cpp` - C++-Programm, liest Zahlen aus den Kommandozeilen-Argumenten
  und gibt die Summe der Quadrate auf `stdout` aus
- `main.py` - Python-Programm, ruft das C++-Programm über `subprocess` auf

## Vorgabe ausprobieren

```bash
g++ -O2 -o quadrat quadrat.cpp
python main.py
```

Erwartet: `14.0` (1² + 2² + 3²).

## Aufgabe

Das Programm-Paar wird auf komplexe Zahlen erweitert:

- `quadrat.cpp` zu `komplex.cpp` erweitern:
  - jede Zahl wird als Paar `(re, im)` übergeben
  - die Summe der Quadrate wird als `"re im"` (zwei Zahlen) auf `stdout` ausgegeben
- `main.py` anpassen: komplexe Zahlen übergeben, Ausgabe parsen

Komplexes Quadrieren: `(a+bi)² = (a²−b²) + 2abi`

Getestet wird mit `[1+2j, 3-1j]`.

## Ausführen (bwJupyter oder Terminal)

```bash
g++ -O2 -o komplex komplex.cpp
python main.py
```

## Erwartete Ausgabe

```
(5.0, -2.0)
```

(5−2i: (1+2i)² + (3−i)² = (−3+4i) + (8−6i) = 5−2i)
