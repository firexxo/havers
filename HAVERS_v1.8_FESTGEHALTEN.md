# Havers v1.8 FESTGEHALTEN

Datum: 2026-11-29
Status: Festgehalten, nicht mehr ändern, nächste Updates kommen als v1.9 auf GitHub.

## Hauptgedanke, bleibt immer im Hinterkopf
Ein zentrales Wörterbuch für Menschen, eine zentrale KI Sprache die den Wörterbuch Wörtern folgt, zurück verfolgbar, Mensch kann mitlesen. Cache häufige Wörter lokal wie ein Hot Cache, damit Kosten und Token niedrig bleiben. Sprache lernt, aber ohne viele Token. Fehler bleiben sichtbar und werden gelernt, nicht gelöscht. Wörterbuch klein und stabil, Lerndatei getrennt für Fehler und Domänen. Arzt und Tischler können gleiches Wort in anderem Zusammenhang meinen, Domäne entscheidet. Geometrie, Position, Relation, Perspektive bei Bildern nie wegkürzen. Schneller, einfacher, billiger, ohne Korrektheit zu opfern.

## Regeln
- Wörterbuch: 1 Wort, 1 Kern, 1 Beispiel, keine Fehler
- Lerndatei: Fehler Log, Domänen Overlay, nur bei Bedarf laden, Lazy Load
- DOM Tag einmal pro Absatz, z.B. [DOM:SCHIFF] Rumpf = Schiffsrumpf
- Bilder: SHAPE + POS + RELATION + VIEW sind Pflicht
- Fehler bleibt sichtbar in Lerndatei, nicht im Wörterbuch
- Neues erst nach 2x richtiger Nutzung ins Wörterbuch
- Mensch kann immer mitlesen und mitdenken

## Ergebnis
Mittel 5/5, Hart 5/5, Bild ohne Schnauze Fehler, Song positiv 37.8% gespart
Kosten: 62% unter Deutsch, 55.3% unter Linguine Token Kosten, 0.38 Euro pro 1000 Nachrichten
