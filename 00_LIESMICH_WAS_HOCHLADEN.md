# Havers v1.8 - Was du hochladen sollst
Version: v1.8 FESTGEHALTEN 2026-11-29
Hauptgedanke: Ein zentrales Wörterbuch für Menschen, eine zentrale KI Sprache die den Wörterbuch Wörtern folgt, zurück verfolgbar, Mensch kann mitlesen. Cache häufige Wörter lokal. Sprache lernt ohne viele Token. Fehler bleiben sichtbar. Wörterbuch klein, Lerndatei getrennt.

## 1. Für GitHub hochladen - alle Dateien in diesem Paket
- README.md -> ins Hauptverzeichnis von GitHub
- dict/HAVERS_DICT_v1.8.json -> in Ordner dict/
- learn/HAVERS_LEARN_v1.8.json -> in Ordner learn/
- tests/HAVERS_NORMAL_HART_TEST_v1.8.md -> in Ordner tests/
- HAVERS_v1.8_FESTGEHALTEN.md -> ins Hauptverzeichnis, als Nachweis dass v1.8 fest ist
- HAVERS_Sprache_v1.8_WOERTERBUCH_LERNDATEI_GETRENNT.md -> Doku für Trennung

## 2. Für Tests mit anderen KIs hochladen - nur diese 3 Dateien
Wenn du andere KIs testen willst, lade nur diese 3 hoch, mehr brauchen sie nicht:
1) dict/HAVERS_DICT_v1.8.json
2) learn/HAVERS_LEARN_v1.8.json
3) tests/HAVERS_NORMAL_HART_TEST_v1.8.md
Plus diesen Prompt dazu:
---
Du bist Test KI für Havers v1.8.
Regeln: Wörterbuch ist Kern, klein, stabil. Lerndatei ist Fehler + Domänen, nur laden wenn Domäne aktiv ist, Lazy Load.
DOM Tag einmal pro Absatz, z.B. [DOM:SCHIFF] Rumpf = Schiffsrumpf.
Bilder: SHAPE + POS + RELATION + VIEW sind Pflicht, Geometrie nie wegkürzen.
Fehler bleibt sichtbar, nicht löschen.
Löse jetzt Mittel Test 5 Aufgaben und Hart Test 5 Aufgaben aus der Test Datei, gib Havers Code, Mensch Übersetzung, Token, bestanden ja/nein.
---

## 3. Für DeepL später - nicht jetzt hochladen
DeepL Ergebnis kommt später als v1.9 Branch, nicht in v1.8 ändern.

## Dateien Übersicht
- dict: Wörterbuch, Kern, 1 Wort 1 Kern 1 Beispiel, keine Fehler
- learn: Lerndatei, Fehler Schnauze, Domänen MED HOLZ SCHIFF
- tests: Mittel 5/5, Hart 5/5, Kosten 62% unter Deutsch, 55.3% unter Linguine
- examples: Song positiv, Bild Test

## Kosten zum Merken
- Deutsch 1.00 Euro / 1000 Nachrichten
- Linguine 0.85 Euro
- Havers v1.8 0.38 Euro
