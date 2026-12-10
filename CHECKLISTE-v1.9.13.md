# CHECKLISTE v1.9.13 - Abhaken nach Upload
# Datei: CHECKLISTE-v1.9.13.md, in Root hochladen

## Vor Upload
[ ] ZIP auf Handy entpackt, Ordner-Struktur gesehen: go_kern/main.go, teil-c/Pre-Reg-FIX-v1.9.13.md, Rest in Root
[ ] Kein go_kern_main_FIX.go in ZIP (ist jetzt go_kern/main.go)

## Upload, 1 Datei = 1 Upload, immer erst Ziel-Ordner öffnen
[ ] go_kern/main.go in Ordner go_kern hochgeladen, alte überschrieben
[ ] havers_decoder.py in Root hochgeladen, alte überschrieben
[ ] Anhang-A.md in Root hochgeladen, alte überschrieben
[ ] teil-c/Pre-Reg-FIX-v1.9.13.md in Ordner teil-c hochgeladen, NEU
[ ] TESTS-v1.9.13.md in Root hochgeladen, NEU
[ ] TESTPROTOKOLL-v1.9.13.md in Root hochgeladen, NEU
[ ] CHECKLISTE-v1.9.13.md in Root hochgeladen, NEU
[ ] ERWARTUNGSWERTE.txt in Root hochgeladen, NEU
[ ] SO-HOCHLADEN-v1.9.13.txt in Root hochgeladen, NEU

## Alte Dateien löschen
[ ] go_kern_main_FIX.go in Root auf GitHub GELÖSCHT
[ ] SO-HOCHLADEN-FIX-v1.9.12.txt in Root auf GitHub GELÖSCHT (optional, um Verwirrung zu vermeiden)

## Nach Upload, 2-Minuten-Check
[ ] Pfad ist havers/go_kern/main.go, NICHT havers/main.go
[ ] go_kern/main.go öffnen: oben steht v1.9.13, E014 Muster drin, mehr als 12 Zeilen
[ ] havers_decoder.py öffnen: oben steht v1.9.13, deutsch_zu_ids drin
[ ] Anhang-A.md öffnen: oben steht v1.9.13
[ ] teil-c/Pre-Reg-FIX-v1.9.13.md öffnen: Bild01 PRÜF cfce95dcdb7c6310 drin
[ ] Root: go_kern_main_FIX.go ist WEG

## check.py + test-ergebnisse
[ ] check.py in Root hochgeladen, NEU
[ ] test-ergebnisse/README.md + VORLAGE.txt in Ordner test-ergebnisse/ hochgeladen, NEU
[ ] python check.py laufen lassen: Ergebnis 36/36 BESTANDEN
[ ] python check.py --save --ki META-AI: Datei in test-ergebnisse/ erzeugt, geprüft, hochgeladen
[ ] Kein Token in Chat, keine KI pusht direkt

## Commit
[ ] Commit: FIX v1.9.13 KOMPLETT: 14 Einträge + Deutsch-Parser + Pre-Reg Teil C + LEER + HMAC + Pfad-Fix
[ ] Commit-Hash notieren: ____
