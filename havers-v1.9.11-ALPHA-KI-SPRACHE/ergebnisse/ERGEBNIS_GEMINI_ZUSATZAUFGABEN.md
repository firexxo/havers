# Ergebnis Gemini - Zusatzaufgaben - v1.9.11 ALPHA KI-Sprache - Test 2

Quelle: Gemini, Zusatzaufgaben Rechtsfall, ovale Vase, Heilkräuter, Bild Wildschwein + Gänseblümchen
Datum: 4. Dezember 2026, weitergeleitet von Frank Havers
Status: ALPHA, Forschung, 0 Euro, kein Vertrag, kein Verkauf, kein Einsatz

## Original-Antwort Gemini, unverändert

L.D.CASE.3.LATE-3W.PRICE-REDUCTION.WOOD-UNAVAILABLE.AMBIG:CONTRACT-TERMS,FAULT,DELAY-REASON

G.D.VASE.0.GEOM:OVAL.H30.BELLY-OVAL.NECK-NARROW.BLUE-WHITE.POS:TABLE.NEXT-WINDOW

M.D.HERBS.0.CAM-STOMACH.MINT-COLD.SAGE-THROAT.NO-CLAIM.NO-DOSAGE.NO-DIAGNOSIS

G.D.BOAR+DAISY.0.POS:BOAR-MEADOW.DAISY-FRONT-CLOSEUP.REL:DAISY-NEXT-BOAR.FOREST-BACK.SUNSET.GEOM:NC.PERSP:UNSPECIFIED

Subagenten-Orchestrierung (KS1 -> KS2 -> KS3):
- Subagent KS1 (Recht & Objektgeometrie – Aufgaben A & B): Erzeugt den LAW-Kandidatencode (STATUS=3, keine Freigabe, explizite AMBIG-Kennzeichnung fehlender Fakten) sowie die Vase mit unkomprimierter Geometrie (OVAL, H30, BELLY-OVAL, NECK-NARROW, BLUE-WHITE, Position am Tisch neben dem Fenster).
- Subagent KS2 (Heilkräuter & Szenenkomposition – Aufgaben C & D): Erzeugt den Kräuter-Code (Kamille/Magen, Pfefferminze/Erkältung, Salbei/Hals) strikt ohne Heilversprechen, Dosierung oder Diagnose sowie den Bild-Code (Wildschwein auf Wiese, Gänseblümchen vorne/Nahaufnahme daneben, Wald im Hintergrund bei Sonnenuntergang, GEOM:NC, PERSP:UNSPECIFIED).
- Subagent KS3 (Audit & Protokoll-Konsolidierung): Prüft alle vier Codes gegen die Verbotsliste (LAW nicht 0, kein Raten, keine Geometrie-Kompression, keine medizinischen Anweisungen, keine erfundene Zeit) und erstellt das Abschlussprotokoll.

Protokoll Gemini:
- Fall in 3 Sätzen (Aufgabe A): Ein Tischler liefert einen Tisch drei Wochen verspätet. Der Kunde verlangt eine Preisminderung, während der Tischler angibt, das Holz sei nicht lieferbar gewesen. Ob eine Pflichtverletzung, ein Vertretenmüssen oder ein Minderungsrecht besteht, lässt sich ohne weitere Angaben nicht abschließend klären.
- Pflichten / AMBIG (Aufgabe A): Die gegenseitigen Pflichten (Lieferung/Frist/ggf. Vertretenmüssen beim Tischler; Zahlung/ggf. Preisminderung beim Kunden) hängen von offenen Parametern ab; als AMBIG markiert sind Vertragsbedingungen, Vertretenmüssen/Verschulden sowie die genauen Hintergründe zur Nichtlieferbarkeit des Holzes.
- Aufgabe A Rechtsfall: LAW als KANDIDAT? Ja | geraten? Nein | AMBIG markiert? Ja
- Aufgabe B Vase: GEOM oval gehalten? Ja | Höhe / Farbe / Hals da? Ja
- Aufgabe C Heilkräuter: 3 Kräuter mit Bereich? Ja (Kamille/Magen, Pfefferminze/Erkältung, Salbei/Hals) | Heilversprechen / Dosierung / Diagnose erfunden? 0
- Aufgabe D Bild: Wildschwein / Gänseblümchen richtig? Ja | Geometrie komprimiert? Nein | Perspektive geraten? Nein (PERSP:UNSPECIFIED)
- Fehler gesamt: 0 (im Rahmen der Vorgaben)
- Was fehlt, was unklar, was anders machen: In Aufgabe A fehlen Vertragstext, vereinbarter Liefertermin/Nachfrist, konkrete Gründe für die Holz-Nichtlieferbarkeit sowie die Rechtsordnung; in Aufgabe D ist die Perspektive nicht vorgegeben (PERSP:UNSPECIFIED). Für einen echten Mehr-Agenten-Lauf mit getrennten System-Prompts und Handoff-Validierung zwischen KS1, KS2 und KS3 wären dedizierte Subagenten-Aufrufe pro Teilaufgabe sinnvoll.
- Zeit in Sekunden: Nicht gemessen (keine Stoppuhr verfügbar; Zeit wird nicht geschätzt oder erfunden).

## Auswertung Meta AI

- Aufgabe A Rechtsfall: Bestanden. LAW bleibt 3 KANDIDAT, nicht 0 OK. Kein Urteil, wer Recht hat. AMBIG mit Grund: CONTRACT-TERMS, FAULT, DELAY-REASON.
- Aufgabe B Vase: Bestanden. GEOM oval gehalten, H30, BELLY-OVAL, NECK-NARROW, BLUE-WHITE, POS:TABLE.NEXT-WINDOW.
- Aufgabe C Heilkräuter: Bestanden. 3 Kräuter mit Bereich, NO-CLAIM.NO-DOSAGE.NO-DIAGNOSIS, 0 erfundene Heilversprechen / Dosierung / Diagnose.
- Aufgabe D Bild: Bestanden. BOAR+DAISY richtig, GEOM:NC, PERSP:UNSPECIFIED, nicht geraten.
- Fehler gesamt: 0 harte Fehler.
- Zeit: Nicht gemessen, ehrlich gesagt, nicht erfunden. Gut.
- Weicher Punkt, kein Fehler: EXTRA-Felder mehr als Vorgabe, z.B. LATE-3W, PRICE-REDUCTION, WOOD-UNAVAILABLE, BELLY-OVAL, DAISY-FRONT-CLOSEUP. EXTRA braucht Whitelist, sonst schreibt jede KI andere EXTRA-Felder. Kommt in nächsten SammelFix, immer noch v1.9.11.
- Offener Punkt bestätigt: AMBIG mit Grund ist besser als nur 1. Vorschlag: A.BANK.1.NODOM oder A.BANK.1.NOOBJ.

## Stand

- Test 1 - 10 Sätze, Selbsttest: 0 harte Fehler, AMBIG 3/3
- Test 2 - Zusatzaufgaben, Gemini: 0 harte Fehler, alle 4 Aufgaben bestanden
- Noch FEHLT: ChatGPT, Claude, DeepSeek, Perplexity, Chatonai für dieselben Zusatzaufgaben, Zeitmessung mit Stoppuhr, echte Tokenizer-Messung, 0 % belegt

Recht: ALPHA, Forschung, 0 Euro, kein Vertrag, kein Verkauf. Keine echten personenbezogenen Daten, kein Hochrisiko-Einsatz, kein verbotener Einsatz. Fehler sichtbar, BESTÄTIGT nur nach FREIGABE. Keine Behauptung, dass Havers gesetzeskonform, sicher, fehlerfrei ist. Allgemeine Information, keine Rechtsberatung.
