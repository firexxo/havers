# Analyzer Spec v1.9.8 ALPHA – Wireshark-Zuschauer, nicht Hot Path

## Grundsatz

Analyzer ist Zuschauer. Analyzer ist nicht im Hot Path.
Standard: AUS. Nur an, wenn Mensch mitlesen will.

## Was Analyzer macht

- Check: Ist KE-Zeile gültig? DOM vorhanden? ACT vorhanden? OBJ vorhanden?
- Roundtrip: Mensch -> KE -> Mensch. Bleibt Bedeutung gleich?
- Report: Token vorher / nachher, Latenz, AMBIG-Quote, UNSICHER-Quote, Fehlerliste.
- Viewer: Wie Wireshark, Paket für Paket, KE-Zeile für KE-Zeile, mit TEXT daneben.
- Fehler: Zeigt Fehler, löscht sie nicht. Fehler gehen ins Lernfile.

## Was Analyzer NICHT macht

- Analyzer entscheidet nicht, was richtig ist. Mensch entscheidet.
- Analyzer erfindet kein DOM.
- Analyzer bricht niemals AMBIG.
- Analyzer ersetzt nicht Wörterbuch.
- Analyzer ist kein Ersatz für Freigabe.

## Ablauf

1. Mensch schaltet Analyzer AN: `ANALYZER: ON`
2. Eingabe: Menschensprache
3. KS1: Mensch -> KE
4. Analyzer zeigt: Eingabe | KE | DOM-Check | AMBIG? | UNSICHER?
5. KS2: KE -> KE (optional Ziffern)
6. Analyzer zeigt: KE vorher | KE nachher | Gleich?
7. KS3: KE -> Mensch
8. Analyzer zeigt: KE | Ausgabe | Roundtrip gleich? | Token vorher / nachher
9. Report: Zusammenfassung, Fehler, Token, Latenz
10. Mensch schaltet Analyzer AUS: `ANALYZER: OFF`

## Beispiel Report

```
Eingabe: Der Rumpf des Schiffes muss repariert werden.
KE: DOM:SCHIFF | ACT:FIX | OBJ:RUMPF || TEXT: ...
DOM: OK
AMBIG: NEIN
UNSICHER: NEIN
Roundtrip: OK, Bedeutung gleich
Token vorher: FEHLT (Tokenizer fehlt)
Token nachher: FEHLT
Latenz: FEHLT
Fehler: 0
```

## OpenVINO Andockung für Analyzer

- Analyzer darf optional OpenVINO als Adapter nutzen, wenn neuronales Modell nötig ist.
- OpenVINO ist optionaler Zuschauer-Adapter, nicht Kern.
- Siehe OPENVINO_ANDOCKUNG_v1.9.8.md

## Bau-Hinweis für Programmierer

- Analyzer als separates Modul, nicht in KS1/KS2/KS3 eingebaut.
- Analyzer liest Log, schreibt Report, ändert keine KE-Zeile.
- Wenn Analyzer AUS, läuft Havers ohne Overhead.
- Log-Format: JSON-Lines, eine Zeile pro KE-Paket, mit Zeitstempel, DOM, ACT, OBJ, STATUS, TEXT.
