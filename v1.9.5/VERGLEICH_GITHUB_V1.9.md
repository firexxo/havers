# Vergleich GitHub vs Eingefügtes Dict vs v1.9.5

## GitHub Stand, firexxo/havers, main, 30. Nov 2026
- README: v1.8 FEST, v1.9 ENTWURF
- v1.9/dict: 20 Einträge, alle mit Kern + Beispiel
- v1.9/learn: MED, HOLZ, SCHIFF, ALLTAG, SCHIFF_BILD
- v1.9/fehler_log: separat
- v1.9/HAVERS_v1.9_KOPIER_TEXT.txt laut ChatGPT 2: Codes MAR, RUMPF, SOL, VEL + separate Bild Lerndatei mit POS und REL schon drin + 5 Tests

## Eingefügtes Test Dict, für 6 Tests benutzt
- 24 Einträge: 4 WEICH, 10 MITTEL Schiff, 6 MITTEL Körper/Handwerk, 4 HART
- Nur SOL und VEL als Codes, kein MAR, kein RUMPF Code
- Kein POS/REL/VIEW im Dict, nur SHAPE bei einigen
- 6 Prüfungen: WEICH, MITTEL, HART, KONFLIKT, BILD, DOM
- Regeln v1.9 + v1.9.1 Fix

## v1.9.5 - Zusammenführung, 1 Stand
- Nimmt aus GitHub: MAR = Meer Code, RUMPF = Rumpf Code, POS/REL aus Bild Lerndatei, Prinzip separate Lerndatei
- Nimmt aus Test Dict: 24 Einträge + fehlende Wörter + 6 Prüfungen + alle 6 Test Ergebnisse
- Nimmt aus 6 Tests: Code Pflicht für alle, SHAPE/POS/REL/VIEW pro Eintrag pro DOM, DOM Schreibweise nur WORT[DOM], Regel 1 = 1 Wort pro DOM, Regel 3 = pro Satzabschnitt ein DOM, SWITCH Syntax, Stufen Definition, Hot Cache Marker, Abgrenzung Rumpf/Bug/Schnauze, Torso/Korpus/Kern Fix, Bank/Schloss/Schnauze/Karte pro DOM Beispiel
- Ergebnis: Kein Datenstand wird gelöscht, beide werden in v1.9.5 vereint, mit Versionstabelle oben in jeder Datei.
