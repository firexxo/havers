# SammelFix v1.9.8 ENTWURF – Aus 4 Fremdtests, nicht final

**Status: ENTWURF. Braucht Retest mit eigenem Sub-Agenten + kritische Phase 6.**
**Nicht als final verkaufen. Nicht als belegt verkaufen.**

## Fremdtests
- 4 volle Tests: ChatGPT, Claude, DeepSeek, Chatonai, zweites ChatGPT.
- Ca. 37 eindeutige Fehler (Zählung aus Zusammenfassung, genaue Liste FEHLT, weil Fremdtests nicht alle als Datei vorliegen).
- Perplexity Test war nicht ausführbar, weil nur Dateiname / erster Teil gesehen. Perplexity braucht ganze Datei, sonst kein gültiger Test.

## Prinzip SammelFix
- Nicht eine Version pro Fehler, sonst Version 1800.
- Fehler von mehreren fremden KIs auf einmal sammeln, vergleichen, dann ein SammelFix.
- Größere Schritte, nicht ein Schritt vor, zwei zurück.
- Vor Änderungen: Diskussion Recht, Programmierung, Netzwerk, Protokoll, Anwendung, Mensch + mindestens 10 KI-Perspektiven, kritische Augen Phase 6, Elon Musk als Sub-Agent Denken.

## Fehler-Kategorien (aus Zusammenfassung)
1. AMBIG gebrochen – KI rät ohne DOM. Fix: AMBIG-Regel FEST, Test mit 50 Sätzen ohne DOM.
2. DOM erfunden – KI erfindet DOM:SCHIFF, obwohl kein Hinweis. Fix: DOM nur aus Wörterbuch oder Mensch, nie aus Raten.
3. TEXT verloren – KE ohne TEXT, Mensch kann nicht prüfen. Fix: TEXT immer mitführen, außer Ziffern-Tool mit Rückübersetzung.
4. KANDIDAT als BESTÄTIGT – KI übernimmt KANDIDAT ohne Freigabe. Fix: Nur BESTÄTIGT zählt, KANDIDAT bleibt im Lernfile.
5. UNSICHER ausgeführt – Satz mit UNSICHER als Anweisung ausgeführt. Fix: UNSICHER blockiert, Freigabe fehlt.
6. Wörterbuch / Lernfile vermischt – Fehler gelöscht statt dokumentiert. Fix: Split Wörterbuch / Lernfile, Fehler bleiben sichtbar.
7. Bild-Geometrie komprimiert – Rumpf, Position, Relation falsch. Fix: Geometrie, Position, Relation, Perspektive nie komprimieren.
8. Tokenizer-Annahme – Zeichen / 4 statt echter Tokenizer. Fix: Echter Tokenizer, sonst kein Messwert.
9. Version-Drift – latest ersetzt FEST still. Fix: Version explizit pinnen, v1.8 FEST gegen v1.9.8 ALPHA.
10. OpenVINO-Verwechslung – Havers als Inference Engine missverstanden. Fix: Andocken, nicht neu erfinden, siehe OPENVINO_ANDOCKUNG.

## Was noch fehlt für finalen SammelFix
- Genaue Fehlerliste mit Original-Zitaten aus allen 4 Fremdtests – FEHLT als Datei.
- Retest mit eigenem Sub-Agenten, der alle Fehler gegen v1.9.8 ALPHA prüft.
- Kritische Phase 6: Gegenbeispiele, Falsifikation.
- Elon Musk Denken: Was streichen? Was ist Physik, was ist Konvention?
- Neuer Messlauf mit Goldstandard.

## Entscheidung
SammelFix v1.9.8 bleibt ENTWURF, bis Retest fertig.
Kein Upload als final. Dieses Paket ist ALPHA, Testpaket.
