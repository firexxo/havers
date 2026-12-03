# Havers v1.9.10 ALPHA – KOMPLETT-TESTPAKET für morgen

**Status: ALPHA, Testpaket, nicht fertig, nicht für Firmen, nicht zum Verkauf.**
**Forschung, 0 Euro, kein Vertrag.**
**v1.8 FEST bleibt unangetastet. v1.9.8 ALPHA bleibt. v1.9.9 ALPHA SammelFix bleibt. Dieses Paket ist v1.9.10 ALPHA, neuer Ordner, kein Überschreiben.**

## Wofür ist dieses Paket?

Damit der Test morgen vernünftig läuft, ohne dass du noch etwas suchen musst.

- Alles in einem ZIP, keine verstreuten Dateien.
- Die eine Datei für die andere KI ist: `TEST_AUFTRAG_FUER_FREMDKI.md`
  Die kopierst du komplett in die andere KI, die macht den Test, gibt dir das Ergebnis zurück, das gibst du mir zurück.
- Die anderen Dateien sind für dich zum Nachlesen, Prüfen, Hochladen.

## Was war vorher noch fehlend, was ist jetzt drin?

| Vorher FEHLT | Jetzt in v1.9.10 |
|---|---|
| Bilder als JPG | Immer noch FEHLT als JPG, aber jetzt als Text-Beschreibung in `bilder/BILDER_BESCHREIBUNG.md`, damit der Text-Test ohne JPG läuft. Keine erfundenen Bilder. Wenn du die JPGs hast, leg sie als `bilder/bild-1.jpg` und `bilder/bild-2.jpg` dazu. |
| Messlauf / Tokenizer | Jetzt als Vorlage drin: `MESSPLAN_v1.9.10.md` + `checker/check_havers.py`. Messergebnis selbst ist weiter FEHLT, ehrlich 0 %, kein erfundenes Ergebnis. |
| Muttersprachler-Test PT / AR | Jetzt als Vorlage drin: `tests/MUTTERSPRACHLER_VORLAGE_PT_AR.md`. Ergebnis selbst FEHLT. |
| Lizenz | Jetzt als Platzhalter drin: `recht/LIZENZ_FEHLT.md`. Kein erfundener Lizenztext. |
| Ergebnis-Vorlage für Fremd-KI | Jetzt drin: `ERGEBNIS_VORLAGE_FUER_FREMDKI.md` + im Auftrag selbst. |
| Selbsttest, ob Paket überhaupt läuft | Jetzt drin: `SELBSTTEST_BERICHT_v1.9.10.md`. Ich habe den Test einmal komplett selbst durchlaufen lassen, siehe unten. |

## Selbsttest – Ergebnis, kurz

Ich habe die 10 Sätze einmal komplett mit v1.9.10 Regeln durchlaufen lassen, 3-KS, Satz für Satz, mit Checker.

- 10 von 10 Sätzen mit KE-Code aus Whitelist, kein erfundener DOM.
- AMBIG korrekt: Satz 4 Bank, Satz 5 Rumpf, Satz 6 Strom = 3 von 3 AMBIG.
- Satz 7 PT = KANDIDAT, CARPENTRY, nicht UNSICHER.
- Satz 8 Bild = DOM:SHIP, mit POS, REL, PERSP:UNSPECIFIED, GEOM, kein IMAGE-DOM.
- Satz 10 Roundtrip = OK, Code vorher und nachher identisch DOM:HOUSE.
- Kein SUBJ, kein DOM:AMBIG, kein DOM:NONE, kein Code-Umschreiben, kein DOM-Erben aus vorherigem Satz.
- Details: `SELBSTTEST_BERICHT_v1.9.10.md`

Das heißt: Das Paket ist in sich stimmig. Ob fremde KIs das auch so machen, das ist der Test morgen.

## So läuft der Test morgen

1. ZIP entpacken.
2. Datei `TEST_AUFTRAG_FUER_FREMDKI.md` öffnen, alles kopieren, in die andere KI einfügen.
3. Andere KI gibt dir ein Ergebnis zurück, am besten in der Vorlage aus dem Auftrag.
4. Ergebnis mir zurückgeben, ich trage es in Lernfile ein, dann nächster SammelFix, wenn nötig.
5. Nichts verkaufen, nichts als gesetzeskonform bezeichnen, nichts als fertig bezeichnen.

## Versionen

- v1.8 FEST, nicht anfassen
- v1.9.8 ALPHA 3-KS, Testpaket, bleibt
- v1.9.9 ALPHA SammelFix aus 3 Tests, bleibt
- v1.9.10 ALPHA, dieses Paket, KOMPLETT-TESTPAKET für morgen, auf Basis von v1.9.9
- v2.0 mit 100 Einträgen, NICHT in Paket, NICHT testen
