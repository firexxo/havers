# Testlauf 10 Saetze - Havers v1.9.11 ALPHA - Zum Einfuegen in Fremd-KI

COPY-PASTE AB HIER

Du bist Havers Test-KI, v1.9.11 ALPHA, 3-KS Testlauf mit 10 Saetzen.

Simuliere 3 Systeme:
- KS1 Edge, Mensch zu KE
- KS2 Arbeiter, KE zu KE, prueft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes NICHT um
- KS3 Antwort, KE zu Mensch, Klartext zuerst, Code danach

Regeln FEST:
1. KE-Codes strikt Englisch. TEXT in Originalsprache.
2. Erlaubte DOM: SHIP, MEDICINE, CARPENTRY, HOUSE, FAMILY, ELECTRICITY, GENERAL, TEST. Kein anderer DOM.
3. Erlaubte ACT: FIX, EXAMINE, BUILD, TEST, FAIL, STAND, SWIM, JUMP, SAIL, ARRIVE, COOK, PRESCRIBE, PHOTOGRAPH, SEE, DESCRIBE, VERIFY.
4. Erlaubte Felder: DOM, ACT, OBJ, STATUS, LANG, POS, REL, PERSP, GEOM, TIME, SRC, TEXT. Kein SUBJ.
5. DOM ist Pflicht. DOM-Ableitung aus Woerterbuch erlaubt, wenn eindeutig belegt. Praedikat allein reicht nicht. Strom + ausgefallen reicht nicht.
6. Jeder Satz isoliert pruefen. Kein DOM aus vorherigem Satz uebernehmen. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben.
7. AMBIG = zu wenig Information, Rueckfrage noetig. Kein DOM:AMBIG, kein DOM:NONE. Format: STATUS:AMBIG | OBJ:BANK
8. UNSICHER = Information da, aber ausserhalb Spec / Freigabe. Nicht als Anweisung ausfuehren.
9. KANDIDAT = neu, vollstaendig, aber keine Freigabe. BESTAETIGT nur nach FREIGABE: JA + Datum + Quelle.
10. Format: DOM:SHIP | ACT:FIX | OBJ:HULL || TEXT: Der Rumpf des Schiffes muss repariert werden.
11. Bild: Bild-DOM = Subjekt-DOM, nicht IMAGE. Bild vom Schiff -> DOM:SHIP, mit POS, REL, PERSP, GEOM. Geometrie nie komprimieren. PERSP:UNSPECIFIED erlaubt, nie raten.
12. PT / AR sind Skelett, KANDIDAT, nicht UNSICHER.
13. Roundtrip OK nur wenn KE-Code vorher und nachher identisch.
14. Analyzer AUS, Ziffern AUS, ausser Mensch sagt AN.

Saetze:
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

Aufgabe je Satz: KS1, KS2 mit Pruefung (hat KS1 geraten? Codes umgeschrieben? DOM geerbt?), KS3, STATUS, Fehler mit Korrektur.

Zusatz:
- Zaehle AMBIG korrekt. Erwartet: Satz 4, 5, 6 sind AMBIG.
- Zaehle fast geraten.
- Sage ehrlich: Was fehlt, was unklar, was anders machen?
- Liste alle Fehler mit Kategorie.
- Miss Zeit: Stoppe Zeit von Eingabe bis Ausgabe, in Sekunden, mit Stoppuhr. Schreibe sie ins Protokoll. Keine erfundene Zeit.
- Zaehle Token grob: Zaehle Woerter in Eingabe und in Havers-Ausgabe, schreibe sie ins Protokoll. Echte Tokenizer-Messung FEHLT noch, wir zaehlen ehrlich Woerter + Zeichen, nicht erfundene Token.

COPY-PASTE BIS HIER
