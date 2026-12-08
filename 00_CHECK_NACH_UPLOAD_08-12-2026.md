# HAVERS - Nachcheck, was noch auf GitHub muss
Stand: 08.12.2026, geprueft gegen Root-Liste von github.com/firexxo/havers

## Ergebnis in einem Satz
Die 29 sichtbaren Dateien aus der letzten ZIP sind alle auf GitHub oben.
Es fehlen nur noch die 2 versteckten Dateien aus dieser ZIP.
Alles andere, was noch fehlt, ist kein Datei-Upload, sondern Inhalt, den nur du ausfuellen kannst.

## 1. Die 29 sichtbaren Dateien - ALLE VORHANDEN
Geprueft an den Dateinamen in der GitHub-Root-Liste:

01. Anhang-A-Vorlage.md - VORHANDEN
02. Anhang-A.md - VORHANDEN (NICHT mit leerer Datei ueberschreiben, wenn du ihn schon gefuellt hast!)
03. CHECKLISTE-GitHub.md - VORHANDEN
04. HAVERS-Test-Text-V2.3.md - VORHANDEN
05. LICENSE - VORHANDEN
06. README.md - VORHANDEN (Test Paket V2.3, SIMULATION getrennt)
07. Testprotokoll-SIMULATION.txt - VORHANDEN (nur Simulation, nicht ueberschreiben)
08. Testprotokoll-Vorlage.txt - VORHANDEN
09. Testprotokoll.txt - VORHANDEN (echter Lauf, leer lassen bis zum echten Test)
10. UPLOAD-ANLEITUNG-GitHub.md - VORHANDEN
11. UPLOAD-READY.txt - VORHANDEN
12. havers.py - VORHANDEN
13. havers_example.py - VORHANDEN (nur BEISPIEL, kein echtes HAVERS)
14. requirements.txt - VORHANDEN
15. teil-b/B-Testprotokoll-Vorlage.txt - Ordner teil-b VORHANDEN
16. teil-b/B4-Testtext.txt - Ordner teil-b VORHANDEN
17. teil-c/Bild-Batch-Manifest.csv - Ordner teil-c VORHANDEN
18. teil-c/Bild-Prompts.md - Ordner teil-c VORHANDEN
19. teil-c/Blind-Bewertungsbogen.csv - Ordner teil-c VORHANDEN
20. teil-c/Pre-Reg-Vorlage.md - Ordner teil-c VORHANDEN
21. teil-d/D-Prompts.md - Ordner teil-d VORHANDEN
22. teil-d/D-Transkript-Vorlage.txt - Ordner teil-d VORHANDEN
23. tests/run_all.py - Ordner tests VORHANDEN
24. tests/test_a1_format.py - Ordner tests VORHANDEN
25. tests/test_a2_decoder.py - Ordner tests VORHANDEN
26. tests/test_a3_delta.py - Ordner tests VORHANDEN
27. tests/test_a4_null_eins.py - Ordner tests VORHANDEN
28. tests/test_a5_3x.py - Ordner tests VORHANDEN
29. tests/test_a6_hash.py - Ordner tests VORHANDEN

Wichtig: Ich konnte nur die Root-Liste sehen, nicht den Inhalt der Unterordner tests/, teil-b/, teil-c/, teil-d/.
Bitte auf GitHub einmal kurz in jeden Ordner tippen und zaehlen:
- tests/ muss 7 Dateien haben (run_all + A1 bis A6)
- teil-b/ muss 2 Dateien haben
- teil-c/ muss 4 Dateien haben
- teil-d/ muss 2 Dateien haben
Wenn da eine fehlt, sag mir welche, ich schicke sie dir einzeln nach.

## 2. Diese ZIP - NOCH HOCHLADEN (2 versteckte Dateien + 3 Check-Dateien)
Diese 5 Dateien sind in dieser ZIP und fehlen bisher auf GitHub:

- gitignore-UM_BENENNEN_in_.gitignore.txt - FEHLTE. Nach Upload auf GitHub umbenennen in: .gitignore
  Verhindert, dass __pycache__ und Logs hochgeladen werden.
- github-workflows-test-UM_BENENNEN_in_test.yml.txt - FEHLTE. Nach Upload auf GitHub als .github/workflows/test.yml anlegen.
  Laesst pytest bei jedem Push automatisch laufen. Anleitung steht in der Datei selbst.
- 00_CHECK_NACH_UPLOAD_08-12-2026.md - diese Datei, nur zum Nachweisen.
- UPLOAD-READY-08-12-2026.txt - kurze Liste fuer den Upload.
- CHECKLISTE-NACHCHECK-08-12-2026.md - zum Abhaken.

Achtung Handy: Dateien mit Punkt am Anfang (.gitignore, .github) siehst du auf dem Handy oft nicht.
Deswegen heissen sie in dieser ZIP extra so mit UM_BENENNEN im Namen. Auf GitHub umbenennen, dann erscheinen sie richtig.

## 3. Das fehlt noch - ABER das ist kein Datei-Upload
Das kannst du nicht durch Hochladen einer ZIP erledigen, das musst du ausfuellen / erzeugen:

1. Echter HAVERS-Code - existiert nicht als Datei in der ZIP, darf nicht erfunden werden.
   Kommt in Anhang-A.md, mit woertlichem Zitat aus deinem Code.
2. Anhang-A.md ausgefuellt - aktuell nur Vorlage / leer auf GitHub.
   Ohne Anhang A kein Start, Urteil waere NICHT PRUEFBAR.
3. Pre-Reg fuer Teil C ausgefuellt - vor den Bildern ausfuellen.
   Datei: teil-c/Pre-Reg-Vorlage.md
4. Echte 12 Bilder fuer Teil C - erst nach Pre-Reg generieren, blind + doppelt bewerten.
5. Echte 5 Transkripte fuer Teil D - erst im echten Lauf erstellen.
6. Testprotokoll.txt ausgefuellt - erst nach echtem Lauf, nicht die SIMULATION ueberschreiben.

Solange havers_example.py drin ist, ist jeder Lauf nur SIMULATION oder DRY-RUN, nie BESTANDEN fuer echtes HAVERS.

## 4. Nicht ueberschreiben!
- Anhang-A.md NICHT mit leerer Vorlage ueberschreiben, wenn du schon etwas eingetragen hast.
- Testprotokoll.txt NICHT ueberschreiben, wenn du schon einen echten Lauf eingetragen hast.
- Testprotokoll-SIMULATION.txt NICHT ueberschreiben.
- README.md NICHT ueberschreiben, es ist schon die V2.3-Version oben.

## 5. Upload in 3 Schritten
1. Diese ZIP auf Handy entpacken.
2. Auf GitHub im Repo havers: Add file > Upload files > alle 5 Dateien hochladen.
   Danach die 2 UM_BENENNEN-Dateien auf GitHub umbenennen wie in Abschnitt 2 beschrieben.
3. Commit: "Nachcheck 08.12.2026: .gitignore + CI-Workflow + Check-Datei, 29 Dateien schon oben"

Danach: Anhang A fuellen, Pre-Reg ausfuellen, erst dann Test starten.
