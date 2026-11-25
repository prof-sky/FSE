"""Testruempfe fuer die Domaenenregeln (Block V, Vorlesung 1).

Aufgabe: die markierten Stellen systematisch ergaenzen.

Ausfuehrung:  pip install pytest
              pytest -q
"""

from datetime import datetime

import pytest

from alarm import SCHWELLE, PRIO_SCHWELLE, Alarm, Ereignis, alarm_text, bewerte_ereignis, prioritaet

ZEIT = datetime(2026, 9, 15, 10, 0, 0)


def ereignis(score: float) -> Ereignis:
    return Ereignis(kamera_id=2, score=score, zeitpunkt=ZEIT)


# TODO 1: Aequivalenzklassen fuer bewerte_ereignis
#   - deutlich unter der Schwelle  -> kein Alarm
#   - deutlich ueber der Schwelle  -> Alarm mit Prioritaet "mittel"
#   - ab PRIO_SCHWELLE             -> Alarm mit Prioritaet "hoch"
def test_deutlich_ueber_schwelle_ergibt_alarm():
    raise NotImplementedError


# TODO 2: Grenzwerte
#   - exakt auf der Schwelle      -> kein Alarm (Regel: ueberschreiten)
#   - exakt auf der Prioritaetsgrenze -> "hoch"
def test_exakt_auf_schwelle_ergibt_keinen_alarm():
    raise NotImplementedError


# TODO 3: Fehlerpfad
#   - Score unter 0.0 und ueber 1.0 -> ValueError
def test_ungueltiger_score_liefert_value_error():
    raise NotImplementedError


# TODO 4: Textfassung
#   - Aufbau der Meldung und Prioritaet im Text
def test_alarm_text():
    raise NotImplementedError


# TODO 5: Parametrisierung
#   - dieselbe Pruefung fuer mehrere Scores in einem Test
@pytest.mark.parametrize("score", [0.0, 0.5, SCHWELLE])
def test_kein_alarm_unter_oder_auf_schwelle(score: float):
    raise NotImplementedError


# TODO 6 (freiwillig): unittest als Alternative aus der Standardbibliothek
#   - dieselbe Pruefung ohne pytest, siehe test_alarm_unittest.py
