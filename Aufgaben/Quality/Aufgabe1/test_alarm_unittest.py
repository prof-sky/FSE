"""Dieselbe Pruefung mit unittest aus der Standardbibliothek.

Ausfuehrung:  python -m unittest test_alarm_unittest.py
"""

import unittest
from datetime import datetime

from alarm import Alarm, Ereignis, alarm_text, bewerte_ereignis, prioritaet

ZEIT = datetime(2026, 9, 15, 10, 0, 0)


class TestAlarm(unittest.TestCase):
    def test_unter_schwelle(self):
        self.assertIsNone(
            bewerte_ereignis(Ereignis(kamera_id=2, score=0.5, zeitpunkt=ZEIT))
        )

    def test_auf_schwelle(self):
        self.assertIsNone(
            bewerte_ereignis(Ereignis(kamera_id=2, score=0.90, zeitpunkt=ZEIT))
        )

    def test_ueber_schwelle(self):
        alarm = bewerte_ereignis(Ereignis(kamera_id=2, score=0.95, zeitpunkt=ZEIT))
        self.assertIsInstance(alarm, Alarm)
        self.assertEqual(alarm.prioritaet, "mittel")

    def test_ungueltiger_score(self):
        with self.assertRaises(ValueError):
            prioritaet(1.5)

    def test_text(self):
        alarm = Alarm(kamera_id=7, score=0.99, zeitpunkt=ZEIT, prioritaet="hoch")
        self.assertEqual(alarm_text(alarm), "Alarm Kamera 7 (hoch)")


if __name__ == "__main__":
    unittest.main()
