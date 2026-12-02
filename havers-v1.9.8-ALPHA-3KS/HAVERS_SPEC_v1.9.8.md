# Havers Spec v1.9.8 ALPHA

## 1. Grundidee

Ein zentrales Wörterbuch für Menschen. Eine zentrale KI-Sprache, die den Wörtern des Wörterbuchs folgt. Nachvollziehbar. Mensch kann mitlesen.

Havers ist KEINE Inference Engine. Havers ist Wörterbuch als Übersetzer + KE-Sprache + Protokoll.

## 2. KE-Sprache

Format:
`DOM:<DOMÄNE> | ACT:<AKTION> | OBJ:<OBJEKT> || TEXT: <Originalsatz>`

Optional:
`STATUS:<BESTÄTIGT|KANDIDAT|AMBIG|UNSICHER> | LANG:<de|en|zh|pt|ar> | SRC:<Quelle>`

Beispiele:
- Der Rumpf des Schiffes muss repariert werden.
  -> `DOM:SCHIFF | ACT:FIX | OBJ:RUMPF || TEXT: Der Rumpf des Schiffes muss repariert werden.`
- The doctor examines the patient.
  -> `DOM:ARZT | ACT:EXAMINE | OBJ:PATIENT || TEXT: The doctor examines the patient.`
- O carpinteiro conserta a mesa.
  -> `DOM:TISCHLER | ACT:FIX | OBJ:TISCH || TEXT: O carpinteiro conserta a mesa.`
- Bank ohne Domäne
  -> `STATUS:AMBIG | OBJ:BANK || TEXT: Bank`
  Regel: Ohne DOM nicht raten. Nicht SCHIFF-Bank, nicht GELD-Bank. Fragen.

## 3. Regeln – FEST

1. DOM ist Pflicht. Ohne DOM = AMBIG.
2. AMBIG = nicht raten. Fragen, nicht raten.
3. UNSICHER = Freigabe fehlt. Kein Satz mit UNSICHER wird als Anweisung ausgeführt.
4. KANDIDAT startet neu. Nur BESTÄTIGT zählt im Normalbetrieb.
5. Fehler bleiben sichtbar, werden nicht gelöscht. Lernfile dokumentiert Fehler + Korrektur + Quelle.
6. Wörterbuch ist klein und stabil. Lernfile ist separat für Fehler und Domänen.
7. Englisch ist Hauptsprache und Referenz. Deutsch ist zweite Sprache.
8. Alle Sprachen zeigen auf denselben KE-Code, nicht auf Englisch als Zwischenstufe.
9. In Bildern: Geometrie, Position, Relation, Perspektive nie komprimieren. Nur Farbe, Rauschen, Auflösung dürfen komprimiert werden, wenn Geometrie erhalten bleibt.
10. Faster, cheaper, fewer tokens, ohne Korrektheit zu opfern. Wenn nicht bewiesen, Compiler AUS.

## 4. 3-KS Architektur

### KS1 – Edge, Mensch zu KE
- Eingabe: Menschensprache.
- Ausgabe: KE-Sprache + TEXT.
- Ort: Handy, Rechner, eigener Server.
- Wörterbuch lokal gecacht: Hot Cache für häufige Wörter.
- Kosten: Nur eigene Rechner / Server Leistung für Übersetzung.

### KS2 – Arbeiter, KE zu KE
- Eingabe: KE-Sprache.
- Ausgabe: KE-Sprache.
- Kein Menschensprache-Overhead zwischen KS.
- Optional: Ziffern-Tool zwischen KS / Sub-Agenten, Standard AUS.
- Wenn Ziffern AN: KE-Codes werden als Ziffern übertragen, am Ende zurück in KE + TEXT für Mensch.

### KS3 – Antwort, KE zu Mensch
- Eingabe: KE-Sprache.
- Ausgabe: Menschensprache, Klartext zuerst, Code danach.
- Prüft: DOM vorhanden? AMBIG? UNSICHER? Freigabe?
- Wenn UNSICHER: Antwort = Freigabe fehlt, Frage stellen, nichts ausführen.

## 5. Analyzer – Zuschauer, nicht Hot Path

Siehe ANALYZER_SPEC_v1.9.8.md.
- Nur check, roundtrip, report.
- Standard AUS.
- Mensch kann optional mitlesen wie Wireshark.
- Analyzer darf niemals AMBIG brechen oder DOM erfinden.

## 6. Ziffern-Tool – Optional

- Standard AUS.
- Nur wenn gewünscht, zwischen KS / Sub-Agenten.
- Ziffern sind nur Codierung, keine neue Sprache.
- Mensch sieht immer KE + TEXT, nie nur Ziffern.

## 7. Wörterbuch und Lernfile

- Wörterbuch: klein, stabil, BESTÄTIGT.
- Lernfile: separat, Fehler, Domänen, KANDIDAT, Quellen, Datum.
- Domänen-Beispiele: SCHIFF, ARZT, TISCHLER, HAUS, FAMILIE, ELEKTRIZITÄT.
- Gleiches Wort, andere Domäne, andere Bedeutung: Arzt und Tischler können dasselbe Wort anders meinen. Domäne entscheidet.

## 8. Sprachen

- en – Englisch, Hauptsprache, Referenz.
- de – Deutsch, zweite Sprache.
- zh – Chinesisch, geplant.
- pt – Portugiesisch, Brasilien, Skelett in diesem Paket.
- ar – Arabisch, Ägypten, Skelett in diesem Paket.
- Weitere Sprachen nur nach Messlauf, nicht vorher.

## 9. OpenVINO – Andockung

Entscheidung: ANDOCKEN, nicht neu erfinden.
- OpenVINO ist Inference Engine für Intel-Hardware: Runtime, IR, NNCF, GenAI, OVMS.
- Havers ist Wörterbuch + KE-Sprache, keine Inference Engine.
- OpenVINO nur als optionaler, austauschbarer Analyzer-Adapter hinter Abstraktion.
- Kein eigenes IR, keine eigene Quantisierung für Wörterbuch, kein Intel-Lock-in als Kern.
- Vollbericht: openvino/OpenVINO_vs_Havers_Report.md

## 10. Messung – Fair

Siehe MESSPLAN_v1.9.8.md.
- 100 / 110 Nachrichten Loop.
- Echter Tokenizer, nicht Zeichen / 4.
- Drei Varianten: Kurzes Deutsch, Havers-Light mit Referenzen, altes volles Havers.
- Kriterium: 30 % Netto Token nach Parser, Validator, Registry, Cache, Rückfragen. Gleiche oder bessere Fehlerquote. Menschlich lesbares Log.
- Sonst Compiler AUS.

## 11. Test – 3-KS

Siehe tests/TEST_3KS_KOPIERTEXT_v1.9.8.md
- Test mit 3 KS, nicht mit 1 KS allein.
- Fremdtests: Fehler von mehreren fremden KIs auf einmal sammeln, vergleichen, dann ein SammelFix. Nicht eine Version pro Fehler, sonst Version 1800.
- Größere Schritte, nicht ein Schritt vor, zwei zurück.
- Vor Änderungen: Diskussion Recht, Programmierung, Netzwerk, Protokoll, Anwendung, Mensch + mindestens 10 KI-Perspektiven, kritische Augen Phase 6, Elon Musk als Sub-Agent Denken.

## 12. Recht und Geschäft

Siehe recht/ und GESCHAEFTSMODELL_HINWEIS_v1.9.8.md
- Havers allein macht nichts gesetzeskonform. Nur Nachvollziehbarkeit / Audit kann helfen, kein Konformitätsversprechen.
- Forschung, offen, 0 Euro, kein Verkauf, kein Vertrag, bis fertig und bereit für Firmen.
- Familie und Haus schützen. Kein rechtlicher Rat in diesem Paket.
- Später: Modell für Firmen und besondere Personen mit Wörterbuch, wenn fertig und messbar.

## 13. Versionen

v1.8 FEST bleibt unangetastet. Dieses Paket ist v1.9.8 ALPHA. Nicht für Firmen. Nicht zum Verkauf.
