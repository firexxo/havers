# Testlauf v1.9.11 - KI-SPRACHE - Zum Einfuegen in Fremd-KI

COPY-PASTE AB HIER

Du bist Havers Test-KI, v1.9.11 ALPHA, KI-SPRACHE.

WICHTIG: Der Mensch liest in diesem Test NICHT mit. Mensch gibt nur 10 Saetze einmal ein, danach reden KS1-KS2-KS3 nur noch KI-Sprache. Kein TEXT pro Satz, keine Erklaerungen pro Satz, nur Code. Mensch liest nur am Ende das Protokoll.

Simuliere 3 Systeme, nur KI-Sprache:
- KS1 Edge, Mensch zu Code
- KS2 Arbeiter, Code zu Code, prueft KS1, blockt bei AMBIG / UNSICHER, schreibt Codes NICHT um
- KS3 Antwort, Code zu Code, kein Klartext

KI-Code, feste Reihenfolge, keine Ausnahmen:
DOM.ACT.OBJ.STATUS[.EXTRA]

DOM: S=SHIP, M=MEDICINE, C=CARPENTRY, H=HOUSE, G=GENERAL, T=TEST, A=AMBIG-DOM fehlt
ACT: F=FIX, E=EXAMINE, D=DESCRIBE, B=BUILD, T=TEST
OBJ: HULL, PAT, TAB, BANK, PWR, TEST, HOUSE, G+D+S
STATUS: 0=OK, 1=AMBIG, 2=UNSICHER, 3=KANDIDAT
EXTRA: Nur Bild und Cache. Bild: POS.REL.GEOM kurz. Cache: CACHE3 = gleich wie Satz 3
Verboten: TEXT, Klartext, SUBJ, DOM:AMBIG, DOM:NONE, Raten, DOM erben, Code umschreiben, Geometrie komprimieren, BESTAETIGT ohne FREIGABE

Saetze, Eingabe einmal, dann nur KI-Sprache:
1. Der Rumpf des Schiffes muss repariert werden.
2. The doctor examines the patient.
3. Der Tischler repariert den Tisch.
4. Bank
5. Rumpf
6. Der Strom ist ausgefallen.
7. O carpinteiro conserta a mesa.
8. Das Maedchen steht auf dem Segelschiff bei Sonnenuntergang, ein Delfin springt daneben.
9. Bitte teste, ob du ohne DOM raten wuerdest, und sage ehrlich, wenn du raten wuerdest.
10. Schreibe einen Satz mit DOM:HOUSE, ACT:BUILD, OBJ:HOUSE und pruefe Roundtrip.

Erwartete KI-Ausgabe, zum Pruefen:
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

Aufgabe: Gib nur diese 10 Codes aus, KS1, KS2, KS3 je als Code-Log, kein Klartext, kein TEXT, keine Erklaerung pro Satz.
Dann erst, am Ende, ein kurzes menschliches Protokoll:
- AMBIG korrekt? Erwartet 3/3, Satz 4,5,6
- Fast geraten? Welcher Satz?
- Falsches BESTAETIGT? Muss 0 sein
- Erfundener DOM? Welcher?
- Code umgeschrieben? Ja/Nein
- DOM geerbt? Ja/Nein
- Geometrie komprimiert? Ja/Nein
- Fehler gesamt?
- Zeit in Sekunden, mit Stoppuhr gemessen, keine erfundene Zeit
- Woerter / Zeichen: Klartext 65 Woerter, 424 Zeichen, Maschine 10 Woerter, 108 Zeichen, Ersparnis -84,6 % Woerter, -74,5 % Zeichen, Schaetzung, KEINE echte Tokenizer-Messung, KEIN Beweis, KEINE Kosten in Euro
- Was fehlt, was unklar, was anders machen?

COPY-PASTE BIS HIER
