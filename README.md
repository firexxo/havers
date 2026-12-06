# HAVERS Komplett-Paket - KI = früher KE, überall geändert - 1:1 kopierbar

## Wichtig: KE = KI
Im kompletten Verlauf wurde KE zu KI geändert.
- Ordner: Havers/KE -> Havers/KI
- Datei: test_ke_copypaste.py -> test_ki_copypaste.py
- Code: ke_dir -> ki_dir, ke_path -> ki_path, KE-Ordner -> KI-Ordner, KE-Test -> KI-Test
- Alles andere bleibt gleich, nur der Name ist jetzt KI, weil KI = Künstliche Intelligenz klarer ist als KE.

## 1:1 kopieren - so geht es
1. Diese Zip entpacken
2. Den ganzen Ordner so wie er ist kopieren, nichts umbenennen, nichts weglassen
3. In dein Projekt einfügen, z.B. als Ordner HAVERS_Komplett
4. Dann testen:
   python Havers/KI/test_ki_copypaste.py
   python tests/test_havers.py
5. Auf Windows sollten TEST 3 und TEST 4 auf PASS gehen, weil Display da ist.

## Idee - Hybrid
- Kern (wiederkehrend, bei jeder Nachricht): Go - schnell, stabil
  1. ID -> Deutsch
  2. Delta (nur was neu ist, Duplikate nur 1x)
  3. Prüf-Hash
  4. Null-Eins
- Rest (anpassbar): Python - Deutsch-lesbar
  Wörterbuch, Decoder (Mensch sieht immer Deutsch), 3x-Regel, Logik
- C: Nur Ausnahme, nur 1 Funktion (Hash), nur wenn Messung beweist, dass Go zu langsam ist.

## Regeln
- Mensch entscheidet immer, Mensch sieht immer Deutsch, MENSCH=ENTSCHEIDET
- Einfach > vollständig
- Forschung, 0 Euro, offen, kein Produkt, kein Verkauf
- Frank entscheidet, andere KIs sind Berater
- Kein Ja und Amen: Wenn was falsch ist, sagen wir es

## Alle Dateien - komplett
- Havers/KI/havers.py - Python Rest
- Havers/KI/test_ki_copypaste.py - KI-Test
- Havers/Wörterbuch/worterbuch.json - Wörterbuch D01, E001-E008
- Havers/Testprotokoll/Kunstbild_Test.md - Kunstbild-Test 4 Durchläufe, 31/32
- Havers/Testprotokoll/Testprotokoll.md - Protokoll
- Havers/Fehler-Log/fehler_log.md - Alle Fehler und Fixes
- Havers/Bilder/README_Bilder.md - Wo Kunstbilder hinkommen
- Havers/README_UPLOAD.md - Upload Anleitung
- Havers/README_UPLOAD2.md - Upload Anleitung 2
- go_kern/main.go - Go Kern, 4 Funktionen
- go_kern/go.mod - Go Modul havers-kern
- c_kern/hash.c - C Ausnahme, nur Hash
- c_kern/README_C.md - C nur Ausnahme
- tests/test_havers.py - 6 Python Tests
- tests/README_tests.md - Tests Anleitung
- Bilder/README.md - Bilder Ordner
- dict/README.md - dict Ablage
- examples/beispiel_1.md - Beispiel
- learn/lernen.md - Mensch lernt mit, 3x-Regel
- Copypaste_Text_fuer_Gemini.txt - Copypaste Prompt, mit Mensch entscheidet
- README.md - Diese Datei

## Kunstbild-Test
Siehe Havers/Testprotokoll/Kunstbild_Test.md - 4 Durchläufe, 31/32 Punkte bisher.
