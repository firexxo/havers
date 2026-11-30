# Havers v1.9.5 LERNDATEI - Fehler sichtbar, nicht löschen

## Fehler Log aus 6 Tests, alle auf einmal
1. Code fehlte bei 22 von 24 -> Neu in v1.9.5: Code Pflicht für alle, Syntax WORT[DOM]
2. SHAPE fehlte bei Segel, Anker, Sonnenuntergang, Wasser, Haus, Tisch -> Neu: SHAPE pro Eintrag pro DOM
3. POS/REL/VIEW fehlten überall -> Neu: POS/REL/VIEW pro Bild Eintrag, VIEW Bug nach links
4. DOM fehlte bei Arzt, Patient, Tischler, Schreiner, Torso -> Neu: DOM Tag bei allen, nur WORT[DOM]
5. SWITCH fehlte bei Bank, Schloss -> Neu: SWITCH Syntax, eigene Zeile, pro DOM eine Zeile
6. Beispiele pro DOM fehlten bei Schnauze TECHNIK, Karte ESSEN/TICKET -> Neu: pro DOM ein Beispiel
7. Rumpf zu allgemein, 1 Kern für 4 DOMs -> Neu: Rumpf nach HART, pro DOM Kern/SHAPE/Beispiel
8. Korpus nur HOLZ, Kern zirkulär -> Neu: HOLZ + SPRACHE + ALLG, Kern = Tragender Kasten eines Möbels
9. Torso zirkulär mit Rumpf, Beispiel Kunst nicht MED -> Neu: TORSO[MED], Beispiel MED, Verweis auf RUMPF[MED]
10. Tischler/Schreiner doppelt -> Neu: Ein Eintrag + Alias
11. Patient Kern Fragment zirkulär -> Neu: Person die vom Arzt behandelt wird
12. Mädchen steht vs gelehnt, Delfin neben vs vor Bug -> Neu: Einheitlich lehnt, vor Bug, im Meer
13. Deck nur FLACH -> Neu: waagrechte flache Fläche, POS oben auf Schiff
14. Mast setzte Segel voraus -> Neu: kann Segel tragen muss nicht
15. SHAPE Rumpf/Bug/Schnauze fast gleich, v1.5 Fehler neu -> Neu: Rumpf nur langer Körper, Bug vorderes Ende hochgezogen REL Teil von Rumpf, Schnauze[TIER] Gesichtsvorderteil, Schnauze[TECHNIK] Rohr Ausguss
16. Sonne SHAPE passt nicht zu Sonnenuntergang halb verdeckt -> Neu: SHAPE Variante halbe Scheibe
17. Bug SOFTWARE Bedeutung fehlte -> Neu: Als fehlt / ungeprüft markiert
18. Schnauze UMGANGSSPRACHE fehlte -> Neu: DOM [UMGANGSSPRACHE] dazu
19. Schloss Beispiel offen missverständlich -> Neu: Schloss ist ein Museum
20. Rumpf Beispiel trägt das Schiff falsch -> Neu: Rumpf des Schiffs liegt tief im Wasser
21. Fehlende Wörter: Schiff, Meer, Horizont, Reling, Bucht, Zopf, Tür, Park, Kopf, Heck, Museum, Statue, Schiffskörper, Kern, Verben -> Neu: Alle als Einträge dazu
22. Version / Datenstände: GitHub 20 Einträge + MAR RUMPF SOL VEL + Bild Lerndatei POS/REL + 5 Tests VS Test Dict 24 Einträge + nur SOL VEL + kein POS/REL + 6 Prüfungen -> Neu: In v1.9.5 zusammengeführt, 1 Stand, Versionstabelle
23. Regel 1, 2, 3 Widersprüche: 1 Wort 1 Kern VS HART, DOM pro Absatz VS pro Satzabschnitt, §LOAD 2 Bedingungen -> Neu: 1 Wort pro DOM, pro Satzabschnitt ein DOM, LOAD nur wenn §LOAD Zeile UND Domäne aktiv
24. Stufen + Hot Cache nicht definiert -> Neu: WEICH/MITTEL/HART definiert, Hot Cache [HOT] max 30
25. Steuerwörter unvollständig: DOM, WARNUNG, ASK fehlten, DEFAULT vs ASK überschneidung -> Neu: Vollständige Liste, DEFAULT = Vorschlag + Nachfrage, ASK = Stop

## DOMs in v1.9.5
MED, HOLZ, SCHIFF, ALLG, MÖBEL, GELD, GEBÄUDE, VERSCHLUSS, TIER, TECHNIK, UMGANGSSPRACHE, GEO, ESSEN, TICKET, SPIEL Vorschlag, SOFTWARE fehlt / ungeprüft

## Bild Lerndatei aus GitHub übernommen
GitHub Bild Lerndatei hatte POS/REL schon drin. In v1.9.5 steht POS/REL jetzt im Dict pro Eintrag, nicht nur in Lerndatei, damit Mensch mitlesen kann ohne 2 Dateien zu suchen.
Szene: VIEW Seitenansicht Bug nach links, Mädchen@Deck lehnt an Reling, Delfin links im Wasser vor Bug im Meer, Schiff auf Meer vor Horizont, Sonne hinter Schiff am Horizont, Sonnenuntergang TYP=EREIGNIS.
