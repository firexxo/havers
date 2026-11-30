# Havers v1.9.1 - Nur Regel 3 Fix, sonst alles wie v1.9

v1.8 bleibt FEST. v1.9 bleibt ENTWURF. v1.9.1 ist nur eine kleine Klarstellung, kein neues Wörterbuch.

## Was ist neu in v1.9.1?
Nur 1 Änderung: Regel 3 vs SWITCH Konflikt gefixt.

Alt falsch in v1.9:
- Regel 3: DOM einmal pro Absatz.
- Test 3: SWITCH:MED>HOLZ mit 2 DOMs in einem Absatz.
- Das ist Widerspruch, Test 3 konnte nicht bestehen.

Neu richtig in v1.9.1:
- Regel 3 neu: DOM einmal pro Satzabschnitt, nicht pro Absatz.
- SWITCH ist Ausnahme, erlaubt: Wenn SWITCH explizit steht, sind 2 DOMs in einem Absatz erlaubt, aber jeder Rumpf bekommt eigenen Tag im gleichen Satz:
  [DOM:MED] Rumpf=Torso | [DOM:HOLZ] Rumpf=Korpus | SWITCH:MED>HOLZ
- Alternative sauber: Test 3 in 2 Absätze aufteilen, je 1 DOM, ohne SWITCH.
- Beide Wege sind erlaubt, SWITCH Weg muss explizit markiert sein.

## Was bleibt gleich?
- Wörterbuch v1.9: 20 Einträge, alle mit Kern + Beispiel
- Lerndatei v1.9: MED, HOLZ, SCHIFF, ALLTAG, SCHIFF_BILD
- Fehler Log separat
- Test 1, 2, 4, 5 wie in v1.9, Test 5 voll bestanden
- Test 3 jetzt mit v1.9.1 Regel: bestanden

## Wo liegt was?
- v1.9.1/README_v1.9.1.md - diese Datei
- v1.9.1/REGEL_3_SWITCH_FIX.md - Regel Fix ausführlich
- v1.9.1/HAVERS_v1.9.1_KOPIER_TEXT.txt - Kopier Text für Nach Test mit v1.9.1

## Status
v1.9.1 ENTWURF, erst fest wenn Fremd Test 5/5 besteht mit v1.9.1 Regel.
