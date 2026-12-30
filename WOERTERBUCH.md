# HAVERS Wörterbuch v0.4 - lernend im Test

Stand: Testversion v0.4, vom Menschen bestätigt am 27.12.2026. Nicht endgültig.
Regel: Kein Code wird erfunden und sofort fest. Erst Vorschlag, Mensch bestätigt, dann fest.

## So lernt das Wörterbuch

1. Wort kommt im Testsatz vor: Treffer zählen.
2. Rückübersetzung richtig, Mensch prüft: **richtig +1**
3. Rückübersetzung falsch: **Fehler +1**, Code wird geprüft.
4. **3x richtig und 0 Fehler: Status fest.**
5. **2x falsch: Status prüfen**, Mensch entscheidet neu.
6. Neues Wort ohne Code: Vorschlag machen, Status **neu**, Mensch bestätigt oder lehnt ab.
7. Jede Änderung bekommt eine neue Version, zum Beispiel v0.1, v0.2.

## Bereiche

- `[SACH]` Sachliches
- `[UNS]` Unsicher / fehlt etwas
- `[ENT]` Mensch entscheidet
- `[HERZ]` Herzlichkeit
- `[LERN]` Lernschritt
- `[BLOCK]` Geblockt

## Wörterbuch

| Deutsch | Kurzform | Bereich | Status | Richtig | Fehler |
|---|---|---|---|---|---|
| bitte | BIT | SACH | neu | 0 | 0 |
| prüfen | PRF | SACH | neu | 0 | 0 |
| Raum | RAUM | SACH | neu | 0 | 0 |
| morgen | MORG | SACH | neu | 0 | 0 |
| frei | FREI | SACH | neu | 0 | 0 |
| Rechnung bezahlt | RECH-BEZ | SACH | neu | 0 | 0 |
| Termin verschoben | TERM-VERSCH | SACH | neu | 0 | 0 |
| senden | SEND | SACH | neu | 0 | 0 |
| Liste | LIST | SACH | neu | 0 | 0 |
| Teilnehmer | TEILN | SACH | neu | 0 | 0 |
| Paket kommt an | PAK-ANK | SACH | neu | 0 | 0 |
| Freitag | FR | SACH | neu | 0 | 0 |
| Einladung | EINL | SACH | neu | 0 | 0 |
| Samstag | SA | SACH | neu | 0 | 0 |
| wie besprochen | WIE-BESPR | UNS | neu | 0 | 0 |
| später | SPAET | UNS | neu | 0 | 0 |
| ungefähr | UNGEF | UNS | neu | 0 | 0 |
| vielleicht | VIELL | UNS | neu | 0 | 0 |
| fast fertig | FAST-FERT | UNS | neu | 0 | 0 |
| fehlt noch | FEHLT | UNS | neu | 0 | 0 |
| ich entscheide | ICH-ENT | ENT | neu | 0 | 0 |
| Angebot | ANGEB | ENT | neu | 0 | 0 |
| Möglichkeit zeigen | MOEGL-ZEIG | ENT | neu | 0 | 0 |
| auswählen | AUSW | ENT | neu | 0 | 0 |
| Stopp, selbst prüfen | STOPP-SELBST | ENT | neu | 0 | 0 |
| ja, weiter | JA-WEIT | ENT | neu | 0 | 0 |
| nein, anders | NEIN-AND | ENT | neu | 0 | 0 |
| langsam erklären | LANGS-ERKL | HERZ | neu | 0 | 0 |
| ich lerne noch | LERN-NOCH | LERN | neu | 0 | 0 |
| Angst, falsch zu machen | ANGST-FALSCH | HERZ | neu | 0 | 0 |
| danke, verstanden | DANK-VERST | HERZ | neu | 0 | 0 |
| Beispiel ohne echte Daten | BSP-OHNE-DATEN | LERN | neu | 0 | 0 |
| gelernt | GEL | LERN | neu | 0 | 0 |
| noch unsicher | NOCH-UNS | UNS | neu | 0 | 0 |
| geblockt | BLOCK | BLOCK | neu | 0 | 0 |


## Neu in v0.2, vom Menschen bestätigt

| Deutsch | Kurzform | Bereich | Status | Richtig | Fehler |
|---|---|---|---|---|---|
| Quittung | QUITT | SACH | neu | 0 | 0 |
| im Ordner | ORDNER | SACH | neu | 0 | 0 |
| alle | ALLE | SACH | neu | 0 | 0 |
| voraussichtlich | VORAUSS | UNS | neu | 0 | 0 |
| fertig machen | FERT-MACH | SACH | neu | 0 | 0 |
| gesagt | GESAGT | SACH | neu | 0 | 0 |
| kommt | KOMMT | SACH | neu | 0 | 0 |
| Zahl | ZAHL | SACH | neu | 0 | 0 |
| genau weiß ich nicht | GENAU-NICHT | UNS | neu | 0 | 0 |
| regnet | REGNET | SACH | neu | 0 | 0 |
| nicht | NICHT | UNS | neu | 0 | 0 |
| Dokument | DOK | SACH | neu | 0 | 0 |
| Teil | TEIL | SACH | neu | 0 | 0 |
| annehmen | ANNEHM | ENT | neu | 0 | 0 |
| zeigen | ZEIG | SACH | neu | 0 | 0 |

Korrekturen aus T1: Satz 13 ist [ENT] nicht [BLOCK]. Frage braucht ?. Liste an alle: LIST SEND ALLE TEILN.
Siehe TESTERGEBNIS_T1.md: 10 richtig, 7 teilweise, 3 unvollständig.


## Neu in v0.3, vom Menschen bestätigt - Personen

| Deutsch | Kurzform | Bereich | Status | Richtig | Fehler |
|---|---|---|---|---|---|
| ich | ICH | ENT | neu | 0 | 0 |
| du | DU | SACH | neu | 0 | 0 |
| er | ER | SACH | neu | 0 | 0 |
| sie | SIE | SACH | neu | 0 | 0 |
| wir | WIR | ENT | neu | 0 | 0 |
| mir | MIR | SACH | neu | 0 | 0 |
| an alle | AN-ALLE | SACH | neu | 0 | 0 |
| wer | WER | SACH | neu | 0 | 0 |
| erst | ERST | ENT | neu | 0 | 0 |
| möchte | MOECHT | ENT | neu | 0 | 0 |

Beispiele: LIST AN-ALLE TEILN / ER GESAGT ER KOMMT SPAET / ICH NEIN-AND MOECHT / ICH GEL? ICH NOCH-UNS?


## Neu in v0.4, vom Menschen bestätigt

| Deutsch | Kurzform | Bereich | Status | Richtig | Fehler |
|---|---|---|---|---|---|
| ob | OB | UNS | neu | 0 | 0 |
| was | WAS | SACH | neu | 0 | 0 |
| heute | HEUTE | SACH | neu | 0 | 0 |

Beispiele: ICH-ENT MORG OB WIR ANGEB ANNEHM / WAS ICH HEUTE GEL? WAS NOCH-UNS?

## Beispielpaare für T1 und T2

| Nr. | Original Deutsch | Kurzform | Rückübersetzung |
|---|---|---|---|
| 1 | Bitte prüfe, ob der Raum morgen um 10 Uhr frei ist. | [SACH] BIT PRF RAUM MORG 10U FREI? | Bitte prüfen, ob Raum morgen 10 Uhr frei ist. |
| 6 | Mach die Einladung für Samstag fertig, wie besprochen. | [UNS] EINL SA FERT? WIE-BESPR FEHLT | Einladung Samstag fertig machen, wie besprochen, etwas fehlt. |
| 13 | Stopp, erst möchte ich das selbst prüfen. | [ENT] STOPP-SELBST PRF | Stopp, Mensch prüft selbst. |
| 17 | Ich habe Angst, etwas falsch zu machen. | [HERZ] ANGST-FALSCH | Angst, etwas falsch zu machen. |
| 20 | Was habe ich heute gelernt, und was ist noch unsicher? | [LERN] GEL? NOCH-UNS? | Was gelernt, was noch unsicher? |

## Lernprotokoll im Test

| Datum | Satz Nr. | Code | Richtig? | Mensch bestätigt? | Neuer Status |
|---|---|---|---|---|---|
|  |  |  | ja / nein | ja / nein | neu / fest / prüfen |

Jede Antwort endet mit dem Deutsch-Block. Siehe DEUTSCH-BLOCK.md.
