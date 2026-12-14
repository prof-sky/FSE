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

Teil A ohne KI (die Analyse ist der Lerngegenstand):

1. `python main.py` ausfuehren: drei Alarme (Kamera 2, 5 und 7), danach `Fertig.`
2. In `main.py` markieren: welche Zeilen sind die Regel, welche CSV, SQLite
   und Ausgabe?
3. Je Teil notieren: in welche Datei gehoert er nach der Zerlegung
   (`domain.py`, `repository.py`, `cli.py`, `main.py`)?

Teil B mit OpenCode:

4. OpenCode im Terminal installieren und in diesem Ordner starten:

   ```bash
   curl -fsSL https://opencode.ai/install | bash
   source ~/.bashrc
   cd ~/work/FSE/Aufgaben/Arch/Aufgabe1 && opencode
   ```

   In OpenCode mit `/models` das kostenlose Modell `deepseek-v4.1-flash-free`
   waehlen; Schluessel oder Anmeldung sind nicht noetig.
   Auf bwJupyter ist OpenCode nach einem Neustart des Servers wieder weg,
   dann die Installation wiederholen.

   Das Zielbild als Auftrag geben, zum Beispiel:

   ```text
   Zerlege main.py in domain.py (Ereignis, Alarm, bewerte_ereignis),
   repository.py (SQLite hinter speichern(alarm)) und cli.py (CSV lesen,
   Alarme ausgeben). main.py verdrahtet nur noch. Schreibe test_domain.py
   mit unittest. Die Ausgabe von python main.py bleibt gleich.
   ```

5. Ergebnis pruefen, nicht glauben:
   - Kommt `domain.py` ohne `sqlite3`, `csv` und `print` aus?
   - Laeuft `python -m unittest test_domain.py` ohne Datenbankdatei?
   - Liefert `python main.py` dieselbe Ausgabe wie vorher?
6. Bei Maengeln per Prompt nachsteuern, nicht von Hand umschreiben.

## Abgabe / Nachweis

- Notizen zu Aufgabe 1 bis 3 (Stichpunkte genuegen).
- Die zerlegten Dateien plus `test_domain.py`.
- 3 bis 5 Saetze: Was hat OpenCode gut gemacht, wo musste nachgesteuert werden?

## Zusatz (freiwillig)

Abhaengigkeiten sichtbar machen:

```bash
pip install pydeps
python -m pydeps main.py --max-bacon=2 --noshow
```

Vergleiche den Graphen vor und nach dem Umbau: welche Kanten sind verschwunden?
