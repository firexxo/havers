# Havers - Zentrales Wörterbuch + eine KI Sprache

Hauptgedanke: Ein zentrales Wörterbuch für Menschen, eine zentrale KI Sprache die den Wörtern folgt, rückverfolgbar, Mensch kann mitlesen wenn er will. Häufige Wörter lokal wie Hot Cache, damit wenig Kosten und wenig Token. Sprache lernt aus Fehlern, Fehler bleiben sichtbar, werden nicht gelöscht.

## Struktur in diesem Repo

- dict/ = Wörterbuch v1.8 FEST, nicht verändern
- learn/ = Lerndatei v1.8 FEST
- tests/ = Tests v1.8
- examples/ = Beispiele v1.8
- v1.9/ = v1.9 ENTWURF, noch nicht fest
  - v1.9/dict/ = Wörterbuch v1.9, 20 Einträge, alle mit Kern + Beispiel
  - v1.9/learn/ = Lerndatei v1.9, MED, HOLZ, SCHIFF, ALLTAG, SCHIFF_BILD
  - v1.9/fehler_log/ = Fehler Log separat, eigene Datei
  - v1.9/tests/ + v1.9/examples/ = Tests und Bild Beispiel v1.9

## Regeln

1. Wörterbuch klein, 1 Wort 1 Kern 1 Beispiel, keine Fehler.
2. Lerndatei getrennt, Fehler + Domänen, nur laden wenn Domäne aktiv, Lazy Load.
3. DOM Tag einmal pro Absatz. DOM entscheidet Bedeutung. Arzt Rumpf=Torso, Tischler Rumpf=Korpus, Schiff Rumpf=Schiffskörper.
4. Bilder: SHAPE + POS + REL + VIEW Pflicht, Geometrie, Position, Relation, Perspektive nie wegkürzen. Nur Stil, Licht, Stimmung dürfen kurz sein.
5. Fehler sichtbar in Lerndatei, nicht löschen. Bug = Bug des Schiffs, Schnauze = nur Tier, Delfin.
6. Mensch mitlesen: immer Havers Code + Mensch Satz.
7. Rumpf ohne Tag: NICHT still festlegen, ACT=ASK.

## Versionen

- v1.8 FEST auf main, 4/5 im Fremd Test, Test 5 nur teilweise
- v1.9 ENTWURF, 6 Konflikte gefixt, soll 5/5 bestehen, erst fest wenn Fremd Test 5/5 besteht

## Kopier Text für Tests

- v1.8: tests/HAVERS_v1.8_KOPIER_TEXT.txt
- v1.9: v1.9/HAVERS_v1.9_KOPIER_TEXT.txt
