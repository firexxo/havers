# HAVERS T1 Lern-Test Ergebnis

Datum: 27.12.2026
Ablauf: 3 KIs kodieren Deutsch in Kurzform, andere KIs übersetzen blind zurück.
Mensch prüft die Bedeutung.

## Ergebnis 20 Sätze

- **Richtig: 10** - Sätze 1, 3, 10, 11, 12, 13, 14, 16, 17, 18
- **Teilweise: 7** - Sätze 2, 4, 5, 6, 15, 19, 20
  Kern stimmt, ein Teil fehlt, zum Beispiel Quittung, fertig machen, zeigen.
- **Unvollständig: 3** - Sätze 7, 8, 9
  Wichtige Wörter fehlten im Wörterbuch, zum Beispiel kommt, Zahl, regnet.

## Was das Wörterbuch gelernt hat

Fehlende Wörter als Vorschlag für v0.2, Mensch muss bestätigen:

| Deutsch | Vorschlag Kurzform | Grund |
|---|---|---|
| Quittung | QUITT | Satz 2 fehlte |
| im Ordner | ORDNER | Satz 2 fehlte |
| alle | ALLE | Satz 4 fehlte |
| voraussichtlich | VORAUSS | Satz 5, [UNS] hat teilweise geholfen |
| fertig machen | FERT-MACH | Satz 6 fehlte |
| gesagt | GESAGT | Satz 7 fehlte |
| kommt | KOMMT | Satz 7 fehlte |
| Zahl | ZAHL | Satz 8 fehlte |
| genau weiß ich nicht | GENAU-NICHT | Satz 8 fehlte |
| regnet | REGNET | Satz 9 fehlte |
| nicht | NICHT | Satz 9 fehlte |
| Dokument | DOK | Satz 10 fehlte |
| Teil | TEIL | Satz 10 fehlte |
| annehmen | ANNEHM | Satz 11 fehlte |
| zeigen | ZEIG | Satz 19 fehlte |

## Korrekturen

- Satz 13 ist `[ENT]`, nicht `[BLOCK]`. Stopp selbst prüfen ist Entscheidung, kein Blocken.
- Satz 20 braucht ein Fragezeichen: `GEL? NOCH-UNS?` Sonst wird aus Frage eine Aussage.
- Satz 4: `LIST TEILN` wurde Teilnehmerliste. Besser: `LIST SEND ALLE TEILN`.

## Nächster Schritt

Mensch bestätigt die neuen Wörter. Dann Wörterbuch v0.2 und Test wiederholen.
Ziel: Mehr als 10 richtig, weniger als 3 unvollständig.

## Ergebnis v0.2, nach Bestätigung durch den Menschen

- **Richtig: 16**
- **Teilweise: 4** - Sätze 4, 7, 15, 20. Kern stimmt, Person oder Richtung noch unklar.
- **Unvollständig: 0**

Vergleich:
- v0.1: 10 richtig, 7 teilweise, 3 unvollständig
- v0.2: 16 richtig, 4 teilweise, 0 unvollständig

Gelernt: 15 neue Wörter haben die 3 unvollständigen Sätze behoben.
Noch offen für v0.3: Personenwörter ich/du/er/wir, Richtung an alle, Frage wer.

## Ergebnis v0.3 Personensätze

Getestet: Sätze 4, 7, 11, 15, 20.
- **Richtig: 3** - 4 Liste an alle Teilnehmer, 7 Er hat gesagt er kommt später, 15 Nein anders möchte ich.
- **Teilweise: 2** - 11 ob fehlt als Wort, 20 was/heute fehlt.

Gelernt: Personenwörter reparieren Richtung und Person.
Noch offen v0.4: ob, was, heute.

## Ergebnis v0.4

Getestet Sätze 11 und 20, beide blind genau richtig zurückübersetzt:
- 11 Ich entscheide morgen, ob wir das Angebot annehmen.
- 20 Was habe ich heute gelernt, was ist noch unsicher?

Lernkurve: v0.1 10/20 richtig, v0.2 16/20 richtig, v0.3 Personen repariert, v0.4 letzte 2 Sätze genau.
