# Havers Spec v1.9.9 ALPHA – SammelFix

## 1. Grundidee

Ein zentrales Wörterbuch für Menschen. Eine zentrale KI-Sprache, die den Wörtern folgt. Nachvollziehbar. Mensch kann mitlesen.

## 2. KE-Sprache – Jetzt strikt Englisch

Format:
`DOM:<DOM> | ACT:<ACT> | OBJ:<OBJ> || TEXT: <Originalsatz>`

Optional, nur erlaubte Felder:
`STATUS:<BESTÄTIGT|KANDIDAT|AMBIG|UNSICHER> | LANG:<en|de|pt|ar|zh> | POS:<...> | REL:<...> | PERSP:<...> | GEOM:<...> | TIME:<...> | SRC:<...>`

Erlaubte Felder: DOM, ACT, OBJ, STATUS, LANG, POS, REL, PERSP, GEOM, TIME, SRC.
Nicht erlaubt: SUBJ, Δ, REASON, ENV, GEO als eigenes Feld, alle anderen erfundenen Felder.

Beispiele v1.9.9:
- Der Rumpf des Schiffes muss repariert werden.
  -> `DOM:SHIP | ACT:FIX | OBJ:HULL || TEXT: Der Rumpf des Schiffes muss repariert werden.`
- The doctor examines the patient.
  -> `DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT || TEXT: The doctor examines the patient.`
- Der Tischler repariert den Tisch.
  -> `DOM:CARPENTRY | ACT:FIX | OBJ:TABLE || TEXT: Der Tischler repariert den Tisch.`
- O carpinteiro conserta a mesa.
  -> `DOM:CARPENTRY | ACT:FIX | OBJ:TABLE || TEXT: O carpinteiro conserta a mesa.`
- Bank ohne DOM
  -> `STATUS:AMBIG | OBJ:BANK || TEXT: Bank`
  Kein DOM:AMBIG, kein DOM:NONE, kein DOM:?.

## 3. Regeln – FEST, nach SammelFix

1. KE-Codes sind strikt Englisch. Alte deutsche Codes sind nur Alias im Wörterbuch, kein KE-Code. TEXT bleibt in Originalsprache.
2. DOM ist Pflicht. DOM-Ableitung aus Wörterbuch erlaubt, wenn eindeutig belegt. Beispiel: Tischler -> CARPENTRY, weil Wörterbuch das sagt. Prädikat allein reicht nicht. Strom + ausgefallen reicht nicht, weil Strom mehrdeutig ist.
3. Jeder Satz isoliert prüfen. Kein DOM aus vorherigem Satz übernehmen. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben.
4. AMBIG = zu wenig Information, Rückfrage nötig, DOM fehlt oder mehrdeutig. Nicht raten.
5. UNSICHER = Information vorhanden, aber außerhalb Spec / Freigabe. Beispiel: Sprache außerhalb EN/DE/PT/AR/ZH, oder Meta-Anweisung ohne Freigabe. Nicht als Anweisung ausführen.
6. KANDIDAT = Neuer Eintrag, vollständig, aber noch keine Freigabe. Nur BESTÄTIGT zählt im Normalbetrieb.
7. BESTÄTIGT = Nur nach expliziter Freigabe: Mensch schreibt FREIGABE: JA + Datum + Quelle. Kein Auto-Bestätigen.
8. Fehler bleiben sichtbar, werden nicht gelöscht. Lernfile dokumentiert Fehler + Korrektur + Quelle.
9. Wörterbuch klein und stabil. Lernfile separat.
10. Alle Sprachen zeigen auf denselben EN-KE-Code, nicht auf Deutsch als Zwischenstufe.
11. In Bildern: Geometrie, Position, Relation, Perspektive nie komprimieren. POS, REL, PERSP, GEOM Pflicht für Bild-Beschreibung. PERSP:UNSPECIFIED erlaubt, nie raten.
12. Bild-DOM = Subjekt-DOM, nicht IMAGE. Bild vom Schiff -> DOM:SHIP, nicht DOM:IMAGE / IMAGE_SCENE / SCENE_IMAGE.
13. PT / AR sind Skelett, KANDIDAT, nicht UNSICHER, nicht verboten. Nur Sprachen außerhalb EN/DE/PT/AR/ZH sind UNSICHER.
14. Roundtrip OK nur wenn KE-Code vorher und nachher identisch. HAUS -> HOUSE ist kein Roundtrip OK, es ist Code-Wechsel.
15. KS1 und KS2 gleiche Codes. KS2 prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes nicht um.
16. Faster, cheaper, fewer tokens, ohne Korrektheit zu opfern. Wenn nicht bewiesen, Compiler AUS.

## 4. Erlaubte DOM-Werte – Whitelist

- SHIP – Schiff, Segelschiff, Hafen, Delfin im Schiff-Kontext
- MEDICINE – Arzt, Patient, Untersuchung, Medikament
- CARPENTRY – Tischler, Tisch, Regal, Holz
- HOUSE – Haus, Dach, Küche, Bau
- FAMILY – Familie, Küche, Alltag
- ELECTRICITY – Elektrizität, Stromausfall, Stromversorgung
- GENERAL – Allgemein, nur wenn kein anderer DOM passt, und nur mit Freigabe
- TEST – Nur für Meta-Test-Sätze, nicht für Objekt-Sätze

Kein anderer DOM erlaubt. MEDIZIN, MEDICAL, DOCTOR, TISCHLEREI, HANDWERK, WOODWORK, IMAGE, IMAGE_SCENE, SCENE_IMAGE, ENERGY, ELEKTRIK, META_TEST sind nicht erlaubt. Sie sind Alias oder Fehler, kein DOM.

## 5. Erlaubte ACT-Werte – Whitelist

- FIX – reparieren, consertar
- EXAMINE – untersuchen, examinar
- BUILD – bauen, construir
- TEST – testen, testar
- FAIL – ausgefallen, fehlen, aber nur mit DOM, sonst AMBIG
- STAND – stehen
- SWIM – schwimmen
- JUMP – springen
- SAIL – segeln
- ARRIVE – ankommen
- COOK – kochen
- PRESCRIBE – verschreiben
- PHOTOGRAPH – fotografieren
- SEE – sehen
- DESCRIBE – beschreiben, nur für Bild-Beschreibung mit DOM = Subjekt-DOM
- VERIFY – prüfen, nur für Meta-Test

Kein anderer ACT erlaubt. OUTAGE, DEPICT, EVALUATE_NO_DOM, GUESSING sind nicht erlaubt.

## 6. Erlaubte OBJ-Werte – Whitelist (Auszug)

- HULL – Rumpf, casco, هيكل
- SHIP – Schiff, navio, سفينة
- SAILING_SHIP – Segelschiff, veleiro, سفينة شراعية
- PATIENT – Patient, paciente, مريض
- TABLE – Tisch, mesa, طاولة
- HOUSE – Haus, casa, بيت
- DOLPHIN – Delfin, golfinho, دلفين
- GIRL – Mädchen, menina, فتاة
- SUNSET – Sonnenuntergang, pôr do sol, غروب الشمس
- BANK – Bank, banco, بنك – nur mit DOM, sonst AMBIG
- POWER – Strom, nur mit DOM:ELECTRICITY, sonst AMBIG
- SUPPLY – nicht erlaubt, erfunden
- DOCTOR, CARPENTER – nicht erlaubt als OBJ, das sind Rollen, kein OBJ

## 7. 3-KS Architektur

KS1 Edge Mensch zu KE: Übersetzt, nutzt Wörterbuch, prüft DOM-Ableitung.
KS2 Arbeiter KE zu KE: Prüft KS1, korrigiert AMBIG / UNSICHER, schreibt Codes nicht um, kein Menschensprache-Overhead.
KS3 Antwort KE zu Mensch: Klartext zuerst, Code danach, prüft AMBIG / UNSICHER / Freigabe.

## 8. Analyzer und Ziffern

Analyzer: Nur check, roundtrip, report, Zuschauer, Standard AUS.
Ziffern: Nur Codierung, Standard AUS, nur zwischen KS / Sub-Agenten.

## 9. Sprachen

- en – Englisch, Hauptsprache, KE-Code Sprache.
- de – Deutsch, zweite Sprache, TEXT in Deutsch erlaubt, KE-Code trotzdem Englisch.
- pt – Portugiesisch Brasilien, Skelett, KANDIDAT.
- ar – Arabisch Ägypten, Skelett, KANDIDAT.
- zh – Chinesisch, Platzhalter.

## 10. OpenVINO – Andockung

Andocken, nicht neu erfinden. Siehe OPENVINO_ANDOCKUNG_v1.9.9.md

## 11. Messung

Siehe MESSPLAN_v1.9.9.md. Netto-Formel, Goldstandard, 30 % Netto nach Overhead, sonst Compiler AUS.

## 12. Recht und Geschäft

Havers allein macht nichts gesetzeskonform. Forschung, kein Verkauf jetzt. Siehe recht/.
