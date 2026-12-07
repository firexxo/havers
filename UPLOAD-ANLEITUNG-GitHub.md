# Upload-Anleitung GitHub, morgen früh, Handy tauglich

Ziel: Alle Dateien aus diesem ZIP in dein GitHub Repo laden, damit der Test funktioniert.
Dauer: ca. 15 bis 25 Minuten, je nach Handy.

## Schritt 0: Vor dem Upload, 2 Minuten

- Öffne GitHub App oder github.com im Browser.
- Prüfe: Gibt es schon ein Repo mit Namen havers?
- GitHub-Check am 06.12.2026: Kein öffentlich indexiertes Repo unter github.com/firexxo/havers gefunden.
- Wenn kein Repo da ist: Neues Repo erstellen, Name havers, Sichtbarkeit: Wähle, was du willst. Für echten Test mit Prüfbarkeit: Public. Für privat: Private, dann ist TEIL 0 nur für dich prüfbar, nicht für andere.
- Wenn Repo schon da ist: Prüfe, welche Dateien schon da sind. Lösche nichts, überschreibe nur Dateien mit gleichem Namen, wenn du sicher bist.

## Schritt 1: ZIP entpacken auf Handy

- ZIP auf Handy herunterladen.
- In Dateien App entpacken. Ordner heißt HAVERS-Test-Paket.
- Prüfe: Ordner enthält README.md, HAVERS-Test-Text-V2.3.md, Anhang-A-Vorlage.md, Testprotokoll-Vorlage.txt, Testprotokoll-SIMULATION.txt, havers_example.py, tests/, teil-b/, teil-c/, teil-d/, UPLOAD-ANLEITUNG-GitHub.md, CHECKLISTE-GitHub.md, requirements.txt, .gitignore.

## Schritt 2: Dateien hochladen, Web-Weg, ohne Terminal

In GitHub Web, im Repo:
- Button Add file, dann Upload files.
- Alle Dateien aus dem Ordner hochladen, Ordner-Struktur bleibt erhalten, wenn du ganze Ordner hochlädst.
- Reihenfolge, damit nichts fehlt:
  1. README.md
  2. HAVERS-Test-Text-V2.3.md
  3. Anhang-A-Vorlage.md
  4. Testprotokoll-Vorlage.txt
  5. Testprotokoll-SIMULATION.txt
  6. havers_example.py
  7. requirements.txt
  8. .gitignore
  9. tests/ komplett, mit run_all.py und test_a1 bis test_a6
  10. teil-b/ komplett
  11. teil-c/ komplett
  12. teil-d/ komplett
  13. UPLOAD-ANLEITUNG-GitHub.md
  14. CHECKLISTE-GitHub.md
- Commit-Nachricht: HAVERS Test Paket V2.3 hochgeladen, SIMULATION getrennt von echtem Test
- Commit ausführen.

## Schritt 3: Nach Upload prüfen, 5 Minuten

- Öffne im Repo jede Datei, prüfe, ob Inhalt vollständig ist, nicht abgeschnitten.
- Prüfe: Testprotokoll-SIMULATION.txt ist da und trägt SIM in jeder Zeile.
- Prüfe: Testprotokoll-Vorlage.txt ist leer, ohne SIM-Werte, bereit für echten Lauf.
- Prüfe: Anhang-A-Vorlage.md ist leer, mit Platzhaltern. Anhang A noch nicht gefüllt heißt: TEIL 0 ist noch NICHT PRÜFBAR. Das ist korrekt.
- Prüfe: .gitignore ist da, damit __pycache__ nicht hochgeladen wird.

## Schritt 4: Anhang A füllen, erst danach Test starten

- Anhang A NICHT aus dem Kopf füllen.
- Methode A und B aus HAVERS-Test-Text-V2.3.md, TEIL 0, durchführen.
- Pro Code: Wörtliches Zitat plus 5 Zeilen Kontext, Datei:Zeile mit Permalink, Commit gleich HEAD, Status aktiv.
- Erst wenn Anhang A gefüllt ist, darfst du Teil A bis D starten.

## Schritt 5: Pre-Reg für Teil C, vor Bildern

- teil-c/Pre-Reg-Vorlage.md ausfüllen, Hash speichern, in separatem Ort sichern.
- Erst dann Seeds ziehen, erst dann Bilder generieren.
- Ohne Pre-Reg ist Teil C max UNENTSCHIEDEN, nie BESTANDEN.

## Fehler, die oft passieren

- Fehler: Testprotokoll-SIMULATION.txt als Testprotokoll.txt hochladen. Nicht machen. Simulation und echter Lauf strikt getrennt lassen.
- Fehler: havers_example.py als echtes HAVERS verkaufen. Nicht machen. Beispiel ist Platzhalter, steht in README.md.
- Fehler: Anhang A aus dem Kopf füllen. Nicht machen. Nur wörtliches Zitat aus Repo.
- Fehler: Bilder generieren, dann Pre-Reg schreiben. Nicht machen. Pre-Reg immer zuerst.
- Fehler: [CODE ...] Platzhalter leer lassen und trotzdem Test starten. Nicht machen. Platzhalter leer gleich FAIL.

## Nach Upload

- Schicke mir: Repo-Link, Commit-Hash, Anhang A gefüllt.
- Dann mache ich dir den echten Testlauf, ohne SIM-Präfix, mit denselben V2.3-Regeln.
