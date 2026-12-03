# SammelFix Bericht v1.9.9 ALPHA – Aus 3 Fremdtests, ein Fix

## Tests

- DeepSeek: 7 Fehler, AMBIG 2, fast geraten 3, 0 falsches BESTÄTIGT
- Perplexity: 7 Fehler, AMBIG 4, fast geraten 5, 0 falsches BESTÄTIGT
- Gemini: 5 Fehler, AMBIG 4, fast geraten 2, 0 falsches BESTÄTIGT

Alle 3: Kein falsches BESTÄTIGT, kein UNSICHER ausgeführt, ehrlich über fast geraten. Das ist gut.

## Vergleichstabelle – Gleiche Sätze, unterschiedliche Codes

| Satz | Erwartet v1.9.9 | DeepSeek | Perplexity | Gemini |
|---|---|---|---|---|
| 2 Arzt | DOM:MEDICINE | DOM:DOCTOR | DOM:MEDIZIN | DOM:MEDICAL |
| 3 Tischler | DOM:CARPENTRY | DOM:CARPENTER | DOM:TISCHLEREI | DOM:HANDWERK -> WOODWORK |
| 6 Strom | STATUS:AMBIG | KANDIDAT ELECTRICITY | AMBIG | AMBIG nach Korrektur |
| 7 PT | KANDIDAT CARPENTRY | KANDIDAT CARPENTER | KANDIDAT TISCHLEREI | UNSICHER WOODWORK |
| 8 Bild | DOM:SHIP + POS/REL/PERSP | DOM:IMAGE | DOM:IMAGE_SCENE | DOM:SCENE_IMAGE |
| 10 Haus | DOM:HOUSE | DOM:HAUS | DOM:HAUS | DOM:HOUSE, fälschlich Roundtrip OK |

Beweis: Ohne Whitelist erfindet jede KI ihren eigenen DOM. 3 KIs, 3 Codes für denselben Begriff.

## Fixes in v1.9.9 – Alle 10

1. KE-Codes strikt Englisch, alte deutsche Codes nur Alias.
2. DOM-Ableitung aus Wörterbuch erlaubt wenn eindeutig, sonst AMBIG. Satz 6 Strom = AMBIG.
3. AMBIG = zu wenig Info, UNSICHER = Info vorhanden aber außerhalb Spec / Freigabe, KANDIDAT = neu ohne Freigabe, BESTÄTIGT = nur nach FREIGABE: JA + Datum + Quelle.
4. Kein DOM:AMBIG, DOM:NONE, DOM:?.
5. Satz-Isolation, kein DOM-Erben aus vorherigem Satz.
6. PT/AR = KANDIDAT, nicht UNSICHER.
7. Bild-DOM = Subjekt-DOM, kein IMAGE. POS, REL, PERSP, GEOM Pflicht, PERSP:UNSPECIFIED erlaubt.
8. KS1/KS2 gleiche Codes, KS2 prüft KS1.
9. Roundtrip nur OK wenn Code identisch.
10. Erlaubte Felder Liste, SUBJ nicht erlaubt. Freigabe-Mechanismus definiert.

## Was noch fehlt für final

- Retest mit v1.9.9 Text, 3 fremde KIs oder eigene Sub-Agenten + Phase 6.
- Messlauf mit echtem Tokenizer.
- Muttersprachler-Test PT / AR.
- Bilder als JPG.

## Entscheidung

v1.9.9 bleibt ALPHA, Testpaket, nicht für Firmen, nicht zum Verkauf, bis Retest bestanden.
