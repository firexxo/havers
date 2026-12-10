# TESTPROTOKOLL v1.9.13 - Leere Vorlage, nach Test ausfuellen
# Datei: TESTPROTOKOLL-v1.9.13.md, in Root hochladen
# Nicht die SIMULATION ueberschreiben. Nur echten Lauf hier eintragen.

Datum: ____
Name: Frank Havers
Version: FIX v1.9.13 KOMPLETT
Commit auf GitHub: ____

| Test | Eingabe | Ist | Soll | PRÜF | OK / Fehler |
|---|---|---|---|---|---|
| T1 E001-E014 | | | | | |
| T2 Parser A normal | Der Termin am Montag muss verschoben werden. | | [E001,E010,E011,E002,E012] | | |
| T2 Parser A umgekehrt | Der Termin am Montag muss nicht verschoben werden. | | [E001,E010,E011,E009,E002,E012] | | |
| T2 Parser B | Fehler, unklar. | | [E003,E005] | | |
| T2 Parser B umgekehrt | Kein Fehler, nicht unklar. | | [E009,E003,E009,E005] | | |
| T2 Parser C | Max Muster: Pflege, Freiheit. | | [E013,E014,E006,E007] | | |
| T2 Parser C umgekehrt | Max Muster: Keine Pflege, nicht Freiheit. | | [E013,E014,E009,E006,E009,E007] | | |
| T3 LEER | [] | | LEER | e73be16d57e21383 | |
| T3 Doppelte Negation | [E009,E009] | | FEHLER | | |
| T3 E999 | [E999] | | FEHLER | | |
| T4 Decode Bild01 | | | cfce95dcdb7c6310 | | |
| T4 Decode Bild03 | | | e33cbf7048f819ca | | |
| T5 Umlaut NFC | Bestätigung | | 5f900688c9a1b3d7 | | |
| T6 HMAC | | | | | |
| T7 DeltaEntfernt | | | | | |

Gesamt-Urteil nach V2.3: NICHT PRUEFBAR / NICHT BESTANDEN / UNENTSCHIEDEN / TEILWEISE / BESTANDEN
Begruendung: ____
