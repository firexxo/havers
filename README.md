# Havers v1.8 - Festgehalten
Ein zentrales Wörterbuch für Menschen, eine zentrale KI Sprache die den Wörterbuch Wörtern folgt, zurück verfolgbar, Mensch kann mitlesen.

## Hauptgedanke
- Wörterbuch klein und stabil, Lerndatei getrennt
- Cache häufige Wörter lokal, Hot Cache, Kosten niedrig
- Sprache lernt, ohne viele Token
- Fehler bleiben sichtbar und werden gelernt, nicht gelöscht
- Arzt und Tischler können gleiches Wort in anderem Zusammenhang meinen, Domäne entscheidet
- Bilder: Geometrie, Position, Relation, Perspektive nie wegkürzen
- Schneller, einfacher, billiger, ohne Korrektheit zu opfern

## Struktur
- /dict/HAVERS_DICT_v1.8.json - zentrales Wörterbuch, Kern
- /learn/HAVERS_LEARN_v1.8.json - Lerndatei, Fehler, Domänen Overlays
- /tests/HAVERS_NORMAL_HART_TEST_v1.8.md - Mittel 5/5, Hart 5/5
- /examples/song_positiv.md - Positiver Song, 37.8% gespart
- /examples/bild_test.md - Bild Test, kein Schnauze Fehler

## Kosten
- v1.8: 62% unter Deutsch, 55.3% unter Linguine Token Kosten
- 0.38 Euro pro 1000 Nachrichten à 200 Token Basis, vs Linguine 0.85 Euro, vs Deutsch 1.00 Euro

## Nächste Updates
- v1.9: DeepL Ergebnis einarbeiten, sobald es vorliegt, als eigener Branch, nicht in v1.8 ändern
- Tests mit anderen KIs: Dateien aus /dict und /learn hochladen, gleiche Tests laufen lassen, Ergebnisse in /tests vergleichen
- Nicht warten auf DeepL, parallel testen, DeepL später mergen

## Status
v1.8 FESTGEHALTEN 2026-11-29. Nächste Änderungen nur als v1.9.
