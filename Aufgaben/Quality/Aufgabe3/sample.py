"""Beispielmodul: Temperaturbewertung eines Edge-Geraets.

Wird von der Mini-Pipeline geprueft (Aufgabe 3).
"""


def temperatur_kritisch(celsius: float, grenze: float = 80.0) -> bool:
    """True, wenn die Temperatur die Grenze ueberschreitet."""
    if not -273.15 <= celsius <= 1000.0:
        raise ValueError(f"Temperatur {celsius} ist unplausibel")
    return celsius > grenze


def meldung(celsius: float, grenze: float = 80.0) -> str:
    """Kurze Statusmeldung fuer Protokoll und Anzeige."""
    if temperatur_kritisch(celsius, grenze):
        return f"KRITISCH: {celsius:.1f} C ueber Grenze {grenze:.1f} C"
    return f"OK: {celsius:.1f} C"
