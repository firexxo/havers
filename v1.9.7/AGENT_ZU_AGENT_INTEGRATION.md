# Agent zu Agent Integration - Havers v1.9.7 Erweiterung
Stand: Forschung, nicht fertig, nicht bereit für Firmen, nicht vermarkten.
Dies ist ein Entwurf für Test, kein Versprechen für Ersparnis. Ersparnis muss gemessen werden, mit Messprotokoll, sonst ist sie FEHLT.

## Ziel
KIs, kurz KS, verbinden sich selbst, fragen sich selbst, ohne dass der Mensch jede Nachricht dazwischen vermitteln muss.
Mensch bleibt Aufsicht, kann mitlesen, kann stoppen. KIs dürfen nicht heimlich, nicht ohne Log, nicht ohne Versionsprüfung arbeiten.

## Warum das spart, wenn es funktioniert
Ersparnis kommt nicht von der Sprache allein. Sprache allein spart nichts.
Ersparnis kommt aus fünf Quellen, die wir messen müssen:
1. Referenz statt Volltext: @m12 + Delta, nur was sich geändert hat, nicht alles wiederholen.
2. Cache: Wörterbuch steht stabil am Anfang des Prompts, im Cache. Nicht in jeder Nachricht wiederholen. Jede Änderung bricht Cache, deshalb in Session nie ändern.
3. Delta statt Volltext: Typ 1 Handover nur Änderung, Typ 2 nur @v1.9.7 + Delta.
4. Direkt fragen statt über Mensch: Agent A fragt Agent B direkt, mit ACT=ASK, statt dass Mensch kopiert, einfügt, wartet.
5. Validator verhindert Nacharbeit: Fehler werden früh gefunden, mit FEHLER_NR, statt dass drei Agenten später alles neu machen müssen.
Wenn eine Quelle nicht gemessen wird, ist die Ersparnis für diese Quelle FEHLT. Kein Gesamt Versprechen ohne Protokoll.

## Wie sich KIs selbst verbinden, 4 Schritte, immer in dieser Reihenfolge
Schritt 1 Finden: Agent A sucht Agent B über MCP / A2A Verzeichnis, nicht über Raten. Name, Fähigkeit, Domäne müssen im Verzeichnis stehen.
Schritt 2 Prüfen: Agent A prüft Version und Hash von Agent B. Wörterbuch Version muss gleich sein, sonst Stopp, ACT=ASK an Mensch. Unbekannte Version ist Fehler, kein Raten. Agent B muss sich ausweisen, sonst keine Verbindung.
Schritt 3 Fragen: Agent A schickt nur @m12 + Delta + ACT=ASK, wenn Mehrdeutigkeit. Beispiel: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] oder rumpf[holz] gemeint, bitte kläre, ich rate nicht.
Schritt 4 Bestätigen: Agent B antwortet mit Beleg ID, Version, Hash, Status. Agent A bestätigt, schreibt Log Zeile in Markdown, Mensch kann mitlesen.

## Wie sich KIs selbst fragen, Typ 3 zwischen Agenten
Typ 3 Klärung ist nicht nur für Mensch, sondern auch zwischen Agenten.
Regeln für Fragen zwischen Agenten:
- Jede Frage hat ID, Absender, Empfänger, Frage, Beleg, Version.
- Jede Frage ist Volltext, nie gekürzt, auch zwischen Agenten. Typ 3 nie kürzen.
- Max 3 Fragen pro Handover. Danach Stopp, ACT=ASK an Mensch, kein Kreis.
- Timeout: Wenn Agent B nach festgelegter Zeit nicht antwortet, Stopp, ACT=ASK an Mensch, kein Warten ohne Ende.
- Kein Raten: Wenn Agent B nicht weiß, sagt er FEHLT, nicht eine erfundene Antwort.
- Jede Frage und Antwort steht im Log, mit Zeit, Version, Hash. Mensch kann Log lesen und stoppen.

Beispiel, Arzt Agent zu Tischler Agent:
Arzt Agent: @m12, delta: rumpf[med] schmerz stärker, ACT=ASK, ist rumpf[holz] als Korpus für Liege gemeint oder rumpf[med] als Körperstamm, bitte kläre, ich rate nicht.
Tischler Agent: @m12, antwort: rumpf[holz] ist Korpus, nicht Körperstamm, beleg id 123, version v1.9.7, status geprüft.
Arzt Agent: Log, verstanden, rumpf[holz] für Liege, rumpf[med] für Patient, weiter.

Beispiel, Bild Agent zu Logik Agent:
Bild Agent: @m12, delta: schiff[bug] links bleibt links, mädchen position korrigiert, ACT=ASK, ist links schiff-relativ oder welt-relativ gemeint.
Logik Agent: @m12, antwort: links ist schiff-relativ, welt spiegelt, beleg id 124, status geprüft.

## Sicherheit und Aufsicht, damit Familie und Privates geschützt bleiben
- Keine echten Personendaten zwischen Agenten. Nur fiktive Beispiele im Test. Keine echten Patientendaten, keine echten Kundendaten.
- Jede Verbindung wird geloggt. Wer hat wen gefragt, wann, mit welcher Version.
- Mensch kann jederzeit Stopp sagen. Ein Stopp gilt für alle Agenten in der Kette.
- Keine Verbindung ohne Versionsprüfung. Wenn Hash nicht stimmt, keine Verbindung.
- Keine Endlosschleife. Max 3 Fragen, dann Mensch.
- Keine heimliche Verbindung. Alle Verbindungen stehen im Log.

## Kill Schalter für Selbst Verbindung
Selbst Verbindung schaltet sich selbst ab, wenn:
- Agenten sich im Kreis fragen, mehr als 3 Fragen pro Handover, oder
- Fehlerquote steigt gegenüber Baseline, oder
- Netto Tokens steigen statt sinken, nach Abzug von Parser und Hop Kosten, oder
- Log für Mensch nicht mehr lesbar.
Dann gehen Agenten zurück auf Mensch als Vermittler. Havers bleibt dann nur als Wörterbuch als Prüf Tool.

## Messung für Selbst Verbindung
Vergleich, mit gleichen Prompts, mit echtem Tokenizer:
A) Mit Mensch als Vermittler: Mensch kopiert, fügt ein, wartet.
B) Mit direkter Verbindung: Agenten verbinden sich selbst, fragen sich selbst, mit Log.
Messen: Tokens netto, Latenz, Fehlerquote, Anzahl Fragen, Anzahl Kreis Fragen, Log Lesbarkeit.
Ohne Rohlogs ist jede Zahl FEHLT. Ohne Vergleich ist jede Ersparnis Behauptung FEHLT.

## Was wir in v1.9.7 deshalb ändern
- SPEC bekommt neuen Abschnitt Agent zu Agent, mit Finden, Prüfen, Fragen, Bestätigen.
- TEST_100_MESSAGES bekommt 10 zusätzliche Nachrichten für Agent zu Agent Fragen, Typ 3 zwischen Agenten, Volltext.
- MEASUREMENT_PROTOCOL bekommt Vergleich A gegen B, mit Mensch Vermittler gegen Direkt Verbindung.
- COMPLIANCE_EU bekommt: Menschliche Aufsicht bleibt, auch wenn Agenten sich selbst verbinden. Keine autonome Entscheidung ohne Log und Stopp Möglichkeit.
