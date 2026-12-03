# Changelog Havers v1.9.9 ALPHA – SammelFix aus 3 Tests

## v1.9.9 ALPHA – SammelFix

Tests:
- DeepSeek v1.9.8, 7 Fehler, AMBIG 2, fast geraten 3
- Perplexity v1.9.8, 7 Fehler, AMBIG 4, fast geraten 5
- Gemini v1.9.8, 5 Fehler, AMBIG 4, fast geraten 2

Fixes:
1. KE-Codes strikt Englisch, alte deutsche Codes nur Alias.
2. DOM-Ableitung aus Wörterbuch erlaubt wenn eindeutig, sonst AMBIG. Satz 6 Strom jetzt AMBIG.
3. AMBIG vs UNSICHER vs KANDIDAT klar getrennt.
4. Kein DOM:AMBIG, DOM:NONE, DOM:?.
5. Satz-Isolation, kein DOM-Erben aus vorherigem Satz.
6. PT/AR = KANDIDAT, nicht UNSICHER.
7. Bild-DOM = Subjekt-DOM, kein IMAGE/SCENE. POS, REL, PERSP, GEOM Pflicht, PERSP:UNSPECIFIED erlaubt.
8. KS1/KS2 gleiche Codes, KS2 prüft KS1, schreibt nicht um.
9. Roundtrip nur OK wenn Code identisch.
10. Erlaubte Felder Liste, SUBJ nicht erlaubt.
11. Freigabe-Mechanismus: FREIGABE: JA + Datum + Quelle.
12. Liste erlaubter DOM / ACT / OBJ in Spec + Wörterbuch.

Nicht geändert:
- v1.8 FEST unangetastet.
- v1.9.8 ALPHA bleibt bestehen.
- Fehler bleiben sichtbar, nicht gelöscht.
- Geometrie nie komprimieren.
- Forschung, kein Verkauf.

Bekannt offen:
- SammelFix braucht Retest mit v1.9.9 Text, 3 fremde KIs oder eigene Sub-Agenten + Phase 6.
- Messlauf, Tokenizer, Goldstandard-Messung FEHLT.
- Perplexity, DeepSeek, Gemini haben alle unterschiedliche DOMs erfunden, das zeigt wie wichtig Whitelist ist.
