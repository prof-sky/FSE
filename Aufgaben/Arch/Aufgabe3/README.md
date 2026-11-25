# Aufgabe 3: OpenAPI-Spezifikation mit FastAPI (Block IV, Vorlesung 2)

Ziel: aus einer FastAPI-App die OpenAPI-Spezifikation automatisch erzeugen
(`openapi.json`) und um eigene Modelle und Endpunkte erweitern.

## Vorbereitung

```bash
pip install fastapi[standard]
```

## Start

Die Vorlage `export_spec.py` erzeugt die Spezifikation, ohne einen Server zu starten:

```bash
python export_spec.py
```

Danach liegt `openapi.json` im Verzeichnis.

## Aufgaben

1. Ergaenze in `Erkennung` ein Attribut `label: str`.
2. Baue eine GET-Funktion `GET /erkennungen`, die eine Liste von Erkennungen liefert.
3. Kontrolle: `python export_spec.py` ausfuehren und `openapi.json` in
   editor.swagger.io pruefen (Version 3.1). `label` muss unter `required` stehen,
   der Pfad `GET /erkennungen` mit Array-Schema vorhanden sein.

## Abgabe / Nachweis

- Die erweiterte `export_spec.py` und die erzeugte `openapi.json`.