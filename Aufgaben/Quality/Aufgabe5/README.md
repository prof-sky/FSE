# Aufgabe 5: KI-Modul im Code-Review (Block V, Vorlesung 2)

Vorgegeben ist `ki_modul.py`, ein kleines Modul, das einen Text über eine
Sprach-API zusammenfassen soll. Es funktioniert im Glücksfall, enthält aber
typische Mängel aus der Vorlesung.

Auf bwJupyter steht kein Zugang zu einer Sprach-API zur Verfügung. Die Aufgabe
ist deshalb ein **Code-Review**: Fehler finden, einordnen und korrigieren. Wer
lokal Python hat, kann die Lösung mit dem beigelegten Fake-Server testen.

## Aufgaben

1. **Befund aufnehmen:** das Modul lesen und jeden Mangel einer der Kategorien
   zuordnen:
   - Geheimnisse (Schlüssel, Konfiguration)
   - Netz und Fehler (Zeitlimit, Wiederholung, Fehlerpfade)
   - Eingaben (Prompt-Injection, Längenbegrenzung)
   - Ausgaben (Struktur, Validierung)
   - Testbarkeit (Adapter, Fake, Doppel)
   - Kosten (Token, Budget)
2. **Adapter einführen:** den Aufruf hinter eine Schnittstelle stellen, die
   Basis-URL, Modell und Schlüssel aus der Umgebung nimmt.
3. **Robust machen:** Zeitlimit setzen, bei `429` und `5xx` wiederholen,
   Struktur der Antwort prüfen.
4. **Testbar machen:** einen Fake-Adapter schreiben, gegen den sich die Logik
   ohne Netz prüfen lässt.
5. **Checkliste abnehmen:** die Korrektur gegen die unten stehende Liste
   abhaken und eine kurze Begründung je Punkt notieren.

## Review-Checkliste

- [ ] Schlüssel kommt aus der Umgebung, nicht aus dem Code
- [ ] Basis-URL und Modell sind Konfiguration, keine Konstante
- [ ] Jeder Aufruf hat ein Zeitlimit
- [ ] Bei `429`/`5xx` wird wiederholt (Backoff, `Retry-After`)
- [ ] Die Eingabe wird als Daten behandelt, nicht als Befehl
- [ ] Die Antwort hat eine geprüfte Struktur (kein blindes `eval`)
- [ ] Ein Fake-Adapter erlaubt Tests ohne Netz und ohne Kosten
- [ ] Der Tokenverbrauch wird erfasst

## Hinweise

- Ein `eval` auf eine Modellantwort ist eine entfernte Code-Ausführung durch
  den Dienst. Ersetze es durch eine Validierung der Struktur.
- Die freiwillige Ausführung ist mit dem beigelegten Fake-Server
  `fake_llm_server.py` möglich (`python fake_llm_server.py`). Er lauscht auf
  `http://127.0.0.1:11435/v1` und braucht keine echte API; mit
  `FAKE_LLM_FAIL_ONCE=1` liefert er einmalig `429`.

## Kontrolle

Die Musterlösung benennt sechs Mängel und zeigt einen `LlmClient` mit
Umgebungs-Zugang, Zeitlimit, Wiederholung und Schema-Prüfung sowie einen
Fake, der feste Antworten, einen `429`-Fehler und eine Verzögerung liefert.
