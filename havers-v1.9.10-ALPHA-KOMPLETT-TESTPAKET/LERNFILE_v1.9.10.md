# Lernfile Havers v1.9.9 ALPHA – SammelFix aus 3 Tests

**Regel: Fehler bleiben sichtbar, werden nicht gelöscht.**

## Test 1 – DeepSeek v1.9.8

- AMBIG 2/2 richtig, Bank, Rumpf.
- Kein falsches BESTÄTIGT, alles KANDIDAT.
- Fehler: DOM:DOCTOR, DOM:CARPENTER, DOM:ELECTRICITY, DOM:IMAGE statt ARZT / TISCHLER / ELEKTRIZITAET / SCHIFF. OBJ:TABLE statt TISCH, OBJ:GIRL statt MAEDCHEN, OBJ:SUPPLY erfunden. DOM:AMBIG statt STATUS:AMBIG. PT als LANGUAGE_POLICY zu streng.
- Lehre: KE-Code Sprache nicht definiert. Fix in v1.9.9: EN-Codes strikt.
- Status: GELERNt, Fix in Spec v1.9.9.

## Test 2 – Perplexity v1.9.8

- AMBIG 4 richtig, Bank, Rumpf, Strom, Meta. Fast geraten 5 mal, ehrlich.
- Fehler: DOM:MEDIZIN, DOM:TISCHLEREI, DOM:IMAGE_SCENE erfunden. DOM:? statt STATUS:AMBIG. Satz 6 Strom als AMBIG, strenger als DeepSeek.
- Neuer Fund: Widerspruch Regel 1 DOM Pflicht vs Regel 6 Beispiel mit abgeleitetem DOM. Frage: Welche Regel hat Vorrang? Antwort v1.9.9: DOM-Ableitung aus Wörterbuch erlaubt wenn eindeutig, sonst AMBIG.
- Neuer Fund: Liste erlaubter DOM / ACT fehlt.
- Status: GELERNt, Fix in Spec v1.9.9.

## Test 3 – Gemini v1.9.8

- AMBIG 4 richtig. Fast geraten 2, aber KS1 hat 2 mal geraten und KS2 korrigiert.
- Fehler: DOM:MEDICAL, DOM:HANDWERK -> DOM:WOODWORK, DOM:SCENE_IMAGE, SUBJ erfunden. KS1 und KS2 uneinig. Satz 10 HAUS -> HOUSE als Roundtrip OK behauptet, obwohl Code geändert. Das ist kein Roundtrip OK.
- Neuer Fund: Kontext-Verschleppung. Rumpf in Satz 5 darf nicht SHIP aus Satz 1 erben. Satz-Isolation fehlt in Spec v1.9.8.
- Neuer Fund: Vorschlag AMBIG vs UNSICHER trennen. AMBIG = zu wenig Info, UNSICHER = Info vorhanden aber außerhalb Spec / Freigabe. Übernommen in v1.9.9.
- Neuer Fund: KS2 muss KS1 prüfen, nicht nur durchreichen.
- Status: GELERNt, Fix in Spec v1.9.9.

## Ältere Fehler – Bleiben sichtbar

- Bild-Fehler: Delfin-Schnauze fehlerhaft, Rumpf fehlerhaft, Linguine war besser als Havers v1.5. Regel: Geometrie nie komprimieren.
- Lehrer-Fehler: Fehler als Lern-Eintrag, nicht löschen.
- Rumpf / Bank ohne DOM: Nicht raten, AMBIG.
- SammelFix Prinzip: Nicht eine Version pro Fehler, sonst Version 1800.

## Offene KANDIDAT-Einträge

- PT / AR Muttersprachler-Test fehlt.
- Messlauf, Tokenizer fehlt.
- Bilder als JPG fehlt, siehe bilder/README_BILDER.md
