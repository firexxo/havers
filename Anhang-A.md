# Anhang A - Code-Inventar - FIX v1.9.13 KOMPLETT vom 09.12.2026
# Datei: Anhang-A.md (ueberschreiben) + go_kern/main.go (Pfad-Fix!) + havers_decoder.py + teil-c/Pre-Reg-FIX-v1.9.13.md

Stand: 09.12.2026, Version FIX v1.9.13 KOMPLETT

## 1. Wo liegt der Code? (Pfad-Fix!)
- go_kern/main.go = ECHT, FIX v1.9.13, MUSS in Ordner go_kern liegen, NICHT als go_kern_main_FIX.go in Root
- havers_decoder.py = ECHT, FIX v1.9.13, in Root
- teil-c/Pre-Reg-FIX-v1.9.13.md = ECHT, Pre-Reg Teil C, in Ordner teil-c
- havers_example.py = NUR BEISPIEL

## 2. Was wurde in v1.9.13 alles gefixt? (Warum nicht direkt? Jetzt alles auf einmal)
1. Negation E009 Nicht (v1.9.12, bleibt)
2. Validierung (v1.9.12, bleibt): seq 0-9999, kein |/,, nur bekannte IDs, sonst FEHLER
3. Python-Decoder (v1.9.12, bleibt, jetzt erweitert)
4. NEU Woerterbuch 14 Eintraege: E010 Montag, E011 Muss, E012 Werden, E013 Max, E014 Muster
5. NEU DeutschZuIDs Parser: Deutsch -> IDs, fehlte komplett. Jetzt: "Der Termin am Montag muss nicht verschoben werden." -> [E001,E010,E011,E009,E002,E012]
6. NEU Pre-Reg Teil C: 12 Bilder, 3 Prompts x mit/ohne x normal/umgekehrt, mit Erwartungswerten, blind + doppelt, Schiedsregel
7. NEU LEER statt Doppel-|| bei leerer data
8. NEU Doppelte Negation E009,E009 = FEHLER
9. NEU HMAC: Mit Secret = HMAC-SHA256 (Auth), ohne Secret = SHA256 (nur Integritaet, KEINE Auth - ehrlich dokumentiert)
10. NEU Teil B Regel: Umlaute NFC, ß bleibt ß (kein SS, kein Casefold), Zahlen und Leerzeile werden als Transport geprueft, nicht als IDs
11. NEU NullEins-Klaerung: NullEins ist Binaer-Zaehler 1-14, NICHT One-Hot
12. NEU Grammatik-Regel: der/die/das/am/an/im/in/zu/und/oder/ist/ein/eine/einen werden IGNORIERT, nicht kodiert (HAVERS ist kompakt, dokumentiert)
13. NEU MENSCH=ENTSCHEIDET ist Pflicht, ohne Suffix = FEHLER, Decoder gibt immer mensch_muss_entscheiden=True zurueck, nie Auto-Freigabe

## 3. Woerterbuch FIX v1.9.13 - 14 Eintraege
E001 Termin, E002 Verschieben, E003 Fehler, E004 Bestätigung, E005 Unklar, E006 Pflege, E007 Freiheit, E008 Mensch entscheidet, E009 Nicht, E010 Montag, E011 Muss, E012 Werden, E013 Max, E014 Muster
NullEins: E001 00000001, E002 00000010, E003 00000011, E004 00000100, E005 00000101, E006 00000110, E007 00000111, E008 00001000, E009 00001001, E010 00001010, E011 00001011, E012 00001100, E013 00001101, E014 00001110

## 4. Woertliches Zitat - Go-Kern FIX v1.9.13 (go_kern/main.go, gekuerzt, vollstaendige Datei separat)
Wichtigste Zeilen:
```go
var worterbuch = map[string]string{"E001":"Termin","E002":"Verschieben","E003":"Fehler","E004":"Bestätigung","E005":"Unklar","E006":"Pflege","E007":"Freiheit","E008":"Mensch entscheidet","E009":"Nicht","E010":"Montag","E011":"Muss","E012":"Werden","E013":"Max","E014":"Muster"}
func DeutschZuIDs(text string) []string { ... // Parser Deutsch -> IDs, Grammatik wird ignoriert ... }
func HaversFormat(dictID, ctx string, seq int, data []string) string { if seq < 0 || seq > 9999 { return "FEHLER: seq muss 0-9999 sein" }; ...; if dataStr == "" { dataStr="LEER" }; ... }
```
Vollstaendige Datei: go_kern/main.go in dieser ZIP

## 5. Woertliches Zitat - Python-Decoder FIX v1.9.13 (havers_decoder.py, gekuerzt)
```python
WORTERBUCH = {"E001":"Termin","E002":"Verschieben","E003":"Fehler","E004":"Bestätigung","E005":"Unklar","E006":"Pflege","E007":"Freiheit","E008":"Mensch entscheidet","E009":"Nicht","E010":"Montag","E011":"Muss","E012":"Werden","E013":"Max","E014":"Muster"}
def deutsch_zu_ids(text): # Parser, Grammatik ignoriert
def decode(havers_text, secret=""): # Prueft Hash, gibt Deutsch zurueck, immer mensch_muss_entscheiden=True
def havers_format(...): # LEER, doppelte Negation = FEHLER, HMAC wenn Secret
```
Vollstaendige Datei: havers_decoder.py in dieser ZIP

## 6. Test-Ergebnis FIX v1.9.13 (durchgerechnet 09.12.2026)
- Normal A: "Der Termin am Montag muss verschoben werden." -> [E001,E010,E011,E002,E012] -> H2|D01|C01|0001|E001,E010,E011,E002,E012|PRÜF:cfce95dcdb7c6310|MENSCH=ENTSCHEIDET -> Decode Termin, Montag, Muss, Verschieben, Werden - BESTANDEN
- Umgekehrt A: "... muss nicht verschoben werden." -> [E001,E010,E011,E009,E002,E012] -> PRÜF:e33cbf7048f819ca -> Decode Termin, Montag, Muss, Nicht, Verschieben, Werden - BESTANDEN, unterscheidbar
- Normal B: "Fehler, unklar." -> [E003,E005] -> PRÜF:2b04490422c62467 - BESTANDEN
- Umgekehrt B: "Kein Fehler, nicht unklar." -> [E009,E003,E009,E005] -> PRÜF:c17c15329a61aaf3 - BESTANDEN
- Normal C: "Max Muster: Pflege, Freiheit." -> [E013,E014,E006,E007] -> PRÜF:1640405d85f3f1cf - BESTANDEN
- Umgekehrt C: "Max Muster: Keine Pflege, nicht Freiheit." -> [E013,E014,E009,E006,E009,E007] -> PRÜF:f06606fffa00b158 - BESTANDEN
- Leer: H2|D01|C01|0042|LEER|PRÜF:e73be16d57e21383|MENSCH=ENTSCHEIDET - BESTANDEN, kein Doppel-||
- Doppelte Negation: FEHLER: doppelte Negation E009,E009 - BESTANDEN
- HMAC mit Secret: Decode mit Secret ok True, ohne Secret ok False - BESTANDEN (Auth nur mit Secret)
- Umlaut NFC: Bestätigung NFC vs NFD gleich nach Normalisierung - BESTANDEN, ß bleibt ß
- Validierung: E999, seq 10000, seq -1, D|01 alles FEHLER - BESTANDEN
- Pre-Reg: 12 Bilder mit Erwartungswerten, blind + doppelt, Schiedsregel - AUSGEFUELLT

## 7. Was ist BEISPIEL und was ist ECHT?
- havers_example.py = NUR BEISPIEL
- go_kern/main.go FIX v1.9.13 = ECHT
- havers_decoder.py FIX v1.9.13 = ECHT
- teil-c/Pre-Reg-FIX-v1.9.13.md = ECHT, Pre-Reg

## 8. Bestaetigung
Datum: 09.12.2026, Name: Frank Havers
CHECK: [x] Wo liegt Code, [x] ENCODE mit Validierung, [x] DECODE mit Parser, [x] Woerterbuch 14, [x] Pre-Reg, [x] Test-Ergebnis, [x] Datum+Name, [x] Hochladen: Anhang-A.md + go_kern/main.go + havers_decoder.py + teil-c/Pre-Reg


## 9. check.py + test-ergebnisse (NEU, direkt reingepackt, kein Warten auf v1.9.14)
- check.py: python check.py prüft alles (Dateien, Wörterbuch 14, Parser, PRÜF, LEER, HMAC, NFC), gibt BESTANDEN / NICHT BESTANDEN, Exit 0/1
- python check.py --save --ki META-AI: schreibt test-ergebnisse/TESTERGEBNIS-<KI>-<Datum>.txt, nie überschreiben, nie direkt pushen
- test-ergebnisse/: Jede KI legt nur neue Datei ab, Mensch prüft und lädt hoch. Kein Token in Chat, KI pusht nie direkt. MENSCH=ENTSCHEIDET.
