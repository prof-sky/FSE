"""Tests fuer Temperaturbewertung und Protokoll.

Ausfuehrung:  pytest -q
"""

import pytest

from protokoll import formatieren
from sample import meldung, temperatur_kritisch


def test_ueber_grenze_ist_kritisch():
    assert temperatur_kritisch(90.0) is True


def test_unter_grenze_ist_unkritisch():
    assert temperatur_kritisch(50.0) is False


def test_exakt_auf_grenze_ist_unkritisch():
    assert temperatur_kritisch(80.0) is False


@pytest.mark.parametrize("celsius", [-300.0, 2000.0])
def test_unplausible_temperatur(celsius):
    with pytest.raises(ValueError):
        temperatur_kritisch(celsius)


def test_meldung_kritisch():
    assert meldung(90.0) == "KRITISCH: 90.0 C ueber Grenze 80.0 C"


def test_meldung_ok():
    assert meldung(50.0) == "OK: 50.0 C"


def test_formatieren():
    assert formatieren("OK: 50.0 C") == "[protokoll] OK: 50.0 C"
