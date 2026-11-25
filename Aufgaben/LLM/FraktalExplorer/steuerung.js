/*
 * Oberfläche des Fraktal-Explorers (vorgegeben).
 *
 * Die Rückmeldung an Python ist der knifflige Teil und ist vorgegeben:
 *   - feldAusBase64: Base64 -> Uint16-Puffer (Little-Endian)
 *   - pixelAusEreignis: Mausposition -> Pixel (Skalierung der Canvas)
 *   - feldEingabeSetzen: schreibt Werte in die ipywidgets-Eingabefelder
 *   - auswahlUebernehmen: übergibt den Ausschnitt an den versteckten Kanal
 *
 * Zu bauen sind die beiden Adapter:
 *   - pixelAufKomplex (Koordinaten-Adapter): Pixel -> komplexe Zahl
 *   - hslZuRgb (Farb-Adapter): Farbton -> RGB-Wert
 * Beide folgen unmittelbar der Spezifikation (SPEC.md Abschnitt 2).
 */
(function () {
  "use strict";

  const ROHDATEN = "__ROHDATEN__";
  const KONFIGURATION = __KONFIGURATION__;
  const ZOOM_FELDER = __ZOOM_FELDER__;
  const LEINWAND = document.getElementById("fraktal_leinwand___NUMMER__");
  const PHASE = document.getElementById("fraktal_phase___NUMMER__");
  const TOOLTIP = document.getElementById("fraktal_tooltip___NUMMER__");
  const KONTEXT = LEINWAND.getContext("2d");
  const PARKPLATZ = document.createElement("canvas");
  const PARK_KONTEXT = PARKPLATZ.getContext("2d");
  let auswahlStart = null;
  let auswahlEnde = null;

  /* --- vorgegeben: Base64 -> Uint16-Puffer (Little-Endian) --- */
  function feldAusBase64(zeichen) {
    const roh = atob(zeichen);
    const feld = new Uint16Array(roh.length / 2);
    for (let i = 0; i < feld.length; ++i) {
      feld[i] = roh.charCodeAt(i * 2) | (roh.charCodeAt(i * 2 + 1) << 8);
    }
    return feld;
  }

  /* --- Adapter: Farbe (zu bauen) --- */

  // TODO: Umrechnung HSL -> RGB.
  //   ton in Grad (0 bis 360), saettigung und helligkeit zwischen 0 und 1.
  //   Zwischengroessen: c = (1 - |2 * helligkeit - 1|) * saettigung
  //                     x = c * (1 - |((ton / 60) % 2) - 1|)
  //                     m = helligkeit - c / 2
  //   Je Sextant (60 Grad) andere Zuordnung von c, x und 0 auf r, g, b.
  //   Rueckgabe: Array [r, g, b] mit ganzen Zahlen von 0 bis 255.
  function hslZuRgb(ton, saettigung, helligkeit) {
    return [0, 0, 0];
  }

  /* --- vorgegeben: Farbtabelle aus dem Adapter oben --- */
  function neuFarben(phasenwert) {
    const lut = new Uint8ClampedArray((KONFIGURATION.max_iter + 1) * 3);
    for (let stufe = 0; stufe < KONFIGURATION.max_iter; ++stufe) {
      const ton = (phasenwert + (stufe / KONFIGURATION.max_iter) * 360) % 360;
      lut.set(hslZuRgb(ton, 0.85, 0.55), stufe * 3);
    }
    return lut;
  }

  /* --- Adapter: Koordinaten (zu bauen) --- */

  // TODO: Pixel -> komplexe Zahl nach SPEC.md Abschnitt 2.
  //   hoehe  = breite * pixel_hoehe / pixel_breite
  //   real   = mitte_real + (spalte / (pixel_breite - 1) - 0.5) * breite
  //   imag   = mitte_imag + (zeile  / (pixel_hoehe  - 1) - 0.5) * hoehe
  //   Rueckgabe: Objekt { real, imag }
  function pixelAufKomplex(spalte, zeile) {
    return { real: 0, imag: 0 };
  }

  /* --- vorgegeben: Mausposition -> Pixel (CSS-Größe != Pixelgröße) --- */
  function pixelAusEreignis(ereignis) {
    const rahmen = LEINWAND.getBoundingClientRect();
    const spalte = (ereignis.clientX - rahmen.left) / rahmen.width * LEINWAND.width;
    const zeile = (ereignis.clientY - rahmen.top) / rahmen.height * LEINWAND.height;
    return {
      x: Math.min(LEINWAND.width - 1, Math.max(0, spalte)),
      y: Math.min(LEINWAND.height - 1, Math.max(0, zeile)),
    };
  }

  /* --- vorgegeben: Rechteck über dem gemerkten Bild zeichnen --- */
  function rechteckZeichnen() {
    KONTEXT.clearRect(0, 0, LEINWAND.width, LEINWAND.height);
    KONTEXT.drawImage(PARKPLATZ, 0, 0);
    if (!auswahlStart || !auswahlEnde) { return; }
    KONTEXT.strokeStyle = "#ffffff";
    KONTEXT.lineWidth = 2;
    KONTEXT.setLineDash([6, 4]);
    KONTEXT.strokeRect(
      Math.min(auswahlStart.x, auswahlEnde.x),
      Math.min(auswahlStart.y, auswahlEnde.y),
      Math.abs(auswahlEnde.x - auswahlStart.x),
      Math.abs(auswahlEnde.y - auswahlStart.y));
    KONTEXT.setLineDash([]);
  }

  /* --- vorgegeben: Rückkanal DOM -> ipywidgets -> Python --- */
  function feldEingabeSetzen(beschriftung, wert) {
    const labels = document.querySelectorAll("label");
    for (let i = 0; i < labels.length; ++i) {
      const text = labels[i].textContent.trim();
      if (text === beschriftung || text.indexOf(beschriftung) !== -1) {
        const eingabe = document.getElementById(labels[i].htmlFor);
        if (!eingabe) { continue; }
        eingabe.value = wert;
        eingabe.dispatchEvent(new Event("input", { bubbles: true }));
        eingabe.dispatchEvent(new Event("change", { bubbles: true }));
        return true;
      }
    }
    return false;
  }

  /* --- vorgegeben: Ausschnitt an Python übergeben --- */
  function auswahlUebernehmen() {
    if (!auswahlStart || !auswahlEnde) { return; }
    const x1 = Math.round(Math.min(auswahlStart.x, auswahlEnde.x));
    const y1 = Math.round(Math.min(auswahlStart.y, auswahlEnde.y));
    const x2 = Math.round(Math.max(auswahlStart.x, auswahlEnde.x));
    const y2 = Math.round(Math.max(auswahlStart.y, auswahlEnde.y));
    if (x2 - x1 < 2 || y2 - y1 < 2) {
      TOOLTIP.textContent = "Auswahl zu klein - bitte groesseres Rechteck ziehen.";
      return;
    }
    const p1 = pixelAufKomplex(x1, y1);
    const p2 = pixelAufKomplex(x2, y2);
    const mitteReal = (p1.real + p2.real) / 2;
    const mitteImag = (p1.imag + p2.imag) / 2;
    const breite = Math.abs(p2.real - p1.real);
    if (!ZOOM_FELDER || !ZOOM_FELDER.zoom) {
      TOOLTIP.textContent =
        "Neuer Ausschnitt: mitte " + mitteReal.toExponential(4) + " + " +
        mitteImag.toExponential(4) + "i, breite " + breite.toExponential(4) +
        " - in die Felder eintragen und Berechnen klicken.";
      return;
    }
    const packet = JSON.stringify({
      mitte_real: mitteReal,
      mitte_imag: mitteImag,
      breite: breite,
    });
    const gesendet =
      feldEingabeSetzen(ZOOM_FELDER.zoom, packet) &&
      feldEingabeSetzen(ZOOM_FELDER.mitte_real, mitteReal) &&
      feldEingabeSetzen(ZOOM_FELDER.mitte_imag, mitteImag) &&
      feldEingabeSetzen(ZOOM_FELDER.breite, breite);
    TOOLTIP.textContent = gesendet
      ? "Ausschnitt uebergeben - Python rechnet neu."
      : "Eingabefelder nicht gefunden - Ausschnitt manuell eintragen.";
  }

  /* --- vorgegeben: Zeichnen, Hover und Ereignisse --- */
  function zeichnen() {
    const farben = neuFarben(Number(PHASE.value));
    const bilddaten = KONTEXT.createImageData(LEINWAND.width, LEINWAND.height);
    for (let i = 0; i < feld.length; ++i) {
      const stufe = feld[i];
      const j = i * 4;
      bilddaten.data[j] = farben[stufe * 3];
      bilddaten.data[j + 1] = farben[stufe * 3 + 1];
      bilddaten.data[j + 2] = farben[stufe * 3 + 2];
      bilddaten.data[j + 3] = 255;
    }
    KONTEXT.putImageData(bilddaten, 0, 0);
    PARKPLATZ.width = LEINWAND.width;
    PARKPLATZ.height = LEINWAND.height;
    PARK_KONTEXT.clearRect(0, 0, PARKPLATZ.width, PARKPLATZ.height);
    PARK_KONTEXT.drawImage(LEINWAND, 0, 0);
  }

  LEINWAND.width = KONFIGURATION.pixel_breite;
  LEINWAND.height = KONFIGURATION.pixel_hoehe;
  PARKPLATZ.width = LEINWAND.width;
  PARKPLATZ.height = LEINWAND.height;
  const feld = feldAusBase64(ROHDATEN);
  zeichnen();
  PHASE.addEventListener("input", zeichnen);

  LEINWAND.addEventListener("mousedown", function (ereignis) {
    auswahlStart = pixelAusEreignis(ereignis);
    auswahlEnde = null;
  });

  LEINWAND.addEventListener("mousemove", function (ereignis) {
    const rahmen = LEINWAND.getBoundingClientRect();
    const spalte = Math.floor(
      ((ereignis.clientX - rahmen.left) / rahmen.width) * LEINWAND.width);
    const zeile = Math.floor(
      ((ereignis.clientY - rahmen.top) / rahmen.height) * LEINWAND.height);
    if (spalte < 0 || spalte >= LEINWAND.width ||
        zeile < 0 || zeile >= LEINWAND.height) {
      TOOLTIP.textContent = "Maus ueber das Bild bewegen.";
      return;
    }
    const punkt = pixelAufKomplex(spalte, zeile);
    TOOLTIP.textContent =
      "Punkt " + spalte + ", " + zeile +
      " -> " + punkt.real.toExponential(4) + " + " +
      punkt.imag.toExponential(4) + "i";
    if (auswahlStart) {
      auswahlEnde = pixelAusEreignis(ereignis);
      rechteckZeichnen();
    }
  });

  LEINWAND.addEventListener("mouseup", function (ereignis) {
    if (!auswahlStart) { return; }
    auswahlEnde = pixelAusEreignis(ereignis);
    rechteckZeichnen();
    auswahlUebernehmen();
    auswahlStart = null;
    auswahlEnde = null;
  });
})();
