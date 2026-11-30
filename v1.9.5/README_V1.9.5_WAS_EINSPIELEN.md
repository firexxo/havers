# Havers v1.9.5 - EINE Ausbesserung für ALLE 6 Tests
# ChatGPT 1 + Claude + DeepSeek + Perplexity + Chatonai + ChatGPT 2
# Nicht pro Test eine Version, sondern 6 Tests sammeln, vergleichen, dann 1x fixen.

## Was gelernt aus 6 Tests
- ChatGPT 1: 3 von 24 fehlerfrei, 34 Punkte, streng
- Claude: 0 von 24 streng, 5 nur Code/Tag Lücke, 25 Fehler + 8 Konflikte
- DeepSeek: 0 von 24 streng, 21 Fehler + 7 Konflikte, Mitlesbar Ja nach Ergänzung
- Perplexity: 0 von 24 streng, 10 von 24 nur Kern/Beispiel/DOM, 37 Fehler + 10 Konflikte
- Chatonai: 0 von 24 streng, 10 von 24 nur Kern/Beispiel/DOM, 37 Fehler + 10 Konflikte
- ChatGPT 2: 23 von 24 wenn man nur Auflistung zählt, 11 Fehler + 5 Konflikte, aber ohne Regel 4 gezählt
- Einigkeit 6 von 6: Code fehlt, SHAPE fehlt, POS/REL/VIEW fehlen, DOM fehlt, SWITCH fehlt, Beispiele pro DOM fehlen, Korpus SPRACHE fehlt, Rumpf zu allgemein, Warnung Bug/Schnauze einseitig
- Unterschied: Zählweise. 23 von 24 zählt Auflistung, 0 von 24 zählt Vollständigkeit pro DOM. Für Havers zählt Vollständigkeit pro DOM.
- Wichtigster neuer Befund ChatGPT 2: 2 Datenstände. Eingefügtes Dict vs GitHub Datei weichen ab. Vorher abgleichen, sonst fixen wir Fehler die schon gefixt sind.

## GitHub Vergleich - Stand 30. Nov 2026, firexxo/havers, main
- README: v1.8 FEST auf main, v1.9 ENTWURF, v1.9/dict 20 Einträge alle mit Kern+Beispiel, v1.9/learn MED HOLZ SCHIFF ALLTAG SCHIFF_BILD, v1.9/fehler_log separat
- GitHub Datei v1.9/HAVERS_v1.9_KOPIER_TEXT.txt laut ChatGPT 2: enthält MAR, RUMPF, SOL, VEL als Codes + separate Bild Lerndatei mit POS und REL schon drin + 5 Tests statt 6
- Eingefügtes Test Dict: 24 Einträge, nur SOL und VEL als Codes, kein POS/REL im Dict, 6 Prüfungen, kein MAR, kein RUMPF Code, kein separates Bild
- v1.9.5 löst das so: BEIDE Stände zusammenführen, nicht einen löschen.
  MAR = Meer Code aus GitHub übernehmen.
  RUMPF = Rumpf Code aus GitHub übernehmen.
  POS/REL aus GitHub Bild Lerndatei übernehmen und in Dict pro Eintrag schreiben.
  24 Einträge aus Test Dict übernehmen.
  6 Prüfungen aus Test Dict übernehmen.
  Ergebnis: 1 Stand v1.9.5, mit Versionstabelle.

## WAS EINPIELEN - Reihenfolge
1. NICHT v1.8 überschreiben. v1.8 bleibt FEST.
2. NICHT v1.9 überschreiben. v1.9 bleibt ENTWURF wie er ist.
3. NEUEN Ordner v1.9.5/ auf GitHub anlegen, genau wie in dieser ZIP:
   v1.9.5/dict/HAVERS_v1.9.5_DICT.txt
   v1.9.5/learn/HAVERS_v1.9.5_LERNDATEI.md
   v1.9.5/regeln/HAVERS_v1.9.5_REGELN.md
   v1.9.5/tests/HAVERS_v1.9.5_SAMMELTEST_FUER_FREMDE_KIs.txt
   v1.9.5/VERGLEICH_GITHUB_V1.9.md
4. README.md auf GitHub: Zeile v1.9.5 dazu, nicht v1.9 ändern. Text: v1.9.5 = SammelFix aus 6 Fremd Tests, 1 Ausbesserung, soll 5/5 bestehen.
5. Danach neuen Sammel Test für v1.9.5 mit allen KIs machen, wieder sammeln, wieder vergleichen, dann erst v1.9.6, nicht vorher.

## Versionstabelle verbindlich
- v1.8 FEST, nicht ändern
- v1.9 ENTWURF, GitHub 20 Einträge + MAR RUMPF SOL VEL + Bild Lerndatei POS/REL + 5 Tests
- v1.9.1 Nur Regel 3 Fix: DOM einmal pro Satzabschnitt, SWITCH Ausnahme
- v1.9.2 ChatGPT 1, 34 Punkte
- v1.9.3 ChatGPT 1 + Claude, 25+8 dazu
- v1.9.4 ChatGPT + Claude + DeepSeek, 4 Rest Punkte
- v1.9.5 ChatGPT 1 + Claude + DeepSeek + Perplexity + Chatonai + ChatGPT 2, EINE Ausbesserung für alle 6, 2 Datenstände zusammengeführt
- v2.0 NOCH NICHT hochgeladen, 100 Einträge, nicht testen bis hochgeladen
