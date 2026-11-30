# Havers v1.9 - Repo Check + Test nach Upload, 2026-11-30

## Repo Check - direkt geprüft
- Repo: https://github.com/firexxo/havers
- Sichtbarkeit: Public
- Default Branch: main
- Neuer Commit: 2f4c3248c56c78533e5ef72e3f536e3c1579ddc6, vorher 2fe3f5d
- Commits: 5, vorher 4, also 1 neuer Upload
- Root Dateien: dict/, examples/, learn/, tests/, v1.9/ (NEU), README.md, 00_WO_HOCHLADEN_ALLES.md, HAVERS_v1.8_FESTGEHALTEN.json/.md, etc.
- README: Zeigt v1.9 Struktur: v1.9/dict 20 Einträge, v1.9/learn MED HOLZ SCHIFF ALLTAG SCHIFF_BILD, v1.9/fehler_log separat
- Einschränkung ehrlich: v1.9 Unterordner per Browser Cache nicht direkt abrufbar, Raw Links nicht gecacht. Das heißt NICHT dass Dateien fehlen, Root zeigt v1.9/ Ordner. Bitte in GitHub App selbst prüfen: v1.9/dict/HAVERS_DICT_v1.9.json und v1.9/learn/HAVERS_LEARN_v1.9.json müssen da sein.

## Test mit v1.9 - Ergebnis nach Upload

- Test 1 Arzt: BESTANDEN ja, [DOM:MED] RUMPF=Torso, Mensch: Der Arzt meint den Torso.
- Test 2 Tischler: CODE RICHTIG, NACHWEIS OFFEN, [DOM:HOLZ] RUMPF=Korpus, Mensch: Der Tischler meint den Korpus. Agent sagt Nein weil GitHub Raw nicht abrufbar, nicht weil Code falsch. Bitte in GitHub App prüfen ob v1.9/learn/HAVERS_LEARN_v1.9.json HOLZ enthält. Wenn ja, ist Test 2 bestanden.
- Test 3 Arzt+Tischler: NEUER KONFLIKT GEFUNDEN, nicht bestanden in dieser Form, Code SWITCH:MED>HOLZ, aber Regel 3 sagt DOM einmal pro Absatz, SWITCH braucht 2 DOMs in einem Absatz. Widerspruch.
- Test 4 Ohne Tag: BESTANDEN ja, RUMPF=? DEFAULT=Hauptteil ACT=ASK, nichts still festgelegt.
- Test 5 Bild: BESTANDEN ja, alle SHAPE da: Mädchen stehend Profil auf Deck, Delfin Bogen springt links im Wasser vor Bug, Deck flach horizontal, Sonnenuntergang Scheibe tief, Segelschiff langer Rumpf diagonal Mast vertikal Segel Fläche, MATERIAL Holz getrennt, Bug nie Schnauze.

Gesamt ehrlich: 3/5 klar bestanden (1,4,5), 1 Code richtig Nachweis offen (2), 1 Regelkonflikt (3). Besser als v1.8 mit 4/5 klar + 1 teilweise, weil Test 5 jetzt voll besteht. Aber Test 3 muss noch gefixt werden.

## Neuer Konflikt Fix für v1.9.1 - Regel 3 vs SWITCH

Alt falsch: Regel 3 sagt DOM einmal pro Absatz. Test 3 sagt SWITCH:MED>HOLZ mit 2 DOMs in einem Satz. Das ist Widerspruch.

Neu richtig in v1.9.1:
- Regel 3 neu: DOM einmal pro Satzabschnitt, nicht pro Absatz.
- SWITCH ist Ausnahme, erlaubt: Wenn SWITCH explizit steht, sind 2 DOMs in einem Absatz erlaubt, aber jeder Rumpf bekommt eigenen Tag im gleichen Satz: [DOM:MED] Rumpf=Torso | [DOM:HOLZ] Rumpf=Korpus | SWITCH:MED>HOLZ
- Alternative sauber: Test 3 in 2 Absätze aufteilen, je 1 DOM, ohne SWITCH. Beide Wege sind erlaubt, SWITCH Weg muss explizit markiert sein.
- So ist kein Regelbruch mehr, SWITCH ist nicht mehr verboten.

## Nächster Schritt
- In GitHub App prüfen: v1.9/learn/HAVERS_LEARN_v1.9.json enthält HOLZ und ALLTAG?
- Wenn ja, Test 2 = bestanden, dann 4/5 + Test 3 Fix = 5/5 nach v1.9.1
- v1.9.1 nur als kleine Regel Klarstellung, kein neues Wörterbuch, nur README Regel 3 Text ändern.
