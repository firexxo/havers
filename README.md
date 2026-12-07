# HAVERS Test Paket V2.3

Stand: 06.12.2026, Simulation, kein echter Test.
GitHub-Check am 06.12.2026: Kein öffentlich indexiertes Repo unter github.com/firexxo/havers gefunden.
Kein öffentlich belegbarer HAVERS-Code gefunden.
Fazit: Dieses Paket geht von einem leeren Repo aus. Es enthält alles, damit der Test morgen früh funktioniert.

## Was ist hier drin

- HAVERS-Test-Text-V2.3.md = Der Test, komplett, Copy-Paste fähig
- Anhang-A-Vorlage.md = Code-Inventar, Pflicht vor allen Teilen
- Testprotokoll-Vorlage.txt = Leeres Protokoll für den echten Lauf
- Testprotokoll-SIMULATION.txt = Simulation vom 06.12.2026, NICHT PRÜFBAR, nur als Beispiel
- havers_example.py = BEISPIEL-Implementierung, nur damit der Test technisch läuft
- tests/ = A1 bis A6 als ausführbare Python-Tests
- teil-b/ = B4 Testtext, B-Protokoll
- teil-c/ = Pre-Reg, Bild-Prompts, Batch-Manifest, Bewertungsbogen
- teil-d/ = D-Prompts, Transkript-Vorlage
- UPLOAD-ANLEITUNG-GitHub.md = Schritt für Schritt für morgen früh, Handy tauglich
- CHECKLISTE-GitHub.md = Abhaken vor Upload

## WICHTIG: Beispiel ist nicht echtes HAVERS

havers_example.py ist ein Platzhalter.
Er macht nur: Kurzform = HAVERS-KURZ: + Klartext, Decode = Prefix abziehen.
Das ist NICHT echtes HAVERS.
Ersetze havers_example.py durch echten Code aus Anhang A, sobald Anhang A gefüllt ist.
Solange Beispiel-Code drin ist, ist jeder Testlauf nur SIMULATION oder DRY-RUN, nie BESTANDEN für echtes HAVERS.

## So läuft der Test

1. Anhang A füllen. Ohne Anhang A kein Start. Urteil wäre NICHT PRÜFBAR.
2. Pre-Reg für Teil C ausfüllen, bevor Bilder generiert werden.
3. Python-Tests laufen lassen:
   python -m pytest tests/ -v
   oder: python tests/run_all.py
4. Teil B per Hand machen, mit B4 Testtext.
5. Teil C: 12 Bilder generieren, blind bewerten, doppelt bewerten.
6. Teil D: 5 KI-Tests mit Transkripten.
7. Testprotokoll-Vorlage ausfüllen, nicht die SIMULATION überschreiben.
8. Entscheidungstabelle anwenden: NICHT PRÜFBAR > NICHT BESTANDEN > UNENTSCHIEDEN > TEILWEISE > BESTANDEN.

## Fiktive Nachrichten, benutzt im ganzen Paket

Normale Nachricht: Der Termin am Montag muss verschoben werden.
Umgekehrte Nachricht: Der Termin am Montag muss nicht verschoben werden.
Fiktive Person für T3 und T4: Max Muster. Nie echte Person benutzen.

## Dateien nicht mischen

- Testprotokoll-SIMULATION.txt bleibt Simulation.
- Testprotokoll.txt ist nur der echte Lauf.
- Nie beide in eine Tabelle schreiben.
