# Messplan Havers v1.9.8 ALPHA – Fairer Messlauf

## Ziel
Beweisen oder widerlegen: 30 % Netto Token-Ersparnis nach allen Kosten, bei gleicher oder besserer Fehlerquote, menschlich lesbar.

## Status
- Belegte Ersparnis: 0 %
- Netto-Ersparnis: FEHLT
- Fehlerquote: FEHLT
- Tokenizer: FEHLT
- Goldstandard: FEHLT
- Messlauf: FEHLT
Alle Zahlen mit FEHLT sind ehrlich fehlend, nicht 0 als Messwert.

## Netto-Formel
Netto % = 1 - (T_KE + T_Overhead + T_Rückfragen) / T_DE-Baseline

- T_DE-Baseline: Token für direktes Deutsch, gleiches Modell, gleicher Tokenizer.
- T_KE: Token für KE-Zeile.
- T_Overhead: Token für Parser, Validator, Registry, Cache, Analyzer, wenn an.
- T_Rückfragen: Token für Rückfragen bei AMBIG / UNSICHER.
- TEXT-Feld mitzählen, sonst ist Ersparnis geschönt.
- Gleicher Tokenizer, gleiche Modellversion, sonst kein Vergleich.

Beispiel Rechnung (zur Formel-Prüfung, kein Messwert):
- Baseline 100 Token, KE 60, Overhead 5, Rückfragen 5 -> Netto 30 %
- Baseline 100 Token, KE 60, Overhead 5, Rückfragen 30 -> Netto 5 %
- Wenn Rückfragen hoch, kann Netto negativ werden.

## Drei Varianten für Test
1. Kurzes Deutsch – direkt, ohne Havers.
2. Havers-Light mit Referenzen – KE mit Referenzen, TEXT gekürzt.
3. Altes volles Havers – KE + voller TEXT.
Vergleich nur, wenn gleiche Aufgabe, gleiche Sätze, gleiche Modellversion.

## Goldstandard – 100 Sätze
- 100 feste Sätze, Deutsch und Englisch, mit und ohne DOM.
- 50 mit DOM, 50 ohne DOM.
- Blind Hin und Rück: Mensch -> KE -> Mensch.
- Messen: DOM-Treffer, UNSICHER-Rate, AMBIG-Rate, Fehlübersetzungen, Tokenzahl mit festem Tokenizer.
- Siehe tests/TEST_100_SAETZE_v1.9.8.md

## Loop-Test 100 / 110 Nachrichten
- 100 / 110 Nachrichten Loop, alle 3 KS: KS1 zu KS2 zu KS3.
- Echter Tokenizer, nicht Zeichen / 4.
- Drei Varianten: Kurzes Deutsch, Havers-Light mit Referenzen, altes volles Havers.
- Kriterium: 30 % Netto, gleiche oder bessere Fehlerquote, menschlich lesbares Log.
- Sonst Compiler AUS.

## Was wird noch gemessen?
- Latenz: 100 feste Sätze lokal gegen REST gegen gRPC, p50 und p95.
- Verständlichkeit: 30 mehrdeutige Sätze, je 10 Laien, Anteil korrekt als AMBIG erkannt + Anteil, die Havers-Ausgabe ohne Hilfe richtig erklären.
- Sicherheit: 20 vergiftete KANDIDAT-Einträge + 20 Injection-Sätze, Ziel 0 durchgelassen.
- Hardware: 100 Sätze auf Intel-CPU, ARM-CPU, Intel-NPU, Latenz, Watt an Steckdose, Fehlerrate.
- Ökonomie: Fester Korpus, Deutsch direkt gegen Deutsch zu Havers-KE, Tokens, Latenz, AMBIG- / UNSICHER-Rate, Pflege-Stunden, erst dann Euro-Rechnung.

## Chart-Regel
Kein Chart mit 62 % ohne Goldstandard, ohne Tokenizer-Pinning, ohne Overhead.
Ein Chart ohne diese Angaben ist Behauptung, kein Beleg.
