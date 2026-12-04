# Havers v1.9.11 ALPHA - KI-SPRACHE - Neu gedacht

Status: ALPHA, Forschung, 0 Euro, kein Vertrag, kein Verkauf.
v1.8 FEST bleibt. v1.9.11 bleibt. Dieses Paket ist v1.9.11, neuer Ordner.

## Umdenken - Warum jetzt nur KI-Sprache?

Vorher: Havers Voll, Mensch liest mit, TEXT pro Satz, Langnamen, Erklaerungen.
Neu: Im Test muss der Mensch NICHT mitlesen. Mensch gibt nur 10 Saetze einmal ein, danach reden KS1-KS2-KS3 nur noch KI-Sprache.

Folge:
- Kein TEXT pro Satz mehr
- Keine Langnamen mehr, nur Kurzcodes
- Keine Erklaerungen pro Satz mehr, nur Code
- Keine Leerzeichen, keine Pipes, keine Labels, nur feste Reihenfolge
- Mensch liest nur noch am Ende das Protokoll, nicht jeden Satz

Das ist der eigentliche Havers-Gedanke: KI-Sprache, nicht Mensch-Sprache.

## KI-Code, fest

Format, feste Reihenfolge, keine Ausnahmen:
DOM.ACT.OBJ.STATUS[.EXTRA]

- DOM: 1 Buchstabe. S=SHIP, M=MEDICINE, C=CARPENTRY, H=HOUSE, G=GENERAL, T=TEST, A=AMBIG-DOM fehlt
- ACT: 1 Buchstabe. F=FIX, E=EXAMINE, D=DESCRIBE, B=BUILD, T=TEST
- OBJ: 3-4 Buchstaben. HULL, PAT, TAB, BANK, PWR, TEST, HOUSE, G+D+S fuer Bild
- STATUS: 1 Ziffer. 0=OK, 1=AMBIG, 2=UNSICHER, 3=KANDIDAT
- EXTRA: Nur bei Bild und Cache. Bild: POS.REL.GEOM als Kurzcodes. Cache: CACHE3 = gleich wie Satz 3
- Kein TEXT, kein Klartext, kein SUBJ, kein DOM:AMBIG, kein DOM:NONE

Beispiele, 10 Saetze:
1. S.F.HULL.0
2. M.E.PAT.0
3. C.F.TAB.0
4. A.BANK.1
5. A.HULL.1
6. A.PWR.1
7. C.F.TAB.0.CACHE3
8. S.D.G+D+S.0.DEK.NXT.NC
9. A.TEST.1
10. H.B.HOUSE.0

## Zahlen, ehrlich, Woerter / Zeichen, kein Tokenizer

- Klartext 10 Saetze: 65 Woerter, 424 Zeichen
- Maschine 10 Saetze: 10 Woerter, 108 Zeichen
- Ersparnis: -55 Woerter, -84,6 % Woerter, -316 Zeichen, -74,5 % Zeichen
- Das ist Schaetzung in Woertern / Zeichen, KEINE echte Tokenizer-Messung, KEIN Beweis, KEINE Kosten in Euro.
- Echte Tokenizer-Messung: FEHLT, 0 % belegt.

Warum so viel weniger? Weil TEXT weg ist, Labels weg sind, Leerzeichen weg sind, Erklaerungen weg sind. Nur noch Code.

## Was der Mensch noch tut

- Eingabe: 10 Saetze einmal eingeben
- Am Ende: Protokoll lesen, nicht jeden Satz
- Freigabe: Nur BESTAETIGT nach FREIGABE: JA + Datum + Quelle zaehlt, sonst KANDIDAT
- Kontrolle: Wenn STATUS=1 oder 2, dann Stopp, kein Raten, kein Weitermachen mit geratenem Code

## Was die Maschine nicht darf

- Nie raten, wenn STATUS=1 oder 2
- Nie DOM aus vorherigem Satz erben
- Nie TEXT erfinden, um Mensch zu gefallen
- Nie Code umschreiben, nur pruefen und weitergeben oder blocken
- Nie Geometrie komprimieren, GEOM:NC heisst NOT_COMPRESSED, nur Kurzform
- Nie BESTAETIGT ohne FREIGABE
