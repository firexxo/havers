# Havers v1.9.7 - Test Paket
Stand: Forschung, nicht fertig, nicht bereit für Firmen, nicht vermarkten.
v1.8 bleibt FEST, wird nicht angefasst. Dieses Paket ist ein neuer Ordner v1.9.7.

## Was v1.9.7 ist
Havers v1.9.7 ist KEINE Sprache, die Agenten sprechen müssen.
Havers v1.9.7 ist ein minimaler Compiler Prototyp plus Mess Harness über JSON Schema + MCP / A2A.

Agent gibt JSON oder Englisch / Deutsch aus.
Havers läuft nur unsichtbar als optionale Compiler Stage für Typ 1 Handover.
Mensch sieht nur Markdown oder Deutsch im Log, muss nichts lernen.

## Was v1.9.7 nicht ist
- Keine neue Sprache, die man lernen muss
- Kein Spar Versprechen. Alle alten Prozent Zahlen sind FEHLT und gestrichen.
- Keine 62 Prozent Kurve. Die Kurve aus v1.0 bis v1.8 widerspricht dem Weltall Test und ist bis zu einer reproduzierbaren Messung FEHLT.
- Kein gesetzeskonform durch Wörterbuch. Nur Rückverfolgbarkeit und Audit, keine Konformitäts Garantie.
- Keine Spiegelung als Pflicht, keine Pflichtfelder nach Klasse, keine GROSSBUCHSTABEN, keine [DOM] Klammern als Pflicht.
- Kein Verkauf, kein Produkt, keine Vermarktung jetzt. Erst wenn alle drei Fertig Kriterien stehen.

## Die drei Nachrichtentypen, die wir messen
Typ 1: Handover / Status Übergabe. Beispiel: Stand ist Rumpf fertig, Bank offen, übernimm ab Schritt 3.
Typ 2: Auftrag / Delegation mit Vollkontext. Beispiel: Prüfe Karte in allen Bedeutungen, liefere Tabelle.
Typ 3: Klärung / ACT=ASK / Fehler. Beispiel: ACT=ASK, Bank Möbel oder Geld, bevor ich buche.
Typ 1 spart am meisten durch Referenz. Typ 3 spart gar nichts, muss voll stehen.

## Fertig Kriterien für Firmen, vorher fest
1. Technisch fertig: Parser + Validator + Registry laufen.
2. Messbar fertig: 100 Nachrichten Loop, 30 Prozent Tokens netto, nach Abzug von Parser und Hop Kosten, bei gleicher oder besserer Fehlerquote, Log lesbar.
3. Organisatorisch fertig: Doku, Pilot mit einer Firma, rechtliche Struktur vor Verträgen.
Wenn Kriterium 2 nicht erreicht wird, schaltet sich der Compiler selbst ab. Havers bleibt dann nur als Wörterbuch als Prüf Tool.

## Dateien in diesem Paket
- CORE_DICT_v1.9.7.json: Kern Wörterbuch, eingefroren, max 50 Steuerwörter + 20 Relationen, kleingeschrieben, tokenfreundlich.
- DOMAIN_REGISTRY_EXAMPLE.json: Beispiel Domänen Registries, nicht Kern.
- SPEC_PARSER_VALIDATOR_REGISTRY.md: Spec für Parser, Validator, Registry, Emitter.
- TEST_100_MESSAGES.md: 100 Test Nachrichten, 40 Typ 1, 30 Typ 2, 30 Typ 3, mit Varianten.
- MEASUREMENT_PROTOCOL.md: Messprotokoll mit echtem Tokenizer, Tokens, Latenz, Fehlerquote, Cache Bruch, Kill Schalter.
- CHECKLIST.md: Checkliste für den Testlauf.

## Wie testen
1. Alle drei Varianten mit gleichen Prompts testen: A) Kurzes Deutsch, B) Havers-Light mit Referenzen, C) Volles Havers alt.
2. Mit echtem Tokenizer messen, nicht Zeichen / 4. Zeichen / 4 ist falsch.
3. Rohlogs aufbewahren. Ohne Rohlogs ist jede Zahl FEHLT.
4. Bei Typ 3 nie kürzen. Bei Typ 1 nur @m12 + Delta.
5. Wenn Netto unter 30 Prozent oder Fehlerquote steigt, Test als FAIL werten, Compiler abschalten.
