# Spec: Parser, Validator, Registry, Emitter - Havers v1.9.7

## 1. Parser: JSON / Deutsch -> AST
Eingabe: Agent gibt JSON oder Englisch / Deutsch aus. Niemals Pflicht, Havers zu sprechen.
Aufgabe Parser: Eingabe in AST zerlegen, Typ erkennen: Typ 1 Handover, Typ 2 Auftrag, Typ 3 Klärung.
Regel: Unbekanntes Token ist Fehler, kein Raten. Wenn Token nicht in Kern Wörterbuch oder Domänen Registry, dann Fehler, Status fehlt, ACT=ASK.
Regel: GROSSBUCHSTABEN und [DOM] Klammern sind nicht Pflicht. Parser akzeptiert kleingeschriebene Codes und Markdown.
Regel: Bei Typ 3 nie kürzen, immer Volltext.

## 2. Validator: Zwei Stufen, Gatekeeper
Stufe 1 Syntax: JSON Schema prüfen, Pflichtfelder für Typ prüfen, aber nur Felder, die für Delta nötig sind. Keine Pflichtfelder nach Klasse.
Stufe 2 Semantik: Regel Engine prüfen, Domäne passt zu Wort, z.B. rumpf[med] nur wenn Absender Arzt, sonst ACT=ASK. Beleg ID vorhanden, wenn behauptet. Fehler sichtbar lassen, nicht löschen.
Ausgabe Validator: OK oder FEHLER mit FEHLER_NR, Grund, ACT=ASK wenn Mehrdeutigkeit.
Kein Havers Token verlässt einen Agenten, ohne vom Validator geprüft zu sein.

## 3. Registry: Zentrale Schema Registry mit Hash Versionierung
Kern Wörterbuch v1.9.7 eingefroren, Version mit Hash. Änderung erzeugt neuen Hash, neue Version.
Agenten, die unbekannte Version sehen, müssen fehlschlagen, nicht raten.
Domänen Registries separat, versioniert, synchronisiert über föderierte Synchronisation, nicht über Gossip Konsens als primäre Lösung.
Lerndatei separat, darf keine stabilen Wörterbuch Einträge ändern ohne neuen Hash.
Cache: Wörterbuch steht stabil am Anfang des Prompts, im Cache. Jede Änderung bricht Cache und kostet wieder voll. Deshalb nie in Session ändern.

## 4. Emitter: Deterministisch, ohne LLM Raten
Emitter 1 Markdown: Primärer menschenlesbarer Output. Mensch liest Expansion, nicht Havers Code.
Emitter 2 JSON: Für Validierung, maschinell prüfbar.
Emitter 3 Python: Für Logik, aus validiertem AST.
Emitter 4 UAL: Nur als Vergleichsmaßstab, nicht als Transport in v1.9.7, weil v0.2 jung und binär nicht lesbar. FEHLT für echten Einsatz.
Emitter 5 Deutsch / Englisch: Expansion für Mensch im Log, nicht in jeder Nachricht. Log Zeile reicht.
Regel: Emitter darf niemals raten. Wenn Mehrdeutigkeit, dann ACT=ASK im Output.

## 5. Referenzen und Deltas
Typ 1 Handover: @m12 + Delta, nur was sich geändert hat. Beispiel: @m12, delta: schmerz stärker.
Typ 2 Auftrag: @v1.9.7 + Delta, Aufgabe, kein Regelwerk kopieren.
Typ 3 Klärung: Volltext, alle Optionen ausgeschrieben, Fehler sichtbar.
Gemeinsamer Zustand statt Nachrichtenketten. Dict im Prompt Cache, nicht in jeder Nachricht.

## 6. Kill Schalter
Compiler schaltet sich selbst ab, wenn im 100 Nachrichten Test:
- Netto Tokens unter 30 Prozent gegenüber Baseline, nach Abzug von Parser und Hop Kosten, ODER
- Fehlerquote steigt gegenüber Baseline, ODER
- Log für Mensch nicht lesbar.
Dann bleibt Havers nur als Wörterbuch als Prüf Tool.
