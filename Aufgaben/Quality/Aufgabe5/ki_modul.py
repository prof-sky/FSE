"""Vorgegebenes KI-Modul mit typischen Maengeln.

Aufgabe: das Modul im Review pruefen und korrigieren (siehe README.md).
Nicht veraendern, um die Fehler sichtbar zu halten; die Loesung steht in
Lösungen/Quality/Aufgabe5.
"""

import json
import os

import urllib.request

# Mangel 1: Schlüssel hart im Code (gehoert in die Laufzeitumgebung)
API_KEY = "sk-REPLACEME"
# Mangel 2: Basis-URL fest im Code (gehoert in die Konfiguration)
BASIS_URL = "https://api.openai.com/v1"


def zusammenfassen(text: str) -> str:
    # Mangel 3: Eingabe ungefiltert in den Prompt eingesetzt (Injection moeglich)
    prompt = f"Fasse den folgenden Text zusammen: {text}"
    daten = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Du bist ein sachlicher Assistent."},
            {"role": "user", "content": prompt},
        ],
    }
    anfrage = urllib.request.Request(
        BASIS_URL + "/chat/completions",
        data=json.dumps(daten).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
    )
    # Mangel 4: kein Zeitlimit, keine Fehlerbehandlung, kein Retry
    antwort = urllib.request.urlopen(anfrage)
    inhalt = json.loads(antwort.read())
    # Mangel 5: Ausgabe ungeprueft zurueckgegeben
    return inhalt["choices"][0]["message"]["content"]


def als_befehl_ausfuehren(text: str) -> str:
    # Mangel 6: die Modellantwort wird blind ausgefuehrt
    ergebnis = zusammenfassen(text)
    return eval(ergebnis)
