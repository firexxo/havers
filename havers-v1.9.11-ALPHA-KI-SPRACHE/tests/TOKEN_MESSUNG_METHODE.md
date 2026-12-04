# Token-Messung - Methode, ehrlich, ohne erfundene Ersparnis

## Was wir morgen messen, was nicht

Wir messen mit 10 Saetzen, nicht mit 100, damit Kosten klein bleiben.

Gemessen wird:
1. Woerter in Eingabe (Klartext) und Woerter in Havers-Ausgabe (KE-Code + TEXT)
2. Zeichen in Eingabe und in Havers-Ausgabe
3. KE-Tokens: Anzahl DOM + ACT + OBJ + STATUS + POS + REL + PERSP + GEOM Felder
4. Fehler: Anzahl falsche DOM, erfundene DOM, geraten, Code umgeschrieben, Geometrie komprimiert
5. Zeit: Tester stoppt mit Stoppuhr, Eingabe bis Ausgabe, in Sekunden. Keine erfundene Zeit.
6. Nacharbeiten: Wie oft musste korrigiert werden? 0 = gut, mehr = teuer.

Nicht gemessen, FEHLT ehrlich:
- Echter Tokenizer (z.B. tiktoken, SentencePiece) - FEHLT
- Echte Kosten in Euro - FEHLT, weil kein Tokenizer und kein Preis pro Modell festgelegt
- Echte Ersparnis in Prozent - 0 % belegt, FEHLT

## Warum Woerter + Zeichen trotzdem sinnvoll sind

Sie zeigen die Anfaenge:
- Wenn Havers-Ausgabe bei kurzen Saetzen laenger ist als Eingabe, dann spart Havers bei kurzen Saetzen noch nichts. Das ist ehrlich.
- Wenn Havers bei wiederholten Saetzen aus Cache kommt, dann spart es. Cache-Test ist in v1.9.11 noch nicht drin, Ziel fuer spaeter.
- Wenn Fehler 0 sind, dann spart man Nacharbeit. Das ist der eigentliche Gewinn in v1.9.11.

## Formel

Brutto-Woerter = Woerter Klartext
Havers-Woerter = Woerter KE-Code + TEXT
Overhead = Havers-Woerter - Brutto-Woerter
Fehler-Kosten = Anzahl Fehler x Nacharbeit (Tester schaetzt: 1 Fehler = 1 neuer Durchlauf)
Netto = Overhead + Fehler-Kosten

Ziel fuer spaeter, nicht behauptet:
- Netto unter 0, wenn Cache greift und Fehler 0 sind
- Zeit schneller als bisheriges System, wenn KE-Code kuerzer zu verarbeiten ist als langer Klartext
- Erst wenn Netto mit echtem Tokenizer ueber 30 % liegt, bleibt Compiler AN, sonst AUS. Das steht schon in Spec.

## Was schneller heissen soll, was nicht

Schneller heisst hier:
- Weniger Nachfragen, weil AMBIG sofort erkannt wird
- Weniger Korrektur-Durchlaeufe, weil Codes aus Whitelist kommen
- Kuerzere Weitergabe zwischen KS1-KS2-KS3, weil KE-Code strukturiert ist

Schneller heisst NICHT:
- Dass wir heute schon gemessen haetten, dass Havers schneller ist als vorhandene Systeme
- Dass wir heute schon Token gespart haetten

Das ist Ziel, nicht Beweis. Der Test morgen prueft, ob die Anfaenge in diese Richtung zeigen.

## Checker

Datei checker/check_tokens.py zaehlt Woerter, Zeichen, KE-Felder fuer die 10 Saetze.
Aufruf: python checker/check_tokens.py
Ergebnis ist Schaetzung, kein Tokenizer-Ergebnis. Im Protokoll als Schaetzung kennzeichnen.
