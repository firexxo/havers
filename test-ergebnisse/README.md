# test-ergebnisse - Jede KI legt hier ihr Ergebnis ab
# Ordner: test-ergebnisse/, nur .txt + diese README + VORLAGE.txt
# Regel: NIE überschreiben, NIE direkt pushen, NIE löschen. Mensch entscheidet.

## So geht es
1. KI läuft: `python check.py --save --ki META-AI`
   - --ki Pflicht, nur A-Z 0-9 -, z.B. META-AI, GEMINI, GROK, CHATGPT
   - check.py schreibt lokal: test-ergebnisse/TESTERGEBNIS-<KI>-<JJJJ-MM-TT-HHMMSS>.txt
   - Datei existiert schon? Dann wird -1, -2 angehängt, nie überschrieben.
2. User prüft am Handy: Dateiname / Datum / KI stimmen? Letzte Zeile BESTANDEN oder NICHT BESTANDEN?
3. User lädt Datei per GitHub-Web-Upload in Ordner test-ergebnisse/ hoch.
   - Kein Token in Chat, keine KI pusht direkt. Meta AI hier kann nicht direkt auf GitHub pushen.
   - KI mit GitHub-Token + API (ausserhalb Chat) darf nur NEUE Datei in test-ergebnisse/ anlegen, nie ersetzen.
4. Bei NICHT BESTANDEN: Datei nur als Fehlerprotokoll hochladen, nicht als Erfolg. Nur nach Ja vom Mensch.

## Dateiname
TESTERGEBNIS-<KI>-<JJJJ-MM-TT-HHMMSS>.txt
Beispiel: TESTERGEBNIS-META-AI-2026-12-09-143022.txt
Keine Umlaute, keine Leerzeichen.

## Inhalt
- KI-Name / Datum / Version v1.9.13 / Befehl
- Volle check.py-Ausgabe, unverändert
- Letzte Zeile: GESAMT: BESTANDEN / NICHT BESTANDEN (x/y)

## Warum nicht automatisch?
- Dieser Chat hat kein GitHub-Token, kann nicht pushen. Token nie in Chat kopieren = Leak.
- Wer uploadet, könnte fälschen. Deshalb: KI erzeugt nur Datei, Mensch prüft und lädt hoch.
- MENSCH=ENTSCHEIDET: Ob Version freigegeben wird, entscheidet Mensch, nie KI.
