# Checkliste Testlauf Havers v1.9.7

## Vor dem Test
- [ ] v1.8 nicht angefasst, bleibt FEST
- [ ] Wörterbuch v1.9.7 eingefroren, Version und Hash notiert
- [ ] Tokenizer des Zielmodells festgelegt, Name und Version notiert
- [ ] Alle drei Varianten A, B, C mit gleichen Prompts vorbereitet
- [ ] Rohlog Ordner angelegt

## Während Test
- [ ] 100 Nachrichten durchlaufen, 40 Typ 1, 30 Typ 2, 30 Typ 3
- [ ] Typ 1 nur @m12 + Delta, kein Volltext
- [ ] Typ 2 nur @v1.9.7 + Delta, kein Regelwerk kopieren
- [ ] Typ 3 immer Volltext, nie kürzen, ACT=ASK gesetzt
- [ ] Wörterbuch in Session nicht geändert, sonst Cache Bruch notieren
- [ ] Alle Tokens, Latenz, Fehler notiert

## Nach Test
- [ ] Tokens netto berechnet, Parser und Hop Kosten abgezogen
- [ ] Fehlerquote berechnet, erfundene Tags gezählt
- [ ] Log Lesbarkeit geprüft, Mensch kann Log lesen
- [ ] Kill Schalter geprüft: Netto unter 30 Prozent oder Fehlerquote schlechter = FAIL, Compiler aus
- [ ] Ergebnisse ohne Prozent Behauptungen ohne Protokoll festhalten
- [ ] Kein Verkauf, kein Marketing, nur Forschung, bis alle drei Fertig Kriterien stehen
