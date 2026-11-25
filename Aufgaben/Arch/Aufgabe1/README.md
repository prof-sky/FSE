# Aufgabe 1: Zuschnitt eines Monolithen (Block IV, Vorlesung 1)

Ausgangslage: `main.py` erledigt alles in einer Datei, Einlesen der CSV-Datei,
Bewertungsregel, Datenbankzugriff und Konsolenausgabe. Die Datei laeuft mit der
Python-Standardbibliothek, es ist keine Installation noetig.

## Start

```bash
python main.py
```

Erwartete Ausgabe: drei Alarmmeldungen (Kamera 2, 5 und 7) und danach `Fertig.`
Beim Lauf entsteht die Datei `alarme.db`.

## Aufgaben

1. Kopplung benennen: welche Kopplungsarten aus der Vorlesung treten in `main.py` auf?
   Ordne jede Art einer konkreten Zeile zu.
2. Kohaesion bewerten: laesst sich `main.py` in einem Satz beschreiben?
   Wenn nein, welche Aufgaben gehoeren nicht zusammen?
3. Schichten einfuehren: zerlege den Monolithen in
   - `domain.py`: Ereignis, Alarm und die Regel `bewerte_ereignis`
   - `repository.py`: der sqlite-Zugriff hinter einer Methode `speichern(alarm)`
   - `cli.py`: Einlesen der CSV-Datei und Ausgabe der Alarme
   - `main.py`: nur noch die Verdrahtung der drei Teile
4. Domaeene testbar machen: `bewerte_ereignis` soll ohne Datenbank und ohne `print`
   aufrufbar sein. Schreibe dazu `test_domain.py` mit `unittest` und pruefe:
   - ein Score ueber der Schwelle liefert einen Alarm
   - ein Score unter oder auf der Schwelle liefert `None`
5. Kontrolle: `python main.py` liefert nach dem Umbau dieselbe Ausgabe wie vorher.

## Abgabe / Nachweis

- Die vier Dateien plus `test_domain.py`.
- Notizen zu Aufgabe 1 und 2 (Stichpunkte genuegen).
- Ausgabe von `python -m unittest test_domain.py`.

## Zusatz (freiwillig)

Abhaengigkeiten sichtbar machen:

```bash
pip install pydeps
python -m pydeps main.py --max-bacon=2 --noshow
```

Vergleiche den Graphen vor und nach dem Umbau: welche Kanten sind verschwunden?
