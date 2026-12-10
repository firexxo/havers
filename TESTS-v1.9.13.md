# TESTS v1.9.13 - Alle Faelle, Eingabe -> Soll
# Datei: TESTS-v1.9.13.md, in Root hochladen
# So testen: Python-Decoder oder Go-Kern nehmen, Eingabe eingeben, mit Soll vergleichen

## T1 - Alle 14 IDs
- E001 -> Termin, NullEins 00000001
- E002 -> Verschieben, 00000010
- E003 -> Fehler, 00000011
- E004 -> Bestätigung, 00000100
- E005 -> Unklar, 00000101
- E006 -> Pflege, 00000110
- E007 -> Freiheit, 00000111
- E008 -> Mensch entscheidet, 00001000
- E009 -> Nicht, 00001001
- E010 -> Montag, 00001010
- E011 -> Muss, 00001011
- E012 -> Werden, 00001100
- E013 -> Max, 00001101
- E014 -> Muster, 00001110

## T2 - Parser Deutsch -> IDs
- "Der Termin am Montag muss verschoben werden." -> [E001,E010,E011,E002,E012]
- "Der Termin am Montag muss nicht verschoben werden." -> [E001,E010,E011,E009,E002,E012]
- "Fehler, unklar." -> [E003,E005]
- "Kein Fehler, nicht unklar." -> [E009,E003,E009,E005] (2x E009 getrennt = erlaubt, jede negiert nächste ID)
- "Max Muster: Pflege, Freiheit." -> [E013,E014,E006,E007]
- "Max Muster: Keine Pflege, nicht Freiheit." -> [E013,E014,E009,E006,E009,E007]
- "Mensch entscheidet." -> [E008] (Phrase, Reihenfolge bleibt)
- "Fehler, Mensch entscheidet." -> [E003,E008]
- Unbekannt: "Hund" -> [UNBEKANNT:Hund] (nicht weglassen, nicht raten)

## T3 - Format + Validierung
- HaversFormat D01 C01 42 [E001,E002] -> H2|D01|C01|0042|E001,E002|PRÜF:55822af1ca7515e1|MENSCH=ENTSCHEIDET
- HaversFormat D01 C01 42 [] -> H2|D01|C01|0042|LEER|PRÜF:e73be16d57e21383|MENSCH=ENTSCHEIDET (LEER, nicht Doppel-||)
- HaversFormat D01 C01 42 [E009,E009] -> FEHLER: doppelte Negation E009,E009
- HaversFormat D01 C01 42 [E999] -> FEHLER: unbekannte ID E999
- HaversFormat D01 C01 10000 [E001] -> FEHLER: seq muss 0-9999 sein
- HaversFormat D01 C01 -1 [E001] -> FEHLER: seq muss 0-9999 sein
- HaversFormat D|01 C01 42 [E001] -> FEHLER: | oder , nicht erlaubt

## T4 - Decoder + Hash
- Decode Normal A (Bild01): H2|D01|C01|0001|E001,E010,E011,E002,E012|PRÜF:cfce95dcdb7c6310|MENSCH=ENTSCHEIDET -> ok True, Deutsch Termin, Montag, Muss, Verschieben, Werden
- Decode Umgekehrt A (Bild03): H2|D01|C01|0003|E001,E010,E011,E009,E002,E012|PRÜF:e33cbf7048f819ca|MENSCH=ENTSCHEIDET -> ok True, Deutsch Termin, Montag, Muss, Nicht, Verschieben, Werden
- Decode gefälschter Hash: H2|D01|C01|0042|E001,E002|PRÜF:0000000000000000|MENSCH=ENTSCHEIDET -> ok False, FEHLER: PRÜF-Hash falsch
- Decode ohne MENSCH=ENTSCHEIDET -> ok False, FEHLER
- Decode altes Leer-Format H2|D01|C01|0042||PRÜF:185fb3be835d8acb|MENSCH=ENTSCHEIDET -> ok True, ids [] (abwärtskompatibel, 1 Version)

## T5 - Umlaut / NFC / Teil B
- Bestätigung NFC vs NFD nach Normalisierung gleicher Hash: 5f900688c9a1b3d7
- Straße vs STRASSE: verschieden, ß bleibt ß, kein SS, kein Casefold
- Ä Ö Ü ß ẞ: Transport in UTF-8, NFC normalisiert, Bedeutung als ID nur E004 Bestätigung
- 123: Hash a665a45920422f9d, Zahlen sind Transport, keine IDs

## T6 - HMAC
- Ohne Secret: PRÜF = SHA256, nur Integrität, keine Auth
- Mit Secret "test-secret": HaversFormat D01 C01 42 [E001,E002] -> PRÜF:ddcbbe408bcc5e6f, Decode mit Secret ok True, ohne Secret ok False
- Secret gehört in Env HAVERS_SECRET, nie in Code oder GitHub

## T7 - Delta
- Delta [E001] -> [E001,E002] = [E002] (Zuwachs)
- DeltaEntfernt [E001,E002] -> [E001] = [E002] (Löschung, neu in v1.9.13)
