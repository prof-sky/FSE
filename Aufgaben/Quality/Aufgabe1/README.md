# Aufgabe 1: Unit-Tests systematisch entwerfen (Block V, Vorlesung 1)

Gegeben ist `alarm.py` mit den Domaenenregeln des Leitszenarios:

| Regel | Wert |
|---|---|
| Alarm | Score **ueber** 0.90 (`SCHWELLE`) |
| Prioritaet hoch | Score ab 0.97 (`PRIO_SCHWELLE`) |
| Prioritaet mittel | Score unter 0.97 |
| Gueltiger Bereich | 0.0 bis 1.0, sonst `ValueError` |

## Vorbereitung

```bash
pip install pytest       # auf bwJupyter meist schon vorhanden
pytest -q                # Startzustand: die Tests sind noch Rumpfe
```

## Aufgaben

1. **Aequivalenzklassen** fuer `bewerte_ereignis` bestimmen: deutlich unter der
   Schwelle, deutlich ueber der Schwelle, im Bereich der hohen Prioritaet.
   Je Klasse ein repraesentativer Test.
2. **Grenzwerte** pruefen: exakt `0.90` (Regel sagt *ueberschreiten*, also kein
   Alarm) und exakt `0.97` (Prioritaet hoch).
3. **Fehlerpfad**: Scores unter `0.0` und ueber `1.0` werfen `ValueError`.
4. **Textfassung**: `alarm_text` liefert die Meldung mit Kamera und Prioritaet.
5. **Parametrisierung**: die Faelle unterhalb der Schwelle in einem
   parametrisierten Test zusammenfassen (`@pytest.mark.parametrize`).
6. **Alternative unittest**: `test_alarm_unittest.py` zeigt dieselben Pruefungen
   mit der Standardbibliothek. Vergleich: Was ist ausfuehrlicher, was klarer?

## Regeln fuer gute Tests

- Aufbau in drei Schritten: vorbereiten, ausfuehren, pruefen (Arrange-Act-Assert)
- Ein Pruefziel je Test; der Name ist eine Aussage (`test_auf_schwelle_kein_alarm`)
- Keine Abhaengigkeit zwischen Tests: Reihenfolge und Wiederholung sind beliebig
- Grenzwerte gehoeren dazu, nicht der Durchschnittswert

## Kontrolle

```bash
pytest -q
pytest -q -k schwelle      # nur die Grenzwertfaelle
```

Erwartetes Ergebnis der Musterloesung: 13 Tests, alle gruen.
