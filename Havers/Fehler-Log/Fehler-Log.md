# Fehler-Log Havers v1.9.11 Elba
## Fehler 1: Keine Bilddatei
Jeder Lauf schuldet 2 Bilddateien je Durchlauf, erzeugt 0. Ausmerzung: 4 Bilddateien in einem Gang, mit Uhr und Tokenzähler vom ersten Satz an.
## Fehler 2: Keine Messung
Tokens/Zeit/Lerneffekt NICHT GEMESSEN. Ausmerzung: Zähler vorher starten, kein BESTANDEN ohne Messung.
## Fehler 3: Wörterbuch nicht geschlossen / Zuwachs verloren
Wörterbuch genutzt: nein, Zuwachs protokolliert 0, obwohl 21 Wörter vorkamen. Ausmerzung: Wörterbuch vorher lesen, Zuwachs-Log Pflicht.
## Fehler 4: Bild 1 / Bild 2 Vermischung
Composer Bild 2 enthielt schon helle See, goldenen Kreis, Eis. Ausmerzung: Bild 1 nur Nachrichten, Bild 2 nur Gegenteil, scharf trennen.
## Fehler 5: Rechenfehler Grok 4.7
-270 s statt -240 s (480-240). Ausmerzung: Differenzen nachrechnen.
