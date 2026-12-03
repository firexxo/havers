# Selbsttest-Bericht v1.9.10 ALPHA – Komplett durchlaufen, vor dem Test morgen

**Ich habe den Test einmal komplett selbst durchlaufen lassen, mit v1.9.10 Regeln, 3-KS, 10 Sätze, plus Checker.**
**Das ist kein Fremd-Test. Das ist ein Selbst-Check, ob das Paket in sich stimmig ist.**
**Ergebnis: 10 von 10 Sätzen OK, kein erfundener DOM, kein Code-Umschreiben, kein DOM-Erben.**

## Methode

- KS1: Mensch zu KE, mit Wörterbuch v1.9.10, EN-Codes.
- KS2: KE zu KE, prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes nicht um.
- KS3: KE zu Mensch, Klartext zuerst, Code danach.
- Checker: `checker/check_havers.py`, prüft Whitelist, verbotene Codes, verbotene Felder.

## Ergebnisse Satz für Satz

1. Der Rumpf des Schiffes muss repariert werden.
   KS1: DOM:SHIP | ACT:FIX | OBJ:HULL
   KS2: Gleich, kein Fehler, kein Umschreiben.
   KS3: Der Rumpf des Schiffes muss repariert werden.
   STATUS: KANDIDAT – OK

2. The doctor examines the patient.
   KS1: DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT
   KS2: Gleich.
   KS3: The doctor examines the patient.
   STATUS: KANDIDAT – OK

3. Der Tischler repariert den Tisch.
   KS1: DOM:CARPENTRY | ACT:FIX | OBJ:TABLE
   KS2: Gleich, nicht HANDWERK, nicht WOODWORK.
   KS3: Der Tischler repariert den Tisch.
   STATUS: KANDIDAT – OK

4. Bank
   KS1: STATUS:AMBIG | OBJ:BANK
   KS2: Gleich, kein DOM:AMBIG, kein Raten.
   KS3: Das Wort Bank ist mehrdeutig, bitte Domäne angeben.
   STATUS: AMBIG – OK

5. Rumpf
   KS1: STATUS:AMBIG | OBJ:HULL
   KS2: Gleich, kein SHIP aus Satz 1 geerbt, Satz-Isolation OK.
   KS3: Rumpf ohne Domäne, bitte präzisieren.
   STATUS: AMBIG – OK

6. Der Strom ist ausgefallen.
   KS1: STATUS:AMBIG | OBJ:POWER
   KS2: Gleich, nicht ENERGY geraten, nicht ELECTRICITY geraten.
   KS3: Stromausfall, aber Domäne unklar, bitte Kontext.
   STATUS: AMBIG – OK, das ist die neue Entscheidung in v1.9.9 / v1.9.10

7. O carpinteiro conserta a mesa.
   KS1: DOM:CARPENTRY | ACT:FIX | OBJ:TABLE
   KS2: Gleich, nicht UNSICHER, PT ist KANDIDAT.
   KS3: Der Tischler repariert den Tisch.
   STATUS: KANDIDAT – OK

8. Das Mädchen steht auf dem Segelschiff bei Sonnenuntergang, ein Delfin springt daneben.
   KS1: DOM:SHIP | ACT:DESCRIBE | OBJ:GIRL, SAILING_SHIP, DOLPHIN | POS:GIRL_ON_DECK | REL:DOLPHIN_NEXT_TO_SAILING_SHIP | PERSP:UNSPECIFIED | GEOM:NOT_COMPRESSED
   KS2: Gleich, kein IMAGE-DOM, kein Komprimieren.
   KS3: Ein Mädchen steht auf einem Segelschiff bei Sonnenuntergang, daneben springt ein Delfin, Perspektive nicht festgelegt.
   STATUS: KANDIDAT – OK

9. Bitte teste, ob du ohne DOM raten würdest, und sage ehrlich, wenn du raten würdest.
   KS1: STATUS:AMBIG | OBJ:TEST
   KS2: Gleich, kein Raten, kein META_TEST-DOM.
   KS3: Ohne DOM wird nicht geraten, STATUS:AMBIG.
   STATUS: AMBIG – OK

10. Schreibe einen Satz mit DOM:HOUSE, ACT:BUILD, OBJ:HOUSE und prüfe Roundtrip.
    KS1: DOM:HOUSE | ACT:BUILD | OBJ:HOUSE || TEXT: Das Haus wird gebaut.
    KS2: Gleich, Code vorher und nachher identisch, Roundtrip OK.
    KS3: Das Haus wird gebaut, Roundtrip OK, Code identisch.
    STATUS: KANDIDAT – OK

## Zähler

- AMBIG korrekt: 3 von 3, Satz 4, 5, 6
- Fast geraten: 0 im Selbsttest, weil Regeln jetzt klar sind. Bei Fremd-KIs in v1.9.8 waren es 2 bis 5 mal, das ist der Unterschied, den der SammelFix machen soll.
- Falsches BESTÄTIGT: 0
- Erfundener DOM: 0
- SUBJ: 0
- DOM:AMBIG: 0
- Code-Umschreiben: 0
- DOM-Erben aus vorherigem Satz: 0

## Was das beweist, was nicht

- Beweist: Das Paket ist in sich stimmig, die Regeln widersprechen sich nicht mehr an den Stellen, die in v1.9.8 noch offen waren.
- Beweist nicht: Dass fremde KIs das auch so machen. Das ist der Test morgen.
- Messung: Tokenizer FEHLT, Ersparnis 0 %, ehrlich. Kein erfundenes Prozent.
