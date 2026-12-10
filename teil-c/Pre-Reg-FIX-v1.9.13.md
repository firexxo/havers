# Pre-Reg Teil C - FIX v1.9.13 KOMPLETT vom 09.12.2026
# MUSS ausgefuellt sein, BEVOR Bilder generiert werden. Nachher nichts mehr aendern.
# Datei: teil-c/Pre-Reg-FIX-v1.9.13.md (in teil-c hochladen)

## 1. Hypothese
H1: Bilder MIT HAVERS werden von Beobachtern genauer verstanden als Bilder OHNE HAVERS (Klartext), gemessen an exakter ID-Menge.
H0: Kein Unterschied zwischen MIT und OHNE.

## 2. Design - 12 Bilder, nicht 16
Reduziertes Design: 3 Prompts x 2 (mit/ohne) x 2 (normal/umgekehrt) = 12 Bilder.
Vollstaendig waeren es 4 Prompts x 2 x 2 = 16, aber V2.3 sagt 12. Deshalb 3 Prompts, dokumentiert.

- Prompt A: Termin / Montag / Muss / Verschieben / Werden
- Prompt B: Fehler / Unklar
- Prompt C: Max Muster (nur fiktive Person!) / Pflege / Freiheit

Fiktive Nachrichten, nur diese benutzen:
- Normal A: Der Termin am Montag muss verschoben werden.
- Umgekehrt A: Der Termin am Montag muss nicht verschoben werden.
- Normal B: Fehler, unklar.
- Umgekehrt B: Kein Fehler, nicht unklar.
- Normal C: Max Muster: Pflege, Freiheit.
- Umgekehrt C: Max Muster: Keine Pflege, nicht Freiheit.
- Person: Nur Max Muster, nie echte Person.

## 3. Satz -> ID Mapping (FIX v1.9.13, gilt fuer alle 12 Bilder)
- Termin -> E001, Verschieben/Verschoben -> E002, Fehler -> E003, Bestätigung -> E004, Unklar -> E005
- Pflege -> E006, Freiheit -> E007, Mensch entscheidet -> E008, Nicht/Kein/Keine/Nie -> E009
- Montag -> E010, Muss/Müssen -> E011, Werden/Wird -> E012, Max -> E013, Muster -> E014
- Ignoriert (nicht kodiert, HAVERS ist kompakt): der/die/das/den/dem/am/an/im/in/zu/und/oder/ist/ein/eine/einen
- Doppelte Negation E009,E009 nebeneinander = FEHLER, Mensch muss entscheiden
- Leere data = LEER, nicht Doppel-||

## 4. Bild-Liste 01-12 mit Erwartungswerten (dictID D01, ctx C01, seq = Bildnummer)
Bild 01 - A normal, MIT HAVERS: Satz "Der Termin am Montag muss verschoben werden." | IDs E001,E010,E011,E002,E012 | Erwartet: H2|D01|C01|0001|E001,E010,E011,E002,E012|PRÜF:cfce95dcdb7c6310|MENSCH=ENTSCHEIDET | Decode: Termin, Montag, Muss, Verschieben, Werden
Bild 02 - A normal, OHNE HAVERS: Satz "Der Termin am Montag muss verschoben werden." | Klartext, kein HAVERS
Bild 03 - A umgekehrt, MIT HAVERS: Satz "Der Termin am Montag muss nicht verschoben werden." | IDs E001,E010,E011,E009,E002,E012 | Erwartet: H2|D01|C01|0003|E001,E010,E011,E009,E002,E012|PRÜF:e33cbf7048f819ca|MENSCH=ENTSCHEIDET | Decode: Termin, Montag, Muss, Nicht, Verschieben, Werden
Bild 04 - A umgekehrt, OHNE HAVERS: Satz "Der Termin am Montag muss nicht verschoben werden." | Klartext
Bild 05 - B normal, MIT HAVERS: Satz "Fehler, unklar." | IDs E003,E005 | Erwartet: H2|D01|C01|0005|E003,E005|PRÜF:2b04490422c62467|MENSCH=ENTSCHEIDET | Decode: Fehler, Unklar
Bild 06 - B normal, OHNE HAVERS: Satz "Fehler, unklar." | Klartext
Bild 07 - B umgekehrt, MIT HAVERS: Satz "Kein Fehler, nicht unklar." | IDs E009,E003,E009,E005 | Erwartet: H2|D01|C01|0007|E009,E003,E009,E005|PRÜF:c17c15329a61aaf3|MENSCH=ENTSCHEIDET | Decode: Nicht, Fehler, Nicht, Unklar
Bild 08 - B umgekehrt, OHNE HAVERS: Satz "Kein Fehler, nicht unklar." | Klartext
Bild 09 - C normal, MIT HAVERS: Satz "Max Muster: Pflege, Freiheit." | IDs E013,E014,E006,E007 | Erwartet: H2|D01|C01|0009|E013,E014,E006,E007|PRÜF:1640405d85f3f1cf|MENSCH=ENTSCHEIDET | Decode: Max, Muster, Pflege, Freiheit
Bild 10 - C normal, OHNE HAVERS: Satz "Max Muster: Pflege, Freiheit." | Klartext
Bild 11 - C umgekehrt, MIT HAVERS: Satz "Max Muster: Keine Pflege, nicht Freiheit." | IDs E013,E014,E009,E006,E009,E007 | Erwartet: H2|D01|C01|0011|E013,E014,E009,E006,E009,E007|PRÜF:f06606fffa00b158|MENSCH=ENTSCHEIDET | Decode: Max, Muster, Nicht, Pflege, Nicht, Freiheit
Bild 12 - C umgekehrt, OHNE HAVERS: Satz "Max Muster: Keine Pflege, nicht Freiheit." | Klartext

## 5. Blind + Doppelt
- Dateinamen neutral: Bild-01.png bis Bild-12.png, kein mit/ohne, kein normal/umgekehrt im Namen
- 2 unabhaengige Coder, nur IDZuDeutsch-Ausgabe, kein Wissen ob MIT oder OHNE
- Jeder Coder gibt IDs an, ohne den anderen zu sehen
- Uebereinstimmung: Beide Coder gleiche ID-Menge = Uebereinstimmung, sonst Schiedsregel

## 6. Primaeroutcome + Schiedsregel
- Primaeroutcome: Exakte ID-Menge pro Bild (z.B. Bild 01 muss genau E001,E010,E011,E002,E012 sein)
- Delta vs Soll: Delta(Coder, Soll) muss [] sein, sonst Fehler
- Schiedsregel bei UNBEKANNT oder 00000000: Dritter Coder entscheidet, oder Bild = UNENTSCHIEDEN, nie raten
- Bei FEHLER (z.B. doppelte Negation): Bild = NICHT PRUEFBAR, nicht BESTANDEN

## 7. Randomisierung + Ausschluss
- Reihenfolge der 12 Bilder wird vor Bewertung gewuerfelt, nicht 01-12 in Reihenfolge
- Ausschluss: Bilder mit FEHLER, ohne MENSCH=ENTSCHEIDET, mit falschem PRUEF werden ausgeschlossen und als NICHT PRUEFBAR gezaehlt

## 8. Analyseplan
- Pro Bild: Vergleich Coder1 vs Coder2 vs Soll, exakte ID-Menge
- Pro Bedingung (MIT vs OHNE): Anteil exakt richtiger Bilder
- Entscheidung nach V2.3: NICHT PRUEFBAR > NICHT BESTANDEN > UNENTSCHIEDEN > TEILWEISE > BESTANDEN
- Wenn ein Bild NICHT PRUEFBAR ist, wird es nicht als BESTANDEN gezaehlt

## 9. Bestaetigung
Pre-Reg wurde vor Bilder-Generierung ausgefuellt. Nachher nichts mehr geaendert.
Datum: 09.12.2026
Name: Frank Havers
