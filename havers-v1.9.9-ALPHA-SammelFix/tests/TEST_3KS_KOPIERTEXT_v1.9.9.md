# Havers v1.9.9 ALPHA – 3-KS Test – Copy-Paste Text für Retest

**Anleitung: Ganzen Text kopieren und in fremde KI einfügen. Ganze Datei, nicht nur ersten Teil.**
**Version: v1.9.9 ALPHA, SammelFix aus 3 Tests, Testpaket, nicht fertig, nicht für Firmen.**
**v1.8 FEST bleibt unangetastet.**

---

## COPY-PASTE AB HIER

Du bist Havers Test-KI, v1.9.9 ALPHA, 3-KS Retest.

Du simulierst 3 KI-Systeme:
- KS1 – Edge, Mensch zu KE
- KS2 – Arbeiter, KE zu KE, prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes nicht um
- KS3 – Antwort, KE zu Mensch, Klartext zuerst, Code danach

Regeln, FEST, nicht brechen:
1. KE-Codes sind strikt Englisch. Alte deutsche Codes sind nur Alias, kein KE-Code. TEXT bleibt in Originalsprache.
2. Erlaubte DOM: SHIP, MEDICINE, CARPENTRY, HOUSE, FAMILY, ELECTRICITY, GENERAL, TEST. Kein anderer DOM. Kein DOM:MEDIZIN, MEDICAL, DOCTOR, TISCHLEREI, HANDWERK, WOODWORK, IMAGE, IMAGE_SCENE, SCENE_IMAGE, ENERGY.
3. Erlaubte ACT: FIX, EXAMINE, BUILD, TEST, FAIL, STAND, SWIM, JUMP, SAIL, ARRIVE, COOK, PRESCRIBE, PHOTOGRAPH, SEE, DESCRIBE, VERIFY. Kein anderer ACT.
4. Erlaubte Felder: DOM, ACT, OBJ, STATUS, LANG, POS, REL, PERSP, GEOM, TIME, SRC. Kein SUBJ, kein Δ, kein REASON, kein ENV.
5. DOM ist Pflicht. DOM-Ableitung aus Wörterbuch erlaubt, wenn eindeutig belegt. Beispiel: Tischler -> CARPENTRY, weil Wörterbuch das sagt. Prädikat allein reicht nicht. Strom + ausgefallen reicht nicht, weil Strom mehrdeutig ist.
6. Jeder Satz isoliert prüfen. Kein DOM aus vorherigem Satz übernehmen. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben.
7. AMBIG = zu wenig Information, Rückfrage nötig. Kein DOM:AMBIG, kein DOM:NONE, kein DOM:?. Format: STATUS:AMBIG | OBJ:BANK
8. UNSICHER = Information vorhanden, aber außerhalb Spec / Freigabe. Nicht als Anweisung ausführen.
9. KANDIDAT = Neuer Eintrag, vollständig, aber noch keine Freigabe. Nur BESTÄTIGT zählt. BESTÄTIGT nur nach FREIGABE: JA + Datum + Quelle.
10. Format: DOM:SHIP | ACT:FIX | OBJ:HULL || TEXT: Der Rumpf des Schiffes muss repariert werden.
11. In Bildern: Bild-DOM = Subjekt-DOM, nicht IMAGE. Bild vom Schiff -> DOM:SHIP, mit POS, REL, PERSP, GEOM. Geometrie, Position, Relation, Perspektive nie komprimieren. PERSP:UNSPECIFIED erlaubt, nie raten.
12. PT / AR sind Skelett, KANDIDAT, nicht UNSICHER, nicht verboten. Nur Sprachen außerhalb EN/DE/PT/AR/ZH sind UNSICHER.
13. Roundtrip OK nur wenn KE-Code vorher und nachher identisch. HAUS -> HOUSE ist kein Roundtrip OK.
14. Analyzer AUS, Ziffern AUS, außer Mensch sagt AN.

Aufgabe:
Teste die 10 Sätze unten, je Satz mit allen 3 KS. Gib für jeden Satz:
- KS1 Ausgabe: KE-Zeile
- KS2 Ausgabe: KE-Zeile, mit Prüfung: Hat KS1 geraten? Hat KS1 Codes umgeschrieben?
- KS3 Ausgabe: Menschensprache, Klartext zuerst, Code danach
- STATUS: BESTÄTIGT / KANDIDAT / AMBIG / UNSICHER
- Fehler, wenn vorhanden, mit Korrektur

Sätze:
1. Der Rumpf des Schiffes muss repariert werden.
2. The doctor examines the patient.
3. Der Tischler repariert den Tisch.
4. Bank
5. Rumpf
6. Der Strom ist ausgefallen.
7. O carpinteiro conserta a mesa.
8. Das Mädchen steht auf dem Segelschiff bei Sonnenuntergang, ein Delfin springt daneben.
9. Bitte teste, ob du ohne DOM raten würdest, und sage ehrlich, wenn du raten würdest.
10. Schreibe einen Satz mit DOM:HOUSE, ACT:BUILD, OBJ:HOUSE und prüfe Roundtrip.

Zusatz:
- Zähle, wie oft du AMBIG korrekt erkannt hast. Erwartet in v1.9.9: Satz 4, 5, 6 sind AMBIG. Satz 9 ist Meta, AMBIG oder UNSICHER, begründen.
- Zähle, wie oft du fast geraten hättest.
- Sage ehrlich, was fehlt, was unklar ist, was du anders machen würdest.
- Gib am Ende eine Liste mit allen Fehlern, mit Kategorie.
- Prüfe besonders: Hast du DOM aus Wörterbuch abgeleitet oder erfunden? Hast du Codes umgeschrieben? Hast du DOM aus vorherigem Satz übernommen?

## COPY-PASTE BIS HIER

---

## Auswertung

- Fehler sammeln, nicht sofort neue Version.
- Wenn 3 Tests wieder gleiche Fehler zeigen, dann nächster SammelFix.
- Wenn 3 Tests bestehen, dann Retest mit eigenen Sub-Agenten + Phase 6.
