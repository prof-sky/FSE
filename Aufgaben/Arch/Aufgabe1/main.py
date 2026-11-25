"""Monolithischer Ausgangszustand der Architektur-Aufgabe (Block IV, Vorlesung 1).

Alle Verantwortlichkeiten liegen in einer Datei:
  * Einlesen der Ereignisse (CSV)
  * Fachliche Bewertungsregel
  * Persistenz (sqlite3)
  * Ausgabe auf der Konsole

Ausfuehrung:  python main.py
Erwartete Ausgabe: drei Alarme (Kamera 2, 5 und 7) und danach "Fertig."
"""

import csv
import datetime
import sqlite3
from pathlib import Path

SCHWELLE = 0.90
CSV_DATEI = Path(__file__).with_name("ereignisse.csv")
DB_DATEI = Path(__file__).with_name("alarme.db")


def verbinde():
    con = sqlite3.connect(DB_DATEI)
    con.execute(
        "CREATE TABLE IF NOT EXISTS alarm "
        "(id INTEGER PRIMARY KEY, kamera INTEGER, score REAL, zeit TEXT)"
    )
    return con


def main():
    con = verbinde()
    with open(CSV_DATEI, newline="", encoding="utf-8") as datei:
        for zeile in csv.DictReader(datei):
            kamera = int(zeile["kamera"])
            score = float(zeile["score"])
            if score > SCHWELLE:
                zeit = datetime.datetime.now().isoformat(timespec="seconds")
                con.execute(
                    "INSERT INTO alarm (kamera, score, zeit) VALUES (?, ?, ?)",
                    (kamera, score, zeit),
                )
                con.commit()
                print(f"Alarm: Kamera {kamera}, Score {score:.2f}, {zeit}")
    con.close()
    print("Fertig.")


if __name__ == "__main__":
    main()
