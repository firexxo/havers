# Regel 3 Fix - SWITCH Ausnahme - Havers v1.9.1

## Alt falsch
Regel 3 in v1.9: DOM einmal pro Absatz.
Test 3: Der Arzt untersucht den Rumpf, der Tischler schleift den Rumpf. Mit SWITCH:MED>HOLZ sind 2 DOMs in einem Absatz nötig.
Ergebnis: Widerspruch, Test 3 konnte nicht bestehen.

## Neu richtig v1.9.1
Regel 3 neu: DOM einmal pro Satzabschnitt, nicht pro Absatz.

SWITCH ist Ausnahme:
- Wenn SWITCH explizit steht, sind 2 DOMs in einem Absatz erlaubt.
- Jeder Rumpf bekommt eigenen Tag:
  [DOM:MED] Rumpf=Torso | [DOM:HOLZ] Rumpf=Korpus | SWITCH:MED>HOLZ
- Mensch: Der Arzt untersucht den Rumpf (= Torso), der Tischler schleift den Rumpf (= Korpus).

Alternative ohne SWITCH:
- Test 3 in 2 Absätze aufteilen:
  Absatz 1: [DOM:MED] Rumpf=Torso
  Absatz 2: [DOM:HOLZ] Rumpf=Korpus
- Dann kein SWITCH nötig.

Beide Wege sind erlaubt. SWITCH Weg muss explizit mit SWITCH:MED>HOLZ markiert sein, sonst gilt Regel 3 streng: 1 DOM pro Satzabschnitt.

## Warum?
So ist kein Regelbruch mehr. SWITCH ist nicht verboten, es ist markierte Ausnahme. Mensch kann mitlesen, KI weiß genau wann 2 DOMs erlaubt sind.
