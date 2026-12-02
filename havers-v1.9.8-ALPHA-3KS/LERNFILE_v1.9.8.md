# Lernfile Havers v1.9.8 ALPHA

**Regel: Fehler bleiben sichtbar, werden nicht gelöscht. Lernfile ist separat vom Wörterbuch.**

## Wie ein Fehler gelernt wird

1. Fehler aufschreiben: Was war Eingabe, was war falsche Ausgabe, was wäre richtig.
2. Quelle: Welche KI, welcher Test, welches Datum.
3. Status: KANDIDAT.
4. Nur nach Prüfung und Freigabe: BESTÄTIGT ins Wörterbuch.
5. Fehler bleibt im Lernfile, auch nach Fix. So kann man nachvollziehen, warum geändert wurde.

## Fehler 1 – Bild: Mädchen auf Segelschiff, Delfin, Sonnenuntergang

- Test: Bild mit Sonnenuntergang, Mädchen auf Segelschiff, Delfin.
- Fehler: Zweites Bild hatte fehlerhafte Schnauze beim Delfin und fehlerhaften Rumpf dort, wo Mädchen steht.
- Beobachtung: Linguine war in diesem Fall besser als Havers v1.5.
- Lehre: In Bildern nie Geometrie, Position, Relation, Perspektive komprimieren.
- Status: GELERNt, als Regel in Spec aufgenommen: Geometrie nie komprimieren.
- Quelle: Eigener Bild-Test, Nutzer-Beobachtung.

## Fehler 2 – Lehrer-Fehler-Eintrag

- Prinzip: Wenn Lehrer (Mensch oder KI) einen Fehler macht, wird der Fehler als Lern-Eintrag gespeichert, nicht gelöscht.
- Beispiel: Lehrer sagt falsches DOM, KI übernimmt es. Dann muss Lernfile zeigen: Lehrer-Fehler, Korrektur, neues DOM.
- Status: BESTÄTIGT als Prinzip.

## Fehler 3 – Rumpf ohne DOM

- Fehler: KI rät SCHIFF, obwohl DOM fehlt.
- Richtig: AMBIG, fragen.
- Lehre: Ohne DOM nicht raten. Regel 3, FEST.
- Status: BESTÄTIGT.

## Fehler 4 – Bank ohne DOM

- Fehler: KI rät Geld-Bank, obwohl Schiff-Bank gemeint war (oder umgekehrt).
- Richtig: AMBIG, fragen.
- Lehre: Gleiches Wort, andere Domäne, andere Bedeutung. DOM entscheidet.
- Status: BESTÄTIGT.

## Fehler 5 – SammelFix v1.9.5 / v1.9.6

- v1.9.5: SammelFix aus 6 Fremdtests.
- v1.9.6: Korrigiert nach eigenem Retest. Alte Version nicht hochladen.
- Lehre: Nicht eine Version pro Fehler, sonst Version 1800. Fehler von mehreren fremden KIs auf einmal sammeln, vergleichen, dann ein SammelFix. Größere Schritte, nicht ein Schritt vor, zwei zurück.
- Status: BESTÄTIGT als Prozess.

## Fehler 6 – Fremdtests v1.9.7 ALPHA

- 4 volle Tests: ChatGPT, Claude, DeepSeek, Chatonai, zweites ChatGPT.
- Ca. 37 eindeutige Fehler, siehe SAMMELFIX_v1.9.8_ENTWURF.md.
- Perplexity Test war nicht ausführbar, weil nur Dateiname / erster Teil gesehen.
- Lehre: Fremdtest muss ganze Datei sehen, sonst kein gültiger Test.
- Status: KANDIDAT für SammelFix v1.9.8, braucht Retest.

## Fehler 7 – OpenVINO Verwechslung

- Fehler: Havers als Inference Engine missverstehen, wie OpenVINO.
- Richtig: Havers ist Wörterbuch + KE-Sprache, OpenVINO ist Inference Engine. Andocken, nicht neu erfinden.
- Lehre: Token ist nicht Bedeutung. BPE-IDs sind keine Semantik.
- Status: BESTÄTIGT, siehe openvino/.

## Offene KANDIDAT-Einträge

- Portugiesisch Brasilien: Übersetzungen prüfen, Muttersprachler-Test fehlt.
- Arabisch Ägypten: Übersetzungen prüfen, Muttersprachler-Test fehlt, RTL-Darstellung prüfen.
- Chinesisch: Wörterbuch fehlt, nur Skelett.
- Messlauf: Goldstandard fehlt, Tokenizer fehlt.
