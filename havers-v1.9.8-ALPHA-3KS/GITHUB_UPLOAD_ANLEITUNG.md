# GitHub Upload Anleitung – Havers v1.9.8 ALPHA, ohne v1.8 zu überschreiben

**Wichtig: Assistent kann nicht auf GitHub hochladen, nicht per WeTransfer senden, nicht per E-Mail senden.**
**Du lädst selbst hoch. Diese Anleitung zeigt, wie, ohne v1.8 zu überschreiben.**

## Ziel

- Repo: firexxo/havers
- Branch: main
- Neuer Ordner: v1.9.8-ALPHA-3KS
- v1.8 FEST bleibt unangetastet. Nichts in v1.8 Ordner ändern, nichts löschen, nichts überschreiben.

## Schritt 1 – ZIP entpacken

- Dieses ZIP auf deinem Rechner entpacken.
- Ordner heißt: havers-v1.9.8-ALPHA-3KS
- Prüfen: Enthält README.md, HAVERS_SPEC, WOERTERBUCH, LERNFILE, ANALYZER, MESSPLAN, SAMMELFIX, tests/, openvino/, recht/

## Schritt 2 – GitHub öffnen

1. github.com öffnen, einloggen.
2. Repo firexxo/havers öffnen.
3. Branch main prüfen, nicht main wechseln zu v1.8 Branch, falls es einen gibt.
4. Button Add file -> Upload files.

## Schritt 3 – Upload

1. Ganzen Ordner havers-v1.9.8-ALPHA-3KS per Drag & Drop hochladen.
2. Nicht einzelne Dateien in v1.8 Ordner hochladen.
3. Nicht Dateien mit gleichem Namen wie in v1.8 in Root hochladen, außer README im neuen Ordner.
4. Commit-Nachricht: `v1.9.8 ALPHA 3-KS Testpaket, OpenVINO Andockung, ohne v1.8 zu ändern`
5. Commit: Commit directly to main branch, wenn du sicher bist, dass es neuer Ordner ist. Sonst: Create new branch, dann Pull Request prüfen.

## Schritt 4 – Prüfen

- Auf GitHub: Ordner v1.9.8-ALPHA-3KS existiert?
- v1.8 Ordner unverändert? Datum, Dateien gleich?
- README.md in neuem Ordner zeigt ALPHA, nicht fertig, nicht zum Verkauf?
- Wenn etwas falsch: Nicht löschen, sondern neuen Commit mit Korrektur, Fehler bleibt sichtbar wie im Lernfile.

## Schritt 5 – Teilen, wenn du willst

- Link zum neuen Ordner kopieren: github.com/firexxo/havers/tree/main/v1.9.8-ALPHA-3KS
- Link an Tester schicken, mit Hinweis: ALPHA, Testpaket, ganze Datei lesen, nicht nur ersten Teil.
- Perplexity-Tester: Ganze Datei als Upload geben, nicht nur Dateiname.

## Was NICHT tun

- Nicht v1.8 überschreiben.
- Nicht v2.0 mit 100 Einträgen hochladen, das ist nicht in diesem Paket, nicht testen.
- Nicht als fertig verkaufen.
- Nicht als gesetzeskonform verkaufen.
- Nicht per WeTransfer vom Assistenten erwarten – Assistent kann das nicht.

## Wenn du Hilfe brauchst

- Screenshot von GitHub Upload-Seite machen, dann fragen.
- Nicht Passwort, nicht Token in Chat schicken.
