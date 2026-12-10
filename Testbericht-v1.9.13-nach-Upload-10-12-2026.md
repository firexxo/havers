# TESTBERICHT HAVERS v1.9.13 - Nach Upload, 10.12.2026
# Version: FIX v1.9.13 KOMPLETT + check.py + test-ergebnisse/
# Datum: 10.12.2026, Nachmittag
# Commit auf GitHub: 391c434fa3c81bba4e810dab84ee502619621854
# Commits: 29 (vorher 27, also 2 neue Commits)
# Methode: Nur GitHub-Datei-Liste geprüft. Inhalt von go_kern/main.go, havers_decoder.py, check.py, teil-c/Pre-Reg konnte via Browser-Cache NICHT direkt gelesen werden. Deshalb: Existenz = geprüft, Inhalt = NICHT VERIFIZIERT, ausser wo anders vermerkt.
# Kein check.py-Lauf auf echtem Repo in diesem Bericht. Das ist der nächste Schritt, nicht dieser Bericht.

## Urteil: TEILWEISE
- Existenz: JA, Upload ist angekommen (2 neue Commits, check.py + test-ergebnisse/ da)
- Platzierung: NEIN, Pre-Reg in Root statt teil-c/, 00-Datei hochgeladen, alte Dateien nicht gelöscht
- Inhalt: NICHT VERIFIZIERT, kein check.py-Lauf auf echtem Repo, kein BESTANDEN möglich
- Kein BESTANDEN, kein NICHT BESTANDEN, sondern TEILWEISE / NICHT PRÜFBAR für Inhalt

## Befund-Tabelle: Datei | Soll-Pfad | Ist-Pfad (laut GitHub-Liste) | Status

| Datei | Soll-Pfad | Ist-Pfad | Status |
|---|---|---|---|
| go_kern/main.go | go_kern/main.go | go_kern/ Ordner da, Datei-Inhalt NICHT VERIFIZIERT | NUR EXISTENZ, INHALT OFFEN |
| havers_decoder.py | Root | Root, Datei da | NUR EXISTENZ, INHALT OFFEN |
| Anhang-A.md | Root | Root, Datei da | NUR EXISTENZ, INHALT OFFEN |
| check.py | Root | Root, Datei da | NUR EXISTENZ, INHALT OFFEN, Lauf fehlt |
| test-ergebnisse/README.md | test-ergebnisse/README.md | test-ergebnisse/ Ordner da, README-Inhalt aus Liste stimmt mit Vorlage überein | EXISTENZ JA, INHALT TEILWEISE |
| test-ergebnisse/VORLAGE.txt | test-ergebnisse/VORLAGE.txt | Ordner da, Datei in Liste nicht einzeln bestätigt | NICHT VERIFIZIERT |
| teil-c/Pre-Reg-FIX-v1.9.13.md | teil-c/Pre-Reg-FIX-v1.9.13.md | NICHT in teil-c bestätigt, steht in ROOT | FEHLER, FALSCHER ORT |
| Pre-Reg-FIX-v1.9.13.md in Root | soll NICHT in Root sein | Root, Datei da | FEHLER, DOPPELT / FALSCH |
| TESTS-v1.9.13.md | Root | Root, Datei da | NUR EXISTENZ |
| TESTPROTOKOLL-v1.9.13.md | Root | Root, Datei da | NUR EXISTENZ |
| CHECKLISTE-v1.9.13.md | Root | Root, Datei da | NUR EXISTENZ |
| ERWARTUNGSWERTE.txt | Root | Root, Datei da | NUR EXISTENZ |
| SO-HOCHLADEN-v1.9.13.txt | Root | Root, Datei da | NUR EXISTENZ |
| 00-WOHIN-GEHOERT-WAS.txt | soll NICHT hochgeladen werden | Root, Datei da | FEHLER, WEGWEISER GEHÖRT NICHT INS REPO |
| go_kern_main_FIX.go | soll GELÖSCHT sein | Root, Datei da | FEHLER, ALTDATEI NICHT GELÖSCHT |
| SO-HOCHLADEN-FIX-v1.9.12.txt | soll GELÖSCHT sein | Root, Datei da | FEHLER, ALTDATEI NICHT GELÖSCHT |

## Was ist kritisch, was ist Kosmetik?
- KRITISCH: Pre-Reg in Root statt teil-c/. check.py sucht es in teil-c/. Pfadfehler = funktionaler Fehler, nicht Kosmetik. Verschieben.
- KRITISCH: Inhalt NICHT VERIFIZIERT. Ohne check.py-Lauf auf echtem Repo kein BESTANDEN. Letzter verifizierter Stand vor Upload (Screenshot) war go_kern/main.go 12 Zeilen, nur E001-E008. Ob nach Upload v1.9.13 drin ist, ist NICHT VERIFIZIERT.
- MITTEL: go_kern_main_FIX.go + SO-HOCHLADEN-FIX-v1.9.12.txt nicht gelöscht. Altlasten verwirren Check / Review. Löschen.
- KOSMETIK: 00-WOHIN-GEHOERT-WAS.txt hochgeladen. Bricht nichts, gehört aber nicht ins Repo. Löschen.
- OK: check.py, test-ergebnisse/, CHECKLISTE / TESTS / PROTOKOLL, Anhang-A, go_kern/, teil-c/ da.

## Nächste Schritte, in dieser Reihenfolge (User mit Handy)
1. LÖSCHEN (zuerst): Auf GitHub löschen: go_kern_main_FIX.go, SO-HOCHLADEN-FIX-v1.9.12.txt, 00-WOHIN-GEHOERT-WAS.txt (alle in Root). Sonst Doppel / Altlast.
2. VERSCHIEBEN (danach): Pre-Reg-FIX-v1.9.13.md aus Root in teil-c/ verschieben: In teil-c/ neu hochladen, dann Root-Version löschen. Nicht nur kopieren, sonst Doppel.
3. check.py LAUFEN LASSEN (zuletzt, auf echtem Repo): Erst nach 1+2. Befehl: python check.py, dann python check.py --save --ki <KI-NAME>. Ergebnis muss 36/36 BESTANDEN sagen, sonst NICHT BESTANDEN mit FEHLER-Liste.
4. Ergebnis in test-ergebnisse/ ablegen: test-ergebnisse/TESTERGEBNIS-<KI>-<JJJJ-MM-TT-HHMMSS>.txt, nie überschreiben, nie direkt pushen, Mensch entscheidet.

## Für andere KIs (Kurzfassung, Langtext in Text-fuer-naechsten-Test-andere-KIs.txt)
- Frisch klonen, nicht nur Liste lesen: git clone https://github.com/firexxo/havers.git, git log -1 --oneline prüfen
- python check.py laufen lassen, volle Ausgabe speichern
- Inhalt prüfen, nicht nur Existenz: go_kern/main.go, havers_decoder.py, check.py, teil-c/Pre-Reg öffnen
- Nichts pushen / committen. Ergebnis nur als Datei / Text an Mensch geben. Mensch entscheidet.
- Zurückgeben: Urteil BESTANDEN / TEILWEISE / NICHT BESTANDEN / NICHT PRÜFBAR + 3 Zeilen: check.py-Output, abweichende Dateien, fehlende Prüfung

## Ehrlichkeit
- Dieser Bericht behauptet NICHT, dass go_kern/main.go nach Upload v1.9.13 enthält. Das ist nicht verifiziert.
- Dieser Bericht behauptet NICHT, dass check.py auf GitHub läuft. Das ist nicht verifiziert.
- Erst nach Fix 1+2 + check.py-Lauf auf echtem Repo kann Urteil BESTANDEN / NICHT BESTANDEN stehen.
- MENSCH=ENTSCHEIDET: Ob Version freigegeben wird, entscheidet Mensch, nie KI.
