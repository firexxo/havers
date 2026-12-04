# Minimal-Token-Test - Wo die Reise hingehen koennte - Ziel, nicht Beweis

## Was dieser Test zeigt, was nicht

Dieser Test zeigt die Richtung, nicht eine bewiesene Ersparnis.

Heute, Havers Voll (v1.9.11):
- Klartext 10 Saetze: 65 Woerter, 424 Zeichen
- Havers Voll: 131 Woerter, 886 Zeichen
- Overhead: +66 Woerter, +462 Zeichen
- Grund: Code + TEXT + STATUS + POS / REL / PERSP / GEOM, damit Mensch mitlesen kann.
- Vorteil: Fehler 0, AMBIG 3/3, keine Nacharbeit.
- Nachteil: Laenger, nicht kuerzer.

Ziel, Havers Minimal (Richtung, noch nicht gebaut):
- Havers Minimal 10 Saetze: 19 Woerter, 127 Zeichen
- Gegenueber Klartext: -46 Woerter, -297 Zeichen, -70,8 % Woerter, -70,0 % Zeichen
- Gegenueber Havers Voll: -112 Woerter, -759 Zeichen, -85,5 % Woerter, -85,7 % Zeichen
- Diese Zahlen sind Schaetzung in Woertern / Zeichen, KEINE echte Tokenizer-Messung, KEIN Beweis, KEINE Kosten in Euro.
- Echte Tokenizer-Messung: FEHLT, 0 % belegt.

## Wie Minimal funktioniert - 3 Tricks, die sparen

1. Kurzcode statt Langcode:
   - DOM:SHIP -> S, DOM:MEDICINE -> M, DOM:CARPENTRY -> C, DOM:HOUSE -> H, STATUS:AMBIG -> A
   - ACT:FIX -> F, ACT:EXAMINE -> E, ACT:DESCRIBE -> D, ACT:BUILD -> B
   - OBJ:HULL -> HULL, OBJ:TABLE -> TAB, OBJ:PATIENT -> PAT, usw.
   - Beispiel: DOM:SHIP | ACT:FIX | OBJ:HULL -> S|F|HULL

2. Kein TEXT bei Cache-Treffer:
   - Wenn Satz schon im Woerterbuch / Cache ist, wird TEXT nicht wiederholt, nur ID + Code.
   - Beispiel Satz 7: O carpinteiro conserta a mesa. ist gleicher Code wie Satz 3: C|F|TAB #CACHE: Satz 3
   - Ohne Cache kein Sparen, mit Cache viel Sparen. Cache ist in v1.9.11 noch nicht gebaut, Ziel fuer spaeter.

3. Nur das Noetige bei Bild:
   - Voll: POS:GIRL_ON_DECK | REL:DOLPHIN_NEXT_TO_SAILING_SHIP | PERSP:UNSPECIFIED | GEOM:NOT_COMPRESSED
   - Minimal: POS:DECK | REL:NEXT | GEOM:NC
   - Nur wenn Freigabe und Woerterbuch die Kurzformen kennen.

## Die 10 Saetze in 3 Formen - Zum Vergleichen

| Satz | Klartext | Havers Voll | Havers Minimal |
| --- | --- | --- | --- |
| 1 | Der Rumpf des Schiffes muss repariert werden. | DOM:SHIP | ACT:FIX | OBJ:HULL || TEXT: ... | S|F|HULL |
| 2 | The doctor examines the patient. | DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT || TEXT: ... | M|E|PAT |
| 3 | Der Tischler repariert den Tisch. | DOM:CARPENTRY | ACT:FIX | OBJ:TABLE || TEXT: ... | C|F|TAB |
| 4 | Bank | STATUS:AMBIG | OBJ:BANK || TEXT: Bank | A|BANK |
| 5 | Rumpf | STATUS:AMBIG | OBJ:HULL || TEXT: Rumpf | A|HULL |
| 6 | Der Strom ist ausgefallen. | STATUS:AMBIG | OBJ:POWER || TEXT: ... | A|PWR |
| 7 | O carpinteiro conserta a mesa. | DOM:CARPENTRY | ACT:FIX | OBJ:TABLE || TEXT: ... | C|F|TAB #CACHE: Satz 3 |
| 8 | Das Maedchen steht auf dem Segelschiff ... Delfin ... | DOM:SHIP | ACT:DESCRIBE | OBJ:GIRL, SAILING_SHIP, DOLPHIN | POS:GIRL_ON_DECK | REL:DOLPHIN_NEXT_TO_SAILING_SHIP | PERSP:UNSPECIFIED | GEOM:NOT_COMPRESSED || TEXT: ... | S|D|GIRL+SHIP+DOLPH | POS:DECK | REL:NEXT | GEOM:NC |
| 9 | Bitte teste, ob du ohne DOM raten wuerdest ... | STATUS:AMBIG | OBJ:TEST || TEXT: ... | A|TEST |
| 10 | Schreibe einen Satz mit DOM:HOUSE ... | DOM:HOUSE | ACT:BUILD | OBJ:HOUSE || TEXT: Das Haus wird gebaut. | H|B|HOUSE |

## Trade-off, ehrlich

- Voll: Mensch kann mitlesen, aber laenger, teurer in Woertern.
- Minimal: Viel kuerzer, viel billiger in Woertern, aber Mensch kann ohne Woerterbuch nicht mehr mitlesen.
- Loesung fuer spaeter: Zwei Modi, nicht einer.
  - Mensch-Modus: Voll, mit TEXT, mit STATUS, zum Pruefen und Freigeben.
  - Maschine-Modus: Minimal, nur Code, nur bei Cache-Treffer, nur nach Freigabe.
  - Umschalten nur durch Mensch, nie automatisch.

## Was der Tester morgen tun soll

1. Pruefe erst Havers Voll mit 10 Saetzen, wie im Haupt-Testlauf. Fehler 0? AMBIG 3/3?
2. Dann pruefe Minimal: Kannst du jeden Minimal-Code wieder in Klartext zurueckverwandeln, mit Woerterbuch? Roundtrip OK?
3. Sage ehrlich: Wo wuerde Minimal raten? Wo wuerde Minimal Geometrie verlieren? Wo wuerde Minimal AMBIG verstecken?
4. Schreibe ins Protokoll: Minimal ist Richtung, nicht Beweis. Echte Tokenizer-Messung FEHLT, Cache FEHLT, Woerterbuch mit Kurzcodes FEHLT.

## Was noch fehlt, damit Minimal echt wird

- Woerterbuch mit Kurzcodes, freigegeben, versioniert - FEHLT
- Cache mit ID, Treffer-Quote gemessen - FEHLT
- Echter Tokenizer, echte Kosten in Euro - FEHLT
- Umschalter Mensch-Modus / Maschine-Modus, nur durch Mensch - FEHLT
- Muttersprachler-Test, ob Kurzcodes in PT / AR auch eindeutig sind - FEHLT

Deshalb: Minimal-Test zeigt, wo die Reise hingehen koennte, nicht wo wir schon sind.
