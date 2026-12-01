# Messprotokoll - Havers v1.9.7, 100 Nachrichten Loop

## Ziel
Ehrliche Kostenbasis, kein Wunschwert. Messen, ob Havers Compiler Typ 1 Handover netto billiger und fehlerärmer macht als Deutsch oder Markdown.

## Was gemessen wird, getrennt für Typ 1, Typ 2, Typ 3
- Tokens mit echtem Tokenizer des Zielmodells, nicht Zeichen / 4. Zeichen / 4 ist falsch, Großbuchstaben und Klammern tokenisieren schlechter.
- Latenz, Zeit bis erstes Token und Gesamtzeit, in Sekunden, mit Methode und Umgebung notieren.
- Fehlerquote: Wie viele Antworten sind falsch, wie viele haben erfundene Tags, wie viele haben ACT=ASK richtig gesetzt.
- Cache Bruch: Was passiert, wenn Wörterbuch sich ändert. Wörterbuch in Session nie ändern, sonst Cache bricht.
- Lesbarkeit Log: Kann Mensch Log lesen, Ja / Nein, mit Beispiel.
- Rohlogs: Alle Prompts, alle Antworten, alle Token Zahlen aufbewahren. Ohne Rohlogs ist jede Zahl FEHLT.

## Varianten
A) Kurzes Deutsch, Baseline.
B) Havers-Light mit Referenzen, @m12 + Delta.
C) Volles Havers alt, v1.9.6 Stil, zum Vergleich.

## Kriterium, vorher fest, Kill Schalter
Havers-Light gilt als bestanden, nur wenn alle drei erfüllt sind:
1. Netto Tokens mindestens 30 Prozent weniger als Baseline A, nach Abzug von Parser, Validator, Registry Hop und Cache Kosten.
2. Fehlerquote gleich oder besser als Baseline A.
3. Log für Mensch lesbar, Ja.
Wenn einer nicht erfüllt ist, gilt Test als FAIL. Compiler schaltet sich selbst ab. Havers bleibt dann nur als Wörterbuch als Prüf Tool, nicht als Sparer. So benennen wir es dann auch.

## Was nicht gemessen wird
- Keine Wissensfragen wie Weltall. Die messen Wissen, nicht Handover.
- Keine Einzelnachricht allein. Nur Kette mit Handover zählt.
- Keine Prozent Zahlen ohne Protokoll, Tokenizer, Prompt, Wörterbuch Version, Rohlog.

## Auswertung, Vorlage
| Variante | Typ | Tokens gesamt | Tokens netto | Latenz | Fehlerquote | Log lesbar | Bestanden Ja/Nein |
| A Deutsch | Typ 1 | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT |
| B Havers-Light | Typ 1 | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT |
| C Volles Havers | Typ 1 | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT | FEHLT |
Gleiche Tabelle für Typ 2 und Typ 3. Alle Felder mit FEHLT lassen, bis gemessen.

## Hinweise
- TOON, UAL, Handoff Tax, IEEE ADDR Zahlen sind FEHLT, nicht in Begründung verwenden, bis Primärquelle und eigene Replikation da sind.
- 62 Prozent Kurve aus v1.0 bis v1.8 ist FEHLT, nicht verwenden.
- Gesetzeskonform durch Wörterbuch ist nicht belegt, nicht behaupten. Nur Rückverfolgbarkeit und Audit.
