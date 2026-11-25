"""Mini-Pipeline (Rumpf): Qualitaetsstufen nacheinander ausfuehren.

Die Stufen entsprechen einem GitHub-Actions-Workflow, laufen hier aber lokal.
Aufgabe: die Stufen ausfuehren, bei einem Fehler abbrechen und berichten.

Ausfuehrung:  python pipeline.py
"""

import subprocess
import sys
import time

STUFEN = [
    ("Statische Analyse", [sys.executable, "-m", "ruff", "check", "."]),
    ("Typpruefung", [sys.executable, "-m", "mypy", "sample.py", "protokoll.py"]),
    ("Tests", [sys.executable, "-m", "pytest", "-q"]),
    ("Abdeckung messen", [sys.executable, "-m", "coverage", "run", "-m", "pytest", "-q"]),
    (
        "Abdeckungs-Gate",
        [sys.executable, "-m", "coverage", "report", "-m", "--fail-under=85"],
    ),
]


def main() -> int:
    """TODO 1 bis 4:

    1. die Stufen in der angegebenen Reihenfolge ausfuehren
    2. bricht eine Stufe ab (Rueckgabecode ungleich 0), stoppt die Pipeline
    3. je Stufe Name, Ergebnis und Dauer ausgeben
    4. als Ergebnis 0 (gruen) oder 1 (rot) zurueckgeben
    """
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
