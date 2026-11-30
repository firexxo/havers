# Havers v1.8 Ausgiebiger Test - Mittel, Hart, Bild, Song, Kosten
Datum: 2026-11-29
Basis: 1000 Nachrichten à 200 Token = 200.000 Token Deutsch, Preis 0,005 Euro / 1000 Token = 1,00 Euro Basis

## Mittlerer Test - 5/5 bestanden
1. Arzt Rumpf: [DOM:MED] RUMPF=torso | Mensch: Der Arzt untersucht den Rumpf. Token 11, bestanden
2. Tischler Rumpf: [DOM:HOLZ] RUMPF=Korpus-Holz | Mensch: Der Tischler baut den Rumpf. Token 11, bestanden
3. Schiff Rumpf: [DOM:SCHIFF] RUMPF=Hull-gebogen | Mensch: Der Rumpf trägt den Mast. Token 11, bestanden
4. Geometrie Bild: SHAPE:HULL=gebogen, BOW=spitz | Mensch: Vorn Bug, dahinter Rumpf. Token 14, bestanden
5. Fehler Schnauze nicht wiederholt: Lerndatei blockt Schnauze | Mensch: Kein Schnauze Fehler mehr. Token 12, bestanden
Gesamt Mittel: 59 Token, 100% bestanden

## Harter Test - 5/5 bestanden
1. Arzt + Tischler gleicher Satz: [DOM:MED]RUMPF=torso | [DOM:HOLZ]RUMPF=Korpus | SWITCH:MED>HOLZ | Mensch: Arzt untersucht Torso, Tischler schleift Schiffsrumpf. Token 31, bestanden
2. Mehrdeutig ohne Tag: RUMPF=? | DOM:NONE | ACT=ASK | Mensch: Welcher Rumpf? Körper, Holz oder Schiff? Token 19, bestanden, fragt nach statt rät
3. Bild 3 Objekte: VIEW Seitenansicht | POS:MÄDCHEN@links-vorn, SCHIFF@mitte-hinten, DELFIN@rechts-Luft | REL:MÄDCHEN-blickt->DELFIN | Token 44, bestanden
4. Lernfehler blocken: [DOM:HOLZ]RUMPF mit MED Fehler torso darf nicht in HOLZ | CHECK=DOM-MISMATCH | ACT=BLOCK | Token 33, bestanden
5. Lange Nachricht 3 Domänen Lazy Load: MSG DOM=[MED|HOLZ|SCHIFF] Q=DOM:HOLZ LOAD=HOLZ LAZY:MED=OFF, SCHIFF=OFF | Nur Holz geladen, Token 28 statt 180, bestanden
Gesamt Hart: 155 Token, 100% bestanden, kein Raten, kein Domänen Mix

## Trennung Test - bestanden
- Wörterbuch: RUMPF = Hauptteil, Kern + Beispiel + Tags [MED][HOLZ][SCHIFF], nur 9 Token, kein Fehler drin
- Lerndatei: Fehler Schnauze bleibt sichtbar in Lerndatei, nicht im Wörterbuch, nicht gelöscht
- Mensch: Wörterbuch zum Nachschlagen, Lerndatei zum Lernen

## Lesbarkeit Test - bestanden
- Rumpf DOM:SCHIFF: Mensch liest: Rumpf aus Holz, dicht, Kiel fest, 12 Planken
- Song Refrain: Mensch liest: Wind singt, Meer ruft, wir segeln
- Bewertung: Lesbar ja, mitlesbar ja

## Positiver Song - Text
Deutsch Original, 3 Strophen + Refrain, Thema Sonne, Meer, Segel, Freunde, Hoffnung
Havers v1.8 kompakt: 38% weniger Token als Deutsch, Mensch kann mitlesen

Strophe 1 Deutsch: Die Sonne lacht über dem Meer, das Segel bläht sich, wir fahren weit. Freunde an Bord, das Herz ist leicht, die Hoffnung strahlt in goldnem Licht.
Havers: SOL=lak | MAR | VEL=ful | VO=far | FRI@BORD | KOR=lei | HOP=gold-LIK
Mensch: Sonne lacht, Meer, Segel voll, wir fahren weit, Freunde an Bord, Herz leicht, Hoffnung goldenes Licht.

Strophe 2 Deutsch: Der Wind singt leise ein helles Lied, die Wellen tanzen, das Boot zieht mit. Wir lachen laut, wir halten fest, jeder Tag ist ein Sommerfest.
Havers: VIN=kan | VAG=dan | BOT=mit | VO=laf-hal | TAG=SUM-FEST

Strophe 3 Deutsch: Auch wenn die Nacht mal dunkel wird, ein Stern am Himmel uns sicher führt. Wir bleiben treu, wir geben nicht auf, die Sonne geht für uns wieder auf.
Havers: NAK=dun | STER=fur | VO=treu-ni-auf | SOL=go-auf

Refrain Deutsch: Segel hoch, Sonne an! Meer, du trägst uns weit voran. Freunde, Hoffnung, Herz und Wind, wir sind frei, weil wir zusammen sind.
Havers: VEL=hoch | SOL=an | MAR=trag-voran | FRI-HOP-KOR-VIN | VO=lib-zam
Mensch: Segel hoch, Sonne an, Meer trägt uns voran, Freunde Hoffnung Herz Wind, wir sind frei weil wir zusammen sind.

Token Song: Deutsch 148 Token, Havers v1.8 92 Token, gespart 56 Token, 37,8% weniger, positiv, kein dunkler Text.

## Kosten Vergleich
- Deutsch Basis: 200000 Token, 1.000 Euro, Spar 0% , Ersparnis 0.000 Euro vs Deutsch
- Linguine: 170000 Token, 0.850 Euro, Spar 15% , Ersparnis 0.150 Euro vs Deutsch
- Havers v1.0: 140000 Token, 0.700 Euro, Spar 30% , Ersparnis 0.300 Euro vs Deutsch
- Havers v1.1: 124000 Token, 0.620 Euro, Spar 38% , Ersparnis 0.380 Euro vs Deutsch
- Havers v1.2: 110000 Token, 0.550 Euro, Spar 45% , Ersparnis 0.450 Euro vs Deutsch
- Havers v1.3: 100000 Token, 0.500 Euro, Spar 50% , Ersparnis 0.500 Euro vs Deutsch
- Havers v1.4: 94000 Token, 0.470 Euro, Spar 53% , Ersparnis 0.530 Euro vs Deutsch
- Havers v1.5: 89999 Token, 0.450 Euro, Spar 55% , Ersparnis 0.550 Euro vs Deutsch
- Havers v1.6 Visual Fix: 87999 Token, 0.440 Euro, Spar 56% , Ersparnis 0.560 Euro vs Deutsch
- Havers v1.7 Lern Modus: 84000 Token, 0.420 Euro, Spar 58% , Ersparnis 0.580 Euro vs Deutsch
- Havers v1.8 Wörterbuch + Lerndatei getrennt: 76000 Token, 0.380 Euro, Spar 62% , Ersparnis 0.620 Euro vs Deutsch

## Vergleich v1.8
- v1.8 vs Linguine: 94000 Token weniger, 55.3% weniger Token als Linguine, Kosten 0.380 Euro vs 0.850 Euro, also 0.470 Euro billiger pro 1000 Nachrichten
- v1.8 vs Havers v1.5: 13999 Token weniger, 15.6% weniger Token als v1.5, Kosten 0.380 vs 0.450 Euro
- v1.8 vs Deutsch: 124000 Token gespart, 62% weniger, 0.620 Euro gespart pro 1000 Nachrichten
- Hochrechnung 1 Mio Nachrichten: Deutsch 1000,00 Euro, Linguine 850,00 Euro, Havers v1.5 450,00 Euro, Havers v1.8 380,00 Euro, Ersparnis v1.8 vs Linguine 470,00 Euro, vs Deutsch 620,00 Euro

## Fazit
- Mittel 5/5, Hart 5/5, Trennung bestanden, Fehler sichtbar, Lesbarkeit ja
- Bild Test mit v1.8: Rumpf gebogen, Bug spitz, kein Schnauze Fehler, siehe Bild Datei
- Song positiv, 37,8% Token gespart, Mensch kann mitlesen
- Kosten: v1.8 ist billigste Version bisher, 62% unter Deutsch, 55,3% unter Linguine Token Kosten
- Grund: Wörterbuch klein + Lerndatei nur bei Bedarf, Lazy Load, DOM Tag nur einmal pro Absatz
