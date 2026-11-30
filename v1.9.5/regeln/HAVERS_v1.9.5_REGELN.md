# Havers v1.9.5 REGELN - verbindlich, nach 6 Tests

## Versionstabelle
v1.8 FEST, v1.9 ENTWURF GitHub 20 Einträge, v1.9.1 Regel 3 Fix, v1.9.2 ChatGPT 1, v1.9.3 + Claude, v1.9.4 + DeepSeek, v1.9.5 6 Tests SammelFix, v2.0 noch nicht hochgeladen

## Regel 1 - 1 Wort pro DOM
ALT falsch: 1 Wort 1 Kern 1 Beispiel
NEU richtig: 1 Wort pro DOM 1 Kern 1 Beispiel 1 SHAPE 1 Code. HART Wörter mit 2+ DOMs brauchen pro DOM alles.

## Regel 2 + §LOAD - EINE Regel für Laden
ALT falsch: nur laden wenn Domäne aktiv VS §LOAD nur am Zeilenanfang, 2 Bedingungen
NEU richtig: LOAD nur wenn Zeile mit §LOAD beginnt UND Domäne aktiv ist. Sonst LAZY. Ein Kriterium.
FRACHT = Ladung, z.B. Fracht des Schiffs. LOAD = Laden der Datei, nur mit §. Kein Widerspruch, weil FRACHT immer mit Ladung / Schiff steht, LOAD immer mit §.

## Regel 3 - DOM pro Satzabschnitt, SWITCH Ausnahme
Begriff: Satzabschnitt = Teil bis Punkt. Absatz = mehrere Sätze.
ALT falsch: DOM einmal pro Absatz VS DOM einmal pro Satzabschnitt vermischt
NEU richtig: Pro Satzabschnitt ein DOM. Wechsel nur mit SWITCH.
SWITCH Syntax verbindlich, eigene Zeile, dann pro DOM eine Zeile:
SWITCH
DOM=MED: Der Arzt untersucht den Torso.
DOM=HOLZ: Der Tischler schleift den Korpus.
Jedes DOM Wort braucht eigenen Tag: WORT[DOM], z.B. RUMPF[MED], BANK[GELD], KARTE[GEO]. Alte Form DOM: MED=... wird nicht mehr benutzt.

## Regel 4 - Bilder SHAPE + POS + REL + VIEW Pflicht
SHAPE = Form + Material + Größe, z.B. SHAPE = lang gebogen Holz
POS = @Ort + Richtung, z.B. POS = Mädchen@Deck, POS = Delfin links im Wasser vor Bug
REL = A Verb B, z.B. REL = Mädchen lehnt an Reling, REL = Delfin vor Bug, REL = Bug ist Teil von Rumpf
VIEW = Blickwinkel + Richtung, z.B. VIEW = Seitenansicht Bug nach links
SHAPE wird NICHT vererbt. Jedes Objekt braucht eigene SHAPE. Zusammengesetztes Objekt listet Teile, jedes mit eigener SHAPE.
Bild Szene v1.9.5: VIEW = Seitenansicht, Bug zeigt nach LINKS. Damit passt: Delfin links im Wasser vor Bug, Mädchen@Deck.
Wasser = Stoff, Meer = Ort mit Wasser. In Bild: Delfin im Meer, nicht nur im Wasser.

## Regel 5 - Fehler sichtbar, nicht löschen
Fehler bleiben in Lerndatei, mit Alt falsch / Neu richtig, Datum, Test Name. Nicht löschen, nicht überschreiben.

## Regel 6 - Mensch mitlesen
Havers Code + Mensch Satz, immer daneben.
Havers Code = WORT[DOM] + SHAPE + POS + REL + VIEW
Mensch Satz = normaler Satz.
Mitlesbar Ja, weil Code Syntax jetzt definiert ist.

## Regel 7 - Ohne Tag ACT=ASK
Ohne Tag NICHT still festlegen. ACT=ASK = Stop, Frage stellen.
DEFAULT = Vorschlag häufigste DOM + Nachfrage, z.B. DEFAULT RUMPF = RUMPF[SCHIFF] + Nachfrage Ist Schiff gemeint? DEFAULT ist Vorschlag, ASK ist Stop. Kein Widerspruch.

## Stufen - neu definiert nach Perplexity / Claude
WEICH = 1 DOM, Alltag, kein SHAPE Pflicht außer Bild Wort, Hot Cache fähig
MITTEL = 1 DOM + SHAPE/POS Pflicht wenn Bild Wort
HART = 2+ DOMs, pro DOM Kern/SHAPE/Beispiel + WARNUNG + SWITCH Pflicht
Hot Cache = WEICH + häufige MITTEL, max 30 Einträge, im Dict mit [HOT] markiert, Rest LAZY

## Steuerwörter v1.9.5 vollständig
KERN = Bedeutung 3-5 Wörter, BSP = Beispiel 1 Satz pro DOM, DOM = Domäne Großbuchstaben, WARNUNG = Was nie tauschen, CODE = Wort Großbuchstaben, SHAPE = Form Material Größe, POS = Position @Ort + Richtung, REL = Relation A Verb B, VIEW = Blickwinkel + Richtung, TYP = OBJEKT oder EREIGNIS, ALIAS = Verweis auf Haupt Eintrag, SYN = Synonym Verweis, SOL = Sonne Code, VEL = Segel Code, MAR = Meer Code aus GitHub, RUMPF = Rumpf Code aus GitHub, ACT = Aktion, ASK = Stop Frage stellen, DEFAULT = Vorschlag + Nachfrage, LAZY = Lazy Load nur wenn nötig, §LOAD = Nur wenn Zeile mit §LOAD beginnt UND Domäne aktiv, FRACHT = Ladung nie LOAD nennen, SWITCH = Domänen Wechsel Ausnahme, HOT = Hot Cache Eintrag
