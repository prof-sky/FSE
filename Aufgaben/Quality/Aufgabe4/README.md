# Aufgabe 4: Container-Artefakte pruefen und verbessern (Block V, Vorlesung 2)

Vorgegeben sind ein `Dockerfile` und eine `docker-compose.yml` fuer einen kleinen
Alarmdienst (`alarmdienst.py`) mit einem Modellservice. Beides funktioniert -
und beides hat Maengel.

Auf bwJupyter steht kein Docker zur Verfuegung. Die Aufgabe ist deshalb eine
**Entwurfs- und Analyseaufgabe**: Maengel finden, einordnen und korrigieren.
Wer Docker auf dem eigenen Rechner hat, kann die verbesserte Fassung
anschliessend bauen (`docker build -t alarmdienst .`) und starten
(`docker compose up`).

## Aufgaben

1. **Befund aufnehmen:** das `Dockerfile` und die `docker-compose.yml` lesen und
   jeden Mangel einer der vier Kategorien zuordnen:
   - Aufbau und Cache (Schichten, Reihenfolge, Groesse)
   - Sicherheit (Nutzer, Geheimnisse, Inhalt des Images)
   - Betrieb (Gesundheitspruefung, Protokolle, Daten, Neustart, Ressourcen)
   - Wiederholbarkeit (Versionen, Lockfiles, gleiche Basis ueberall)
2. **Begruenden:** zu jedem Mangel in einem Satz, was passiert, wenn er bleibt.
   Beispiel: „Der Schluessel im Image steht in jeder Kopie des Images und in
   jedem Registry-Upload."
3. **Verbessern:** eine korrigierte Fassung schreiben:
   - `Dockerfile`: schlanke Basis, getrennte Bau- und Laufzeitstufe,
     Abhaengigkeiten vor dem Code kopieren, eigener Nutzer, `HEALTHCHECK`,
     `CMD` in Exec-Form
   - `.dockerignore`: was darf nicht ins Image?
   - `docker-compose.yml`: feste Version, Gesundheitspruefung mit Bedingung,
     Volume fuer die Modelldaten, Geheimnisse aus der Umgebung,
     Ressourcengrenzen, Neustartverhalten
4. **Cache erklaeren:** welche Schicht wird nach einer Aenderung am
   Anwendungscode neu gebaut, welche bleibt unberuehrt - und warum?

## Hinweise

- `OPENAI_API_KEY` in der vorgegebenen Datei ist ein Platzhalter. Entscheidend
  ist, dass ein Schluessel dort nichts zu suchen hat.
- Die Exec-Form von `CMD` (`["python", "alarmdienst.py"]`) sorgt dafuer, dass
  Signale beim Prozess ankommen; die Shell-Form nicht.
- Die freiwillige Ausfuehrung ist auch in einer Browsersandbox moeglich,
  zum Beispiel unter labs.play-with-docker.com.

## Kontrolle

Die Musterloesung nennt acht Maengel im `Dockerfile`-Umfeld und sechs in der
compose-Datei, dazu eine Beispielausgabe des Bauvorgangs.
