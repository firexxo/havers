# Havers v1.9.8 ALPHA – 3-KS Testpaket

**Status: ALPHA – Testpaket, nicht fertig, nicht für Firmen, nicht zum Verkauf.**
**Forschungsphase, 0 Euro, kein Vertrag, kein Verkauf.**
**v1.8 bleibt FEST und wird nicht überschrieben. Dieses Paket ist separat.**

## Was ist Havers?

Havers ist ein gemeinsames, zentrales Wörterbuch als Sprache für Menschen und KI-Systeme.
Ziel: schneller, günstiger, menschlich lesbar, nachvollziehbar.

- Mensch spricht Deutsch / Englisch / später Chinesisch, Portugiesisch (Brasilien), Arabisch (Ägypten).
- Wörterbuch auf Handy / Rechner / eigenem Server übersetzt in KE-Sprache.
- KE-Sprache geht zwischen KI-Systemen (KS), KE zu KE.
- Mensch kann jederzeit mitlesen. Fehler bleiben sichtbar, werden nicht gelöscht.
- Wörterbuch ist klein und stabil. Lernfile ist separat für Fehler und Domänen.
- Doktor und Tischler können mit demselben Wort etwas anderes meinen. Domäne entscheidet.
- In Bildern wird Geometrie, Position, Relation, Perspektive nie komprimiert.

## Architektur in diesem Paket

| Schicht | Funktion | Standard |
|---|---|---|
| KS1 – Edge, Mensch zu KE | Wörterbuch übersetzt Menschensprache in KE | AN, Wörterbuch |
| KS2 – Arbeiter, KE zu KE | Reine Havers-Sprache zwischen KI-Systemen | AN, ohne Ziffern |
| KS3 – Antwort, KE zu Mensch | Übersetzt KE zurück in Menschensprache, Klartext zuerst, Code danach | AN, Freigabe-Regel aktiv |
| Analyzer | Nur check, roundtrip, report, Zuschauer | AUS, nur wenn Mensch mitlesen will |
| Ziffern-Tool | Codiert KE-Codes zwischen KS und Sub-Agenten | AUS, nur wenn gewünscht |

## KE-Sprache – Beispiel

Eingabe: Der Rumpf des Schiffes muss repariert werden.
Ausgabe: `DOM:SCHIFF | ACT:FIX | OBJ:RUMPF || TEXT: Der Rumpf des Schiffes muss repariert werden.`

Regeln:
- DOM ist Pflicht. Ohne DOM gilt STATUS:AMBIG. Nicht raten ist die Regel, kein Bug.
- UNSICHER bedeutet: Freigabe fehlt bis Klärung. Kein Satz mit UNSICHER wird als Anweisung ausgeführt.
- Neuer Eintrag startet als KANDIDAT. Nur BESTÄTIGT zählt im Normalbetrieb.
- Englisch ist Hauptsprache und Referenz. Deutsch ist zweite Sprache.
- Alle Wörterbücher zeigen auf denselben KE-Code, nicht auf Englisch als Zwischenstufe.

## Was ist in diesem Paket?

- HAVERS_SPEC_v1.9.8.md – komplette Spec
- WOERTERBUCH_EN_DE_v1.9.8.csv + .md – Wörterbuch Englisch / Deutsch
- LERNFILE_v1.9.8.md – Lernfile, Fehler bleiben sichtbar
- ANALYZER_SPEC_v1.9.8.md – Analyzer als Wireshark-Zuschauer, nicht im Hot Path
- OPENVINO_ANDOCKUNG_v1.9.8.md – OpenVINO Entscheidung: Andocken, nicht neu erfinden
- MESSPLAN_v1.9.8.md – Fairer Messlauf, Netto-Formel, Goldstandard FEHLT
- SAMMELFIX_v1.9.8_ENTWURF.md – SammelFix aus 4 Fremdtests, 37 Fehler, Perplexity nicht ausführbar
- TEST_3KS_KOPIERTEXT_v1.9.8.md – Copy-Paste Test für fremde KIs, 3-KS
- TEST_100_SAETZE_v1.9.8.md – 100 feste Sätze für Messlauf
- RECHT_HINWEIS_v1.9.8.md – Recht, EU AI Act, kein Konformitätsversprechen
- GESCHAEFTSMODELL_HINWEIS_v1.9.8.md – Forschung, kein Verkauf jetzt
- NAECHSTE_SPRACHEN_PT_AR_v1.9.8.md – Skelett Portugiesisch Brasilien + Arabisch Ägypten
- GITHUB_UPLOAD_ANLEITUNG.md – So lädst du das Paket hoch, ohne v1.8 zu überschreiben
- openvino/OpenVINO_vs_Havers_Report.md – Vollständiger OpenVINO Bericht

## Was ist noch NICHT belegt?

- Belegte Ersparnis: 0 %
- Netto-Ersparnis: FEHLT
- Fehlerquote: FEHLT
- Tokenizer: FEHLT
- Goldstandard: FEHLT
- Messlauf: FEHLT

Ziel: 30 % Netto nach Parser, Validator, Registry, Cache, Rückfragen. Wenn nicht bewiesen, Compiler AUS.
Alle Zahlen mit FEHLT sind ehrlich fehlend, nicht 0 als Messwert.

## Versionen

- v1.8 = FEST, nicht anfassen.
- v1.9 = ENTWURF
- v1.9.1 = Rule-3-Fix
- v1.9.5 = SammelFix aus 6 Fremdtests
- v1.9.6 = Korrigiert nach eigenem Retest, alte Version nicht hochladen
- v1.9.7 ALPHA = Testpaket, nicht bereit für Firmen, nicht zum Verkauf
- v1.9.8 ALPHA = Dieses Paket, 3-KS, Testpaket, nicht bereit für Firmen, nicht zum Verkauf
- v2.0 mit 100 Einträgen = NICHT hochgeladen, NICHT testen

## Upload

Dieses ZIP nicht per WeTransfer vom Assistenten hochladen lassen – Assistent kann das nicht.
Siehe GITHUB_UPLOAD_ANLEITUNG.md. Du lädst selbst hoch auf GitHub firexxo/havers, Branch main, neuer Ordner v1.9.8-ALPHA-3KS.

