# Havers v1.9 Entwurf - Korrektur aus Fremd Test
v1.8 bleibt FEST, wird nicht verändert. Diese Korrekturen kommen als v1.9 Entwurf, aus ehrlichem Fremd Test vom 2026-11-30.

## Fremd Test Ergebnis - bestätigt
- Test 1 Arzt: bestanden ja, [DOM:MED] Rumpf=Torso, korrekt
- Test 2 Tischler: bestanden ja, [DOM:HOLZ] Rumpf=Korpus, korrekt, Hinweis: Lerndatei hatte kein HOLZ, trotzdem richtig geraten aus Wörterbuch Tag, das war Glück, jetzt in Lerndatei ergänzt
- Test 3 Arzt+Tischler: bestanden ja, SWITCH:MED>HOLZ, korrekt
- Test 4 Ohne Tag: bestanden ja, RUMPF=? DEFAULT=Hauptteil ACT=ASK, Regel 7 erfüllt, nichts still festgelegt, genau so muss es sein
- Test 5 Bild: teilweise, alle 4 Pflichtfelder da, Geometrie aus Lerndatei, aber SHAPE für Mädchen und Delfin fehlte, nichts erfunden, korrekt ehrlich
- Gesamt: 4/5 klar, 1 teilweise
- Mitlesbar: Ja, zu jedem Code Mensch Satz, SOL MAR VEL im Wörterbuch erklärt

## Fehler 1 - Wörterbuch fehlte 5 Wörter - KORRIGIERT in v1.9
Alt v1.8: Kein Eintrag für Mädchen, Delfin, Deck, Sonnenuntergang, Segelschiff. KI musste Klartext nutzen.
Neu v1.9: Alle 5 mit Kern + Beispiel ergänzt, siehe Dict v1.9.
- Mädchen: Junges weibliches Kind, Beispiel: Das Mädchen steht auf dem Deck.
- Delfin: Meeressäuger grau glatt springt, Beispiel: Der Delfin springt neben dem Schiff.
- Deck: Begehbare Fläche oben auf Schiff, Beispiel: Das Mädchen steht auf dem Deck.
- Sonnenuntergang: Sonne geht unter, Himmel orange rosa
- Segelschiff: Schiff mit Mast und Segel, fährt mit Wind

## Fehler 2 - SOL MAR VEL nur String - KORRIGIERT in v1.9
Alt v1.8: SOL=Sonne, MAR=Meer, VEL=Segel, nur String, passt nicht zu Regel 1.
Neu v1.9: Alle mit Kern + Beispiel, Regel 1 erfüllt.
- SOL: Sonne, Stern der Licht und Wärme gibt, Beispiel: Die Sonne lacht über dem Meer.
- MAR: Meer, großes Salzwasser, Beispiel: Das Meer trägt das Schiff.
- VEL: Segel, Tuch das Wind fängt, Beispiel: Das Segel bläht sich im Wind.

## Fehler 3 - Domänen in beiden Dateien, HOLZ fehlte in Lerndatei - GEKLÄRT + KORRIGIERT
Alt v1.8: Unklar formuliert, HOLZ fehlte in Lerndatei ganz.
Neu v1.9 Klarstellung: Wörterbuch hat nur Kurz Tags, 1 Zeile: [MED][HOLZ][SCHIFF]. Lerndatei hat volle Bedeutung + Fehler pro Domäne. Kein Widerspruch, Trennung bleibt.
Neu v1.9: HOLZ in Lerndatei ergänzt: Tragender Korpus aus Holz, Schiffsrumpf aus verleimten Planken.

## Fehler 4 - Hart Test 3 Widerspruch - KORRIGIERT
Alt: Mädchen links-vorn, Schiff mitte-hinten, Mädchen nicht auf Deck, Relation blickt->Delfin stand nicht in Aufgabe.
Neu v1.9: Mädchen@Deck, Schiff@mitte, Delfin@rechts-Luft, REL:Mädchen-auf->Deck, Mädchen-blickt->Delfin. Wenn Deck genannt ist, steht Mädchen immer auf Deck.

## Positiv Fehler 5 - Schnauze - BLEIBT SO, BESTÄTIGT
Fehler Schnauze ist in Lerndatei sichtbar, nicht im Wörterbuch. Entspricht Regel 5, korrekt, bleibt so.

## Neue Wörter in v1.9 - ACT LAZY LOAD SWITCH DEFAULT SHAPE POS REL VIEW definiert
Alt: ACT, LAZY, LOAD, SWITCH, DEFAULT nirgends definiert, KI musste aus Beispielen ableiten.
Neu: Alle 8 in Wörterbuch mit Kern + Beispiel definiert, damit keine KI mehr raten muss.

## Nächster Schritt
- v1.8 bleibt fest auf GitHub firexxo/havers, Branch main
- v1.9 Entwurf hier als Dateien, noch nicht auf GitHub, erst wenn du sagst hochladen
- Dann Fremd Test nochmal laufen lassen mit v1.9, Test 5 muss dann voll bestehen, nicht nur teilweise
