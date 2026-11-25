"""Domaenenregeln der Alarmauswertung (Leitszenario Videoüberwachung).

Regeln:
  * Ein Ereignis wird zum Alarm, wenn der Score die Schwelle ueberschreitet.
  * Die Prioritaet ist "hoch" ab einem Score von 0.97, sonst "mittel".
  * Scores ausserhalb von 0.0 bis 1.0 sind ungueltig.
"""

from dataclasses import dataclass
from datetime import datetime

SCHWELLE = 0.90
PRIO_SCHWELLE = 0.97
GUELTIG = (0.0, 1.0)


@dataclass(frozen=True)
class Ereignis:
    kamera_id: int
    score: float
    zeitpunkt: datetime


@dataclass(frozen=True)
class Alarm:
    kamera_id: int
    score: float
    zeitpunkt: datetime
    prioritaet: str


def prioritaet(score: float) -> str:
    """Hoch ab PRIO_SCHWELLE, sonst mittel. Ungueltige Scores werfen ValueError."""
    if not GUELTIG[0] <= score <= GUELTIG[1]:
        raise ValueError(f"Score {score} liegt nicht in {GUELTIG}")
    return "hoch" if score >= PRIO_SCHWELLE else "mittel"


def bewerte_ereignis(e: Ereignis) -> Alarm | None:
    """Alarm bei Score ueber der Schwelle, sonst None."""
    if e.score > SCHWELLE:
        return Alarm(e.kamera_id, e.score, e.zeitpunkt, prioritaet(e.score))
    return None


def alarm_text(alarm: Alarm) -> str:
    """Kurze Textfassung eines Alarms fuer Protokoll und Anzeige."""
    return f"Alarm Kamera {alarm.kamera_id} ({alarm.prioritaet})"
