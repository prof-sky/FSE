"""Steuerung des Fraktal-Explorers.

Vorgegeben: Konfiguration als Datentyp, HTML-Aufbereitung des Bildes und das
Gerüst der Klasse. Zu bauen sind die beiden Funktionen beziehungsweise Methoden,
die mit "TODO" gekennzeichnet sind: die Prüfung der Konfiguration gegen die
Spezifikation und das Umrechnen eines Pixel-Rechtecks in einen Ausschnitt.

Rechenlast und Bindung an JavaScript sind vorgegeben: der C++-Kern rechnet, die
Oberfläche entsteht als HTML-Zelle mit eingebettetem JavaScript (steuerung.js).

Ausführung:  python steuerung.py
"""

from __future__ import annotations

import base64
import time
from dataclasses import dataclass, replace
from itertools import count
from pathlib import Path
from typing import Any

import fractalkern
import numpy as np

FORMELN = ("mandelbrot", "julia")


@dataclass(frozen=True)
class Konfiguration:
    """Geprüfte Eingabe für den Rechenkern."""

    formel: str = "mandelbrot"
    grad: int = 2
    julia_c: complex = 0j
    mitte: complex = -0.5 + 0j
    breite: float = 3.0
    pixel_breite: int = 800
    pixel_hoehe: int = 600
    max_iter: int = 200


BEISPIELKONFIGURATIONEN: dict[str, Konfiguration] = {
    "ueberblick": Konfiguration(mitte=-0.5 + 0j, breite=3.0, max_iter=100),
    "seepferdchen": Konfiguration(mitte=-0.75 + 0.1j, breite=0.06, max_iter=300),
    "julia": Konfiguration(formel="julia", julia_c=-0.8 + 0.156j, mitte=0j, breite=3.0),
}


def konfiguration_pruefen(rohdaten: dict[str, Any]) -> tuple[Konfiguration | None, str]:
    """Prüft Rohdaten gegen die Spezifikation.

    Liefert entweder eine gültige Konfiguration oder eine begründete Ablehnung.

    TODO: Nach SPEC.md Abschnitt 2 und 4 umsetzen:
      - unbekannte Felder nennen und ablehnen
      - erlaubte Formeln, grad >= 2, breite > 0, Pixelmasse >= 2 (Teiler N - 1),
        1 <= max_iter <= 65535 (Ergebnis ist uint16)
      - julia_c ist bei der Julia-Formel erforderlich
      - fehlende Felder erhalten den Standardwert der Konfiguration
      - komplexe Zahlen kommen als Objekt mit "real" und "imag" an
        (Hilfsfunktion _komplex_lesen ist vorgegeben)
    """
    raise NotImplementedError("TODO: konfiguration_pruefen")


def _komplex_lesen(wert: Any, ersatz: complex) -> complex:
    """Liest eine komplexe Zahl aus Objekt, Liste oder Zeichenkette."""
    if wert is None:
        return ersatz
    if isinstance(wert, dict):
        return complex(float(wert.get("real", 0.0)), float(wert.get("imag", 0.0)))
    if isinstance(wert, (list, tuple)) and len(wert) == 2:
        return complex(float(wert[0]), float(wert[1]))
    if isinstance(wert, complex):
        return wert
    return complex(str(wert).replace("i", "j"))


def bild_berechnen(konfiguration: Konfiguration) -> tuple[Any, float]:
    """Ruft den Kern auf und liefert Feld und Dauer in Sekunden."""
    start = time.perf_counter()
    feld = fractalkern.berechne(
        formel=konfiguration.formel,
        grad=konfiguration.grad,
        julia_c=complex(konfiguration.julia_c),
        mitte=complex(konfiguration.mitte),
        breite=konfiguration.breite,
        pixel_breite=konfiguration.pixel_breite,
        pixel_hoehe=konfiguration.pixel_hoehe,
        max_iter=konfiguration.max_iter,
    )
    dauer = time.perf_counter() - start
    return feld, dauer


_ID_zaehler = count(1)


def html_bild(
    feld: np.ndarray,
    konfiguration: Konfiguration,
    zoom_felder: dict[str, str] | None = None,
) -> str:
    """Baut eine HTML-Zelle fuer das Canvas-Rendering (C++ -> Python -> JS).

    Das JavaScript liegt in ``steuerung.js`` und wird hier eingeladen. Das Feld
    wird als base64-kodierter uint16-Puffer und die Konfiguration als JSON in
    das Inline-Script eingebettet. JavaScript rendert das Bild, zyklisiert die
    Farben per Schieberegler (ohne den Kernel) und zeigt beim Darueberfahren
    die Koordinaten. Mit ``zoom_felder`` wird zusaetzlich ein Rechteck-Zoom
    aktiviert: Die Auswahl wird ueber die Widget-Eingabefelder an Python
    uebergeben, das den Kern neu rechnen laesst.
    """
    if feld.shape != (konfiguration.pixel_hoehe, konfiguration.pixel_breite):
        raise ValueError("Feldform passt nicht zur Konfiguration")

    import json

    kodiert = base64.b64encode(
        np.ascontiguousarray(feld, dtype=np.uint16).tobytes()
    ).decode("ascii")
    konfig_js = json.dumps(
        {
            "mitte_real": konfiguration.mitte.real,
            "mitte_imag": konfiguration.mitte.imag,
            "breite": konfiguration.breite,
            "pixel_breite": konfiguration.pixel_breite,
            "pixel_hoehe": konfiguration.pixel_hoehe,
            "max_iter": konfiguration.max_iter,
        }
    )
    import json as json_modul

    zoom_js = json_modul.dumps(zoom_felder) if zoom_felder else "null"
    nummer = next(_ID_zaehler)

    javascript = Path(__file__).with_name("steuerung.js").read_text(encoding="utf-8")
    skript = (
        javascript.replace("__NUMMER__", str(nummer))
        .replace("__ROHDATEN__", kodiert)
        .replace("__KONFIGURATION__", konfig_js)
        .replace("__ZOOM_FELDER__", zoom_js)
    )

    vorlage = f"""<div style="font-family:sans-serif;max-width:800px">
  <canvas id="fraktal_leinwand_{nummer}"
    style="border:1px solid #888;cursor:crosshair;width:100%;height:auto"></canvas>
  <div style="margin-top:6px">
    <label for="fraktal_phase_{nummer}">Farbverschiebung: </label>
    <input id="fraktal_phase_{nummer}" type="range"
      min="0" max="360" step="1" value="0">
  </div>
  <div id="fraktal_tooltip_{nummer}" style="margin-top:4px">
    Maus ueber das Bild bewegen.
  </div>
</div>
<script>
{skript}
</script>"""
    return vorlage


class FraktalExplorer:
    """Hält die aktuelle Konfiguration und bedient Oberfläche sowie Kern."""

    def __init__(self, konfiguration: Konfiguration | None = None) -> None:
        self.konfiguration: Konfiguration = (
            konfiguration or BEISPIELKONFIGURATIONEN["ueberblick"]
        )

    def berechne(self) -> tuple[Any, float]:
        """Berechnet das aktuelle Bild und liefert Feld und Dauer."""
        return bild_berechnen(self.konfiguration)

    def setze(self, rohdaten: dict[str, Any]) -> str:
        """Übernimmt eine geprüfte Konfiguration und meldet das Ergebnis."""
        konfiguration, meldung = konfiguration_pruefen(rohdaten)
        if konfiguration is None:
            return f"abgelehnt: {meldung}"
        self.konfiguration = konfiguration
        return meldung

    def zoom_auf(self, x1: float, y1: float, x2: float, y2: float) -> str:
        """Setzt den Ausschnitt auf ein Rechteck in Pixelkoordinaten.

        TODO: Nach SPEC.md Abschnitt 2 umsetzen - dieselbe Umrechnung, die der
        Kern in C++ (bildpunkt) und die Oberfläche in JavaScript
        (pixelAufKomplex) verwendet:
          - Hoehe des Ausschnitts: breite * pixel_hoehe / pixel_breite
          - neue Breite aus dem Anteil der Pixelbreite
          - neue Mitte aus der Bildmitte plus dem Versatz des Rechtecks
          - zu kleine Auswahlen (unter 2 Pixel) ablehnen
        """
        raise NotImplementedError("TODO: zoom_auf")


def main() -> None:
    """Zeigt den Ablauf ohne Oberfläche: Beispiel und Zoom."""
    explorer = FraktalExplorer()

    feld, dauer = explorer.berechne()
    print(
        f"Bild {feld.shape[1]}x{feld.shape[0]} in {dauer:.2f} s "
        f"(max_iter {explorer.konfiguration.max_iter})"
    )

    print(explorer.zoom_auf(200, 150, 500, 400))
    feld, dauer = explorer.berechne()
    print(f"nach Zoom: {feld.shape[1]}x{feld.shape[0]} in {dauer:.2f} s")


if __name__ == "__main__":
    main()
