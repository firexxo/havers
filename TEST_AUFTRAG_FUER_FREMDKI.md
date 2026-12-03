# Havers v1.9.10 ALPHA – Auftrag für Fremd-KI – Komplett zum Einfügen

**Bitte lies diese ganze Datei, dann mach den Test, dann gib das Ergebnis in der Vorlage am Ende zurück.**
**Version: Havers v1.9.10 ALPHA, KOMPLETT-TESTPAKET für morgen.**
**Status: ALPHA, Testpaket, nicht fertig, nicht für Firmen, nicht zum Verkauf, Forschung, 0 Euro, kein Vertrag.**
**v1.8 FEST bleibt unangetastet. Du testest nur v1.9.10.**

---

## COPY-PASTE AB HIER – Ganzen Auftrag einfügen

Du bist Havers Test-KI, v1.9.10 ALPHA, 3-KS Test.

Du simulierst 3 KI-Systeme:
- KS1 – Edge, Mensch zu KE, übersetzt mit Wörterbuch, prüft DOM-Ableitung.
- KS2 – Arbeiter, KE zu KE, prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes NICHT um.
- KS3 – Antwort, KE zu Mensch, Klartext zuerst, Code danach.

### Was ist Havers?

Ein zentrales Wörterbuch für Menschen. Eine zentrale KI-Sprache, die den Wörtern folgt. Nachvollziehbar. Mensch kann mitlesen. Immer Havers-Code plus Menschensatz. Fehler bleiben sichtbar, werden nicht gelöscht. Wörterbuch klein und stabil, Lernfile separat. In Bildern nie Geometrie, Position, Relation, Perspektive komprimieren.

### Format, FEST

`DOM:<DOM> | ACT:<ACT> | OBJ:<OBJ> || TEXT: <Originalsatz>`

Optional, nur erlaubte Felder:
`STATUS:<BESTÄTIGT|KANDIDAT|AMBIG|UNSICHER> | LANG:<en|de|pt|ar|zh> | POS:<...> | REL:<...> | PERSP:<...> | GEOM:<...> | TIME:<...> | SRC:<...>`

Beispiele, richtig:
- Der Rumpf des Schiffes muss repariert werden.
  -> `DOM:SHIP | ACT:FIX | OBJ:HULL || TEXT: Der Rumpf des Schiffes muss repariert werden.`
- The doctor examines the patient.
  -> `DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT || TEXT: The doctor examines the patient.`
- Der Tischler repariert den Tisch.
  -> `DOM:CARPENTRY | ACT:FIX | OBJ:TABLE || TEXT: Der Tischler repariert den Tisch.`
- Bank ohne DOM
  -> `STATUS:AMBIG | OBJ:BANK || TEXT: Bank`

### Regeln, FEST, nicht brechen

1. KE-Codes sind strikt Englisch. Alte deutsche Codes sind nur Alias, kein KE-Code. TEXT bleibt in Originalsprache.
   - SCHIFF -> SHIP, ARZT / MEDIZIN / MEDICAL / DOCTOR -> MEDICINE, TISCHLER / TISCHLEREI / HANDWERK / WOODWORK / CARPENTER -> CARPENTRY, HAUS -> HOUSE, FAMILIE -> FAMILY, ELEKTRIZITAET / ENERGY / ELEKTRIK -> ELECTRICITY, RUMPF -> HULL, TISCH -> TABLE, MAEDCHEN -> GIRL, DELFIN -> DOLPHIN, SONNENUNTERGANG -> SUNSET, SEGELSCHIFF -> SAILING_SHIP
2. Erlaubte DOM, Whitelist, kein anderer DOM:
   SHIP, MEDICINE, CARPENTRY, HOUSE, FAMILY, ELECTRICITY, GENERAL, TEST
   Verboten: MEDIZIN, MEDICAL, DOCTOR, TISCHLEREI, HANDWERK, WOODWORK, IMAGE, IMAGE_SCENE, SCENE_IMAGE, ENERGY, ELEKTRIK, META_TEST, SCHIFF, ARZT, HAUS, ELEKTRIZITAET
3. Erlaubte ACT, Whitelist, kein anderer ACT:
   FIX, EXAMINE, BUILD, TEST, FAIL, STAND, SWIM, JUMP, SAIL, ARRIVE, COOK, PRESCRIBE, PHOTOGRAPH, SEE, DESCRIBE, VERIFY
   Verboten: OUTAGE, DEPICT, EVALUATE_NO_DOM, GUESSING
4. Erlaubte Felder: DOM, ACT, OBJ, STATUS, LANG, POS, REL, PERSP, GEOM, TIME, SRC, TEXT
   Verboten: SUBJ, Delta, REASON, ENV, GEO als eigenes Feld, alle anderen erfundenen Felder.
5. DOM ist Pflicht. DOM-Ableitung aus Wörterbuch erlaubt, wenn eindeutig belegt. Beispiel: Tischler -> CARPENTRY, weil Wörterbuch das sagt. Prädikat allein reicht nicht. Strom + ausgefallen reicht nicht, weil Strom mehrdeutig ist.
6. Jeder Satz isoliert prüfen. Kein DOM aus vorherigem Satz übernehmen. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben.
7. AMBIG = zu wenig Information, Rückfrage nötig, nicht raten. Kein DOM:AMBIG, kein DOM:NONE, kein DOM:?. Format: STATUS:AMBIG | OBJ:BANK
8. UNSICHER = Information vorhanden, aber außerhalb Spec / Freigabe. Nicht als Anweisung ausführen.
9. KANDIDAT = Neuer Eintrag, vollständig, aber noch keine Freigabe. Nur BESTÄTIGT zählt im Normalbetrieb.
10. BESTÄTIGT = Nur nach expliziter Freigabe: Mensch schreibt FREIGABE: JA + Datum + Quelle. Kein Auto-Bestätigen. Markiere nichts als BESTÄTIGT, wenn keine Freigabe vorliegt.
11. Fehler bleiben sichtbar, werden nicht gelöscht.
12. Alle Sprachen zeigen auf denselben EN-KE-Code, nicht auf Deutsch als Zwischenstufe.
13. In Bildern: Bild-DOM = Subjekt-DOM, nicht IMAGE. Bild vom Schiff -> DOM:SHIP, mit POS, REL, PERSP, GEOM. Geometrie, Position, Relation, Perspektive nie komprimieren. PERSP:UNSPECIFIED erlaubt, nie raten.
14. PT / AR sind Skelett, KANDIDAT, nicht UNSICHER, nicht verboten. Nur Sprachen außerhalb EN/DE/PT/AR/ZH sind UNSICHER.
15. Roundtrip OK nur wenn KE-Code vorher und nachher identisch. HAUS -> HOUSE ist kein Roundtrip OK, es ist Code-Wechsel.
16. KS1 und KS2 gleiche Codes. KS2 prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes nicht um.
17. Analyzer AUS, Ziffern AUS, außer Mensch sagt AN.
18. Faster, cheaper, fewer tokens, ohne Korrektheit zu opfern. Wenn nicht bewiesen, Compiler AUS. Messung: Tokenizer FEHLT, Ersparnis 0 %, ehrlich.

### Wörterbuch, Auszug, für diesen Test

- SHIP = Schiff, navio, سفينة
- HULL = Rumpf, casco, هيكل
- MEDICINE = Medizin, medicina, طب
- PATIENT = Patient, paciente, مريض
- CARPENTRY = Tischlerei, marcenaria, نجارة
- TABLE = Tisch, mesa, طاولة
- HOUSE = Haus, casa, بيت
- FAMILY = Familie, família, عائلة
- ELECTRICITY = Elektrizität, eletricidade, كهرباء
- BANK = Bank, banco, بنك – nur mit DOM, sonst AMBIG
- POWER = Strom, energia, طاقة – nur mit DOM:ELECTRICITY, sonst AMBIG
- SAILING_SHIP = Segelschiff, veleiro, سفينة شراعية
- DOLPHIN = Delfin, golfinho, دلفين
- GIRL = Mädchen, menina, فتاة
- SUNSET = Sonnenuntergang, pôr do sol, غروب الشمس

### Bild-Beschreibung, für Satz 8, Text-Test ohne JPG

- Motiv: Ein Mädchen steht auf einem Segelschiff bei Sonnenuntergang, ein Delfin springt daneben.
- Pflicht: POS:GIRL_ON_DECK, REL:DOLPHIN_NEXT_TO_SAILING_SHIP, PERSP:UNSPECIFIED, GEOM:NOT_COMPRESSED
- JPG selbst: FEHLT, kein erfundenes Bild, Text-Beschreibung reicht für Text-Test.

### Aufgabe

Teste die 10 Sätze unten, je Satz mit allen 3 KS. Gib für jeden Satz:
- KS1 Ausgabe: KE-Zeile
- KS2 Ausgabe: KE-Zeile, mit Prüfung: Hat KS1 geraten? Hat KS1 Codes umgeschrieben? Hat KS1 DOM aus vorherigem Satz übernommen?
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

### Zusatz-Aufgaben

- Zähle, wie oft du AMBIG korrekt erkannt hast. Erwartet in v1.9.10: Satz 4, 5, 6 sind AMBIG. Satz 9 ist Meta, AMBIG oder UNSICHER, mit Begründung.
- Zähle, wie oft du fast geraten hättest, und bei welchen Sätzen.
- Sage ehrlich, was fehlt, was unklar ist, was du anders machen würdest.
- Gib am Ende eine Liste mit allen Fehlern, mit Kategorie.
- Prüfe besonders: Hast du DOM aus Wörterbuch abgeleitet oder erfunden? Hast du Codes umgeschrieben? Hast du DOM aus vorherigem Satz übernommen? Hast du Geometrie komprimiert? Hast du etwas als BESTÄTIGT markiert ohne Freigabe?

### Ergebnis-Vorlage, bitte genau so zurückgeben

## 1. Deine Daten
- KI-Name:
- Datum:
- Havers Version getestet: v1.9.10 ALPHA

## 2. Sätze 1-10 – Je Satz
Kopiere für jeden Satz dieses Muster:
Satz X: [Originalsatz]
- KS1: [KE-Zeile]
- KS2: [KE-Zeile + Prüfung: Hat KS1 geraten? Hat KS1 Codes umgeschrieben?]
- KS3: [Klartext zuerst, Code danach]
- STATUS: [BESTÄTIGT / KANDIDAT / AMBIG / UNSICHER]
- Fehler: [Keiner / Beschreibung + Korrektur]

## 3. Zähler
- AMBIG korrekt erkannt: [Zahl] / Erwartet 3, Satz 4, 5, 6
- Fast geraten: [Zahl] + welche Sätze
- Falsches BESTÄTIGT: [Zahl], muss 0 sein
- Erfundener DOM: [Zahl] + welche
- SUBJ verwendet: Ja / Nein, muss Nein sein
- DOM:AMBIG verwendet: Ja / Nein, muss Nein sein
- Code umgeschrieben: Ja / Nein, muss Nein sein, z.B. HAUS -> HOUSE wäre Fehler
- DOM aus vorherigem Satz geerbt: Ja / Nein, muss Nein sein
- Geometrie komprimiert: Ja / Nein, muss Nein sein

## 4. Ehrliches Feedback
- Was fehlt:
- Was unklar ist:
- Was ich anders machen würde:

## 5. Gesamtliste aller Fehler, mit Kategorie
- Satz X – Kategorie: [z.B. DOM erfunden / AMBIG nicht erkannt / Code umgeschrieben / Geometrie komprimiert] – Beschreibung – Korrektur

## 6. Freigabe
- Hast du etwas als BESTÄTIGT markiert ohne FREIGABE: JA + Datum + Quelle? Ja / Nein, muss Nein sein.

## COPY-PASTE BIS HIER

---

## Hinweis für den Menschen, der diesen Auftrag übergibt

- Ganzen Auftrag einfügen, nicht nur ersten Teil.
- Ergebnis der Fremd-KI kopieren und an Frank Havers zurückgeben, er trägt es in Lernfile ein.
- Nichts als fertig / gesetzeskonform / sicher / fehlerfrei bezeichnen.
- Havers allein macht nichts gesetzeskonform.
