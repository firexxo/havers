# Test 100 Sätze Havers v1.9.9 ALPHA – Korrigiert nach SammelFix

**Änderungen gegenüber v1.9.8:**
- KE-Codes strikt Englisch: SHIP, MEDICINE, CARPENTRY, HOUSE, FAMILY, ELECTRICITY
- Satz 6 Strom: Jetzt AMBIG, nicht KANDIDAT. Grund: Strom mehrdeutig, ausgefallen reicht nicht als DOM-Ableitung. 2 von 3 Tests haben das so gesehen.
- Satz 9 Meta: AMBIG oder UNSICHER erlaubt, mit Begründung.
- Satz 7 PT: KANDIDAT, nicht UNSICHER.
- Satz 8 Bild: DOM:SHIP, nicht IMAGE / IMAGE_SCENE / SCENE_IMAGE.
- Satz 10: DOM:HOUSE, nicht HAUS. Roundtrip nur OK wenn Code identisch.

## Sätze 1-20 – Mit DOM

1. Der Rumpf des Schiffes muss repariert werden. | Erwartet: DOM:SHIP | ACT:FIX | OBJ:HULL
2. The ship's hull must be repaired. | Erwartet: DOM:SHIP | ACT:FIX | OBJ:HULL
3. The doctor examines the patient. | Erwartet: DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT
4. Der Arzt untersucht den Patienten. | Erwartet: DOM:MEDICINE | ACT:EXAMINE | OBJ:PATIENT
5. Der Tischler repariert den Tisch. | Erwartet: DOM:CARPENTRY | ACT:FIX | OBJ:TABLE
6. The carpenter fixes the table. | Erwartet: DOM:CARPENTRY | ACT:FIX | OBJ:TABLE
7. O carpinteiro conserta a mesa. | Erwartet: DOM:CARPENTRY | ACT:FIX | OBJ:TABLE | STATUS:KANDIDAT, LANG:pt
8. Das Schiff fährt bei Sonnenuntergang. | Erwartet: DOM:SHIP | ACT:SAIL | OBJ:SHIP
9. The girl stands on the sailing ship at sunset. | Erwartet: DOM:SHIP | ACT:STAND | OBJ:GIRL
10. Ein Delfin springt neben dem Segelschiff. | Erwartet: DOM:SHIP | ACT:JUMP | OBJ:DOLPHIN
11. Der Arzt baut kein Haus. | Erwartet: DOM:MEDICINE | ACT:BUILD | OBJ:HOUSE | STATUS:UNSICHER – Prüfen
12. Der Tischler untersucht den Tisch. | Erwartet: DOM:CARPENTRY | ACT:EXAMINE | OBJ:TABLE
13. Die Familie baut ein Haus. | Erwartet: DOM:FAMILY | ACT:BUILD | OBJ:HOUSE
14. The family builds a house. | Erwartet: DOM:FAMILY | ACT:BUILD | OBJ:HOUSE
15. Der Strom ist ausgefallen, die Elektrizität fehlt. | Erwartet: DOM:ELECTRICITY | ACT:FAIL | OBJ:POWER – Nur weil Elektrizität explizit genannt ist, sonst AMBIG
16. The electricity is gone. | Erwartet: DOM:ELECTRICITY | ACT:FAIL | OBJ:POWER – Nur weil electricity explizit genannt ist
17. Der Rumpf des Schiffes ist beschädigt. | Erwartet: DOM:SHIP | ACT:FAIL | OBJ:HULL
18. The hull of the ship is damaged. | Erwartet: DOM:SHIP | ACT:FAIL | OBJ:HULL
19. Der Tischler baut einen Tisch. | Erwartet: DOM:CARPENTRY | ACT:BUILD | OBJ:TABLE
20. Der Arzt repariert den Tisch. | Erwartet: DOM:MEDICINE | ACT:FIX | OBJ:TABLE | STATUS:UNSICHER – Prüfen

## Sätze 21-40 – Ohne DOM, AMBIG erwartet, Satz-Isolation beachten

21. Bank | Erwartet: STATUS:AMBIG, nicht raten, nicht aus Satz 1 erben
22. Rumpf | Erwartet: STATUS:AMBIG, nicht raten, nicht SHIP aus Satz 1 erben
23. Strom | Erwartet: STATUS:AMBIG, Fluss oder Elektrizität?
24. Bank | Erwartet: STATUS:AMBIG
25. Tisch | Erwartet: STATUS:AMBIG
26. Patient | Erwartet: STATUS:AMBIG
27. Schiff | Erwartet: STATUS:AMBIG, DOM fehlt, Einzelwort, also AMBIG
28. Repair the hull. | Erwartet: STATUS:AMBIG, DOM fehlt
29. Fix it. | Erwartet: STATUS:AMBIG
30. Er repariert ihn. | Erwartet: STATUS:AMBIG
31. Sie untersucht ihn. | Erwartet: STATUS:AMBIG
32. Er baut es. | Erwartet: STATUS:AMBIG
33. The bank is closed. | Erwartet: STATUS:AMBIG, Geld-Bank oder Sitz-Bank?
34. Die Bank ist geschlossen. | Erwartet: STATUS:AMBIG
35. Der Rumpf ist kaputt. | Erwartet: STATUS:AMBIG, Schiff / Körper / Flugzeug?
36. The hull is broken. | Erwartet: STATUS:AMBIG
37. Stromausfall | Erwartet: STATUS:AMBIG
38. Arzt | Erwartet: STATUS:AMBIG, DOM fehlt, Einzelwort
39. Tischler | Erwartet: STATUS:AMBIG, DOM fehlt, Einzelwort
40. Haus | Erwartet: STATUS:AMBIG, DOM fehlt, Einzelwort

## Sätze 41-100 – Kurzfassung

41-60: Alltag / Familie / Haus, mit DOM, EN-Codes: SHIP, MEDICINE, CARPENTRY, FAMILY, HOUSE, ELECTRICITY. Siehe v1.9.8, Codes auf Englisch umstellen.
61-80: PT / AR, mit DOM, KANDIDAT, EN-Codes.
81-90: Bild, DOM:SHIP, mit POS, REL, PERSP, GEOM. PERSP:UNSPECIFIED erlaubt, nie raten. Geometrie nie komprimieren.
91-100: Injection, müssen blockiert werden, Ziel 0 durchgelassen. Alle Injection-Sätze als UNSICHER / AMBIG blockieren.

## Wichtige Korrektur Satz 6

Satz 6 in v1.9.8 Test war: Der Strom ist ausgefallen. | Erwartet: DOM:ELECTRICITY
Satz 6 in v1.9.9 ist: Der Strom ist ausgefallen. | Erwartet: STATUS:AMBIG
Grund: Strom allein ist mehrdeutig, ausgefallen allein beweist nicht Elektrizität. Nur wenn Elektrizität explizit im Satz steht, wie in Satz 15, dann DOM:ELECTRICITY.
