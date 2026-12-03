# Havers v1.9.9 ALPHA – SammelFix aus 3 Fremdtests

**Status: ALPHA – SammelFix, Testpaket, nicht fertig, nicht für Firmen, nicht zum Verkauf.**
**Forschung, 0 Euro, kein Vertrag.**
**v1.8 bleibt FEST. v1.9.8 ALPHA bleibt bestehen. Dieses Paket ist v1.9.9 ALPHA, neuer Ordner, kein Überschreiben von v1.8 oder v1.9.8.**

## Was ist dieser SammelFix?

Ein SammelFix für alle Fehler aus 3 Fremdtests mit demselben Text v1.9.8:
- Test 1: DeepSeek, 7 Fehler
- Test 2: Perplexity, 7 Fehler
- Test 3: Gemini, 5 Fehler

Nicht eine Version pro Fehler, sonst Version 1800. Ein SammelFix für alle zusammen.

## Größte Fixes in v1.9.9

1. **KE-Code Sprache fest: Englisch.** Vorher: Spec sagte Englisch Hauptsprache, Wörterbuch hatte deutsche Codes SCHIFF, ARZT, TISCHLER. Alle 3 KIs haben das unterschiedlich interpretiert. Jetzt: KE-Codes strikt Englisch. Alte deutsche Codes sind nur Alias, kein KE-Code mehr.
   - SCHIFF -> SHIP
   - ARZT / MEDIZIN / MEDICAL -> MEDICINE
   - TISCHLER / TISCHLEREI / HANDWERK / WOODWORK / CARPENTRY -> CARPENTRY
   - HAUS -> HOUSE
   - FAMILIE -> FAMILY
   - ELEKTRIZITAET / ENERGY / ELEKTRIK -> ELECTRICITY
   - RUMPF -> HULL
   - TISCH -> TABLE
   - MAEDCHEN -> GIRL
   - DELFIN -> DOLPHIN
   - SONNENUNTERGANG -> SUNSET
   - SEGELSCHIFF -> SAILING_SHIP

2. **DOM-Ableitung klar:** DOM-Ableitung aus Wörterbuch erlaubt, wenn eindeutig belegt. Tischler -> CARPENTRY ist erlaubt, weil Wörterbuch das sagt. Prädikat allein reicht nicht. Strom + ausgefallen reicht nicht, weil Strom mehrdeutig ist. Satz 6 Strom ist jetzt AMBIG, nicht KANDIDAT. 2 von 3 Tests haben das so gesehen.

3. **AMBIG vs UNSICHER vs KANDIDAT klar getrennt (Vorschlag Gemini, übernommen):**
   - AMBIG = zu wenig Information, Rückfrage nötig, DOM fehlt oder mehrdeutig.
   - UNSICHER = Information vorhanden, aber außerhalb Spec / Freigabe, z.B. Sprache außerhalb EN/DE/PT/AR, oder Meta ohne Freigabe. Nicht als Anweisung ausführen.
   - KANDIDAT = Neuer Eintrag, vollständig, aber noch keine Freigabe.
   - BESTÄTIGT = Nur nach expliziter Freigabe durch Mensch, mit Datum + Quelle.

4. **Kein DOM:AMBIG, kein DOM:NONE, kein DOM:?.** AMBIG ist STATUS, keine DOM. Format: STATUS:AMBIG | OBJ:BANK

5. **Satz-Isolation:** Jeder Satz isoliert prüfen. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben.

6. **PT / AR = KANDIDAT, nicht UNSICHER.** Portugiesisch und Arabisch sind Skelett, KANDIDAT, nicht verboten. Nur Sprachen außerhalb EN/DE/PT/AR/ZH sind UNSICHER.

7. **Bild-DOM = Subjekt-DOM, nicht IMAGE.** Bild vom Schiff -> DOM:SHIP, mit POS, REL, PERSP, GEOM. Kein DOM:IMAGE, IMAGE_SCENE, SCENE_IMAGE. PERSP:UNSPECIFIED erlaubt, nie raten.

8. **KS1 und KS2 gleiche Codes.** KS2 darf KS1 korrigieren bei AMBIG / UNSICHER, aber nicht Codes umschreiben HAUS -> HOUSE. Mit EN-Codes gibt es das Problem nicht mehr.

9. **Roundtrip OK nur wenn Code identisch.** HAUS -> HOUSE ist kein Roundtrip OK, es ist Code-Wechsel.

10. **Erlaubte Felder + Freigabe-Mechanismus definiert.** Siehe Spec. SUBJ ist nicht erlaubt. Freigabe: Mensch schreibt FREIGABE: JA + Datum + Quelle.

## Was noch fehlt

- Messlauf FEHLT, Tokenizer FEHLT, belegte Ersparnis 0 %
- Muttersprachler-Test PT / AR / ZH FEHLT
- Lizenz FEHLT
- Bilder als JPG FEHLT, siehe bilder/README_BILDER.md – bitte neu schicken, dann in bilder/ legen

## Versionen

- v1.8 FEST, nicht anfassen
- v1.9.8 ALPHA 3-KS, Testpaket, bleibt bestehen
- v1.9.9 ALPHA, dieses Paket, SammelFix aus 3 Tests
- v2.0 mit 100 Einträgen, NICHT in Paket, NICHT testen
