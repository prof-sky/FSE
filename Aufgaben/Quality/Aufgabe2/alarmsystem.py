"""Alarmdienst: Fachregeln, SQLite-Speicher, Anwendungsfall und Benachrichtigung.

Ein Ereignis (Score zwischen 0.0 und 1.0) wird ab einer Schwelle zum Alarm.
Der Alarm wird in SQLite gespeichert (Standard ":memory:") und per
Benachrichtigung gemeldet.
"""

import sqlite3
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


class SqliteAlarmSpeicher:
    """Adapter fuer SQLite; im Test Standard ":memory:"."""

    TABELLE = (
        "CREATE TABLE IF NOT EXISTS alarm "
        "(kamera INTEGER, score REAL, zeit TEXT, prioritaet TEXT)"
    )

    def __init__(self, datei: str = ":memory:") -> None:
        self._con = sqlite3.connect(datei)
        self._con.execute(self.TABELLE)

    def speichern(self, alarm: Alarm) -> None:
        self._con.execute(
            "INSERT INTO alarm (kamera, score, zeit, prioritaet) VALUES (?, ?, ?, ?)",
            (
                alarm.kamera_id,
                alarm.score,
                alarm.zeitpunkt.isoformat(timespec="seconds"),
                alarm.prioritaet,
            ),
        )
        self._con.commit()

    def alle(self) -> list[Alarm]:
        zeilen = self._con.execute(
            "SELECT kamera, score, zeit, prioritaet FROM alarm ORDER BY zeit"
        ).fetchall()
        return [self._zeile_alarm(z) for z in zeilen]

    def letzte(self, kamera_id: int) -> Alarm | None:
        zeile = self._con.execute(
            "SELECT kamera, score, zeit, prioritaet FROM alarm "
            "WHERE kamera = ? ORDER BY zeit ASC LIMIT 1",
            (kamera_id,),
        ).fetchone()
        return self._zeile_alarm(zeile) if zeile else None

    def schliessen(self) -> None:
        self._con.close()

    @staticmethod
    def _zeile_alarm(zeile) -> Alarm:
        kamera, score, zeit, prioritaet = zeile
        return Alarm(kamera, score, datetime.fromisoformat(zeit), prioritaet)


class Benachrichtigung:
    """Port: die Anwendung fordert nur senden()."""

    def senden(self, alarm: Alarm) -> None:
        raise NotImplementedError


class MailBenachrichtigung(Benachrichtigung):
    """Echter Adapter; im Test wird ein Test-Double (Spy) eingesetzt."""

    def __init__(self, empfaenger: str = "leitstand@example.org") -> None:
        self.empfaenger = empfaenger

    def senden(self, alarm: Alarm) -> None:
        print(f"[mail an {self.empfaenger}] Alarm Kamera {alarm.kamera_id} ({alarm.prioritaet})")


def ereignis_verarbeiten(
    e: Ereignis, speicher: SqliteAlarmSpeicher, benachrichtigung: Benachrichtigung
) -> Alarm | None:
    """Bewertet ein Ereignis und speichert und meldet es bei Alarm."""
    alarm = bewerte_ereignis(e)
    if alarm is None:
        return None
    speicher.speichern(alarm)
    benachrichtigung.senden(alarm)
    return alarm
