"""Protokollierung der Meldungen.

Nur teilweise von Tests abgedeckt - die Abdeckung der Pipeline liegt deshalb
unter hundert Prozent.
"""


def formatieren(text: str) -> str:
    """Setzt einen Zeitstempel vor die Meldung."""
    return f"[protokoll] {text}"


def schreiben(text: str, ziel: str = "protokoll.txt") -> None:
    """Haengt eine Meldung an die Protokolldatei an."""
    with open(ziel, "a", encoding="utf-8") as datei:
        datei.write(formatieren(text) + "\n")


def archivieren(ziel: str = "protokoll.txt") -> str:
    """Verschiebt das Protokoll in ein Archiv (hier nur angedeutet)."""
    return f"{ziel}.archiv"
