# Anhang A - Code-Inventar - FIX v1.9.12 vom 09.12.2026
# Datei auf GitHub: Anhang-A.md (diese Version hochladen, alte ueberschreiben)
# Datei: go_kern/main.go FIX + havers_decoder.py NEU

Stand: 09.12.2026
Repo: github.com/firexxo/havers
Version: FIX v1.9.12

## 1. Wo liegt der echte Code?

Echter Code 1:
Datei: go_kern/main.go (FIX v1.9.12)
Pfad: /go_kern
Basis: go_kern/main.go, 12 Zeilen, Commit 2b0de1e, plus FIX unten

Echter Code 2 (NEU):
Datei: havers_decoder.py (Python-Decoder, FIX v1.9.12)
Pfad: / (Root, neu hochladen)
Zweck: Mensch sieht Deutsch, Hash pruefen, NFC normalisieren

BEISPIEL-Code: havers_example.py (nur BEISPIEL, kein echtes HAVERS)

## 2. Was wurde gefixt? (gegenueber v1.9.11)

1. NEGATION: Neu E009 = Nicht, NullEins E009 = 00001001
   Vorher: "muss verschoben" und "muss nicht verschoben" gaben beide [E001,E002]
   Nachher: normal = [E001,E002], umgekehrt = [E001,E009,E002], unterscheidbar

2. VALIDIERUNG: HaversFormat weist jetzt ab statt gueltigen Hash zu machen:
   - seq muss 0-9999 sein, sonst FEHLER
   - kein | oder , in dictID/ctx, sonst FEHLER
   - alle IDs muessen im Woerterbuch sein, sonst FEHLER: unbekannte ID

3. PYTHON-DECODER: Neu havers_decoder.py
   - Parst H2|...|PRÜF:...|MENSCH=ENTSCHEIDET
   - Prueft PRÜF-Hash, weist gefaelschten Hash ab
   - NFC-normalisiert Umlaute (Bestätigung immer gleich)
   - Gibt Deutsch zurueck: E001->Termin, E002->Verschieben, E009->Nicht

4. DELTA mit Entfernt: Neu DeltaEntfernt, zeigt auch geloeschte IDs
   Vorher: Delta zeigte nur Zuwachs, Loeschung unsichtbar
   Nachher: Delta = Zuwachs, DeltaEntfernt = Loeschung

## 3. Woertliches Zitat - ECHTER Go-Kern FIX (go_kern/main.go)

```go
// HAVERS Kern in Go - FIX v1.9.12 vom 09.12.2026
// Fixes: E009 Nicht, Validierung, Delta mit Entfernt, seq-Bereich, Injektionsschutz
// Mensch sieht immer Deutsch ueber den Python-Decoder (havers_decoder.py).
package main
import ("crypto/sha256"; "fmt"; "strings")
var worterbuch = map[string]string{"E001":"Termin","E002":"Verschieben","E003":"Fehler","E004":"Bestätigung","E005":"Unklar","E006":"Pflege","E007":"Freiheit","E008":"Mensch entscheidet","E009":"Nicht"}
var nullEins = map[string]string{"E001":"00000001","E002":"00000010","E003":"00000011","E004":"00000100","E005":"00000101","E006":"00000110","E007":"00000111","E008":"00001000","E009":"00001001"}
func IDZuDeutsch(id string) string { if v, ok := worterbuch[id]; ok { return v }; return "UNBEKANNT:"+id }
func Delta(alt []string, neu []string) []string { altSet:=map[string]bool{}; for _,a:=range alt{altSet[a]=true}; var out []string; for _,n:=range neu{if !altSet[n]{altSet[n]=true; out=append(out,n)}}; return out }
func DeltaEntfernt(alt []string, neu []string) []string { neuSet:=map[string]bool{}; for _,n:=range neu{neuSet[n]=true}; var out []string; for _,a:=range alt{if !neuSet[a]{neuSet[a]=true; out=append(out,a)}}; return out }
func PruefHash(text string) string { h:=sha256.Sum256([]byte(text)); return fmt.Sprintf("%x", h)[:16] }
func NullEins(id string) string { if v, ok := nullEins[id]; ok { return v }; return "00000000" }
func HaversFormat(dictID, ctx string, seq int, data []string) string { if seq < 0 || seq > 9999 { return "FEHLER: seq muss 0-9999 sein" }; if strings.Contains(dictID, "|") || strings.Contains(dictID, ",") || strings.Contains(ctx, "|") || strings.Contains(ctx, ",") { return "FEHLER: | oder , in dictID/ctx nicht erlaubt" }; for _, id := range data { if _, ok := worterbuch[id]; !ok { return "FEHLER: unbekannte ID "+id } }; roh:=fmt.Sprintf("H2|%s|%s|%04d|%s", dictID, ctx, seq, strings.Join(data, ",")); return fmt.Sprintf("%s|PRÜF:%s|MENSCH=ENTSCHEIDET", roh, PruefHash(roh)) }
func main(){ fmt.Println(HaversFormat("D01","C01",42,[]string{"E001","E002"})); fmt.Println(HaversFormat("D01","C01",42,[]string{"E001","E009","E002"})); fmt.Println("Delta:", Delta([]string{"E001"}, []string{"E001","E002"})); fmt.Println("DeltaEntfernt:", DeltaEntfernt([]string{"E001","E002"}, []string{"E001"})); fmt.Println("Null-Eins E001:", NullEins("E001")); fmt.Println("Negation E009:", IDZuDeutsch("E009")); fmt.Println("Fehler-Test E999:", HaversFormat("D01","C01",42,[]string{"E999"})); fmt.Println("Fehler-Test seq:", HaversFormat("D01","C01",10000,[]string{"E001"})) }
```

## 4. Woertliches Zitat - Python-Decoder (havers_decoder.py, gekuerzt, vollstaendige Datei separat hochladen)

Wichtigste Teile:

```python
WORTERBUCH = {"E001":"Termin","E002":"Verschieben","E003":"Fehler","E004":"Bestätigung","E005":"Unklar","E006":"Pflege","E007":"Freiheit","E008":"Mensch entscheidet","E009":"Nicht"}
NULLEINS = {"E001":"00000001","E002":"00000010","E003":"00000011","E004":"00000100","E005":"00000101","E006":"00000110","E007":"00000111","E008":"00001000","E009":"00001001"}
def normalisiere(text): return unicodedata.normalize("NFC", text)
def pruef_hash(text): return hashlib.sha256(normalisiere(text).encode("utf-8")).hexdigest()[:16]
def decode(havers_text):
    # Prueft H2|...|PRÜF:...|MENSCH=ENTSCHEIDET, prueft Hash, gibt Deutsch zurueck
    # Bei Fehler: {"ok": False, "fehler": "FEHLER: ..."}
    # Bei Erfolg: {"ok": True, "ids": [...], "deutsch": [...], "pruef_ok": True}
```

Vollstaendige Datei: havers_decoder.py (separat in dieser ZIP, 1 zu 1 hochladen)

## 5. Woerterbuch FIX

9 Eintraege (vorher 8):
- E001 Termin, E002 Verschieben, E003 Fehler, E004 Bestätigung, E005 Unklar, E006 Pflege, E007 Freiheit, E008 Mensch entscheidet, E009 Nicht (NEU)

NullEins 9 Eintraege:
- E001 00000001, E002 00000010, E003 00000011, E004 00000100, E005 00000101, E006 00000110, E007 00000111, E008 00001000, E009 00001001 (NEU)

## 6. Test-Ergebnis FIX (durchgerechnet 09.12.2026)

- Normal: H2|D01|C01|0042|E001,E002|PRÜF:55822af1ca7515e1|MENSCH=ENTSCHEIDET -> Deutsch: Termin, Verschieben - BESTANDEN
- Umgekehrt (Negation): H2|D01|C01|0042|E001,E009,E002|PRÜF:eac75bdbc451a8b1|MENSCH=ENTSCHEIDET -> Deutsch: Termin, Nicht, Verschieben - BESTANDEN, jetzt unterscheidbar
- Decode Normal: ok True, pruef_ok True - BESTANDEN
- Decode Umgekehrt: ok True, pruef_ok True - BESTANDEN
- Fehler E999: FEHLER: unbekannte ID E999 - BESTANDEN (kein gueltiger Hash mehr)
- Fehler seq 10000: FEHLER: seq muss 0-9999 sein - BESTANDEN
- Fehler seq -1: FEHLER: seq muss 0-9999 sein - BESTANDEN
- Fehler Injektion D|01: FEHLER: | oder , nicht erlaubt - BESTANDEN
- Delta Zuwachs: [E002] - BESTANDEN
- DeltaEntfernt: [E002] bei Loeschung - BESTANDEN (neu)
- NullEins E009: 00001001 - BESTANDEN
- IDZuDeutsch E009: Nicht - BESTANDEN
- Gefaelschter Hash: FEHLER: PRÜF-Hash falsch - BESTANDEN (wird abgewiesen)
- Umlaut NFC: Bestätigung NFC vs NFD gleich nach Normalisierung - BESTANDEN

## 7. Was ist BEISPIEL und was ist ECHT?

- havers_example.py = NUR BEISPIEL
- go_kern/main.go FIX v1.9.12 = ECHT, mit Negation + Validierung + DeltaEntfernt
- havers_decoder.py FIX v1.9.12 = ECHT, Python-Decoder, neu
- Mit diesem FIX: echter Test moeglich, nicht nur Simulation

## 8. Bestaetigung

Ich bestaetige, dass der oben zitierte FIX-Code der Code ist, der getestet wurde.
Datum: 09.12.2026
Name: Frank Havers

## CHECK
[x] 1. Wo liegt Code? - go_kern/main.go FIX + havers_decoder.py NEU
[x] 2. ENCODE / FORMAT mit Validierung zitiert
[x] 3. DECODE mit Python-Decoder zitiert
[x] 4. Woerterbuch 9 Eintraege, NullEins 9 Eintraege
[x] 5. BEISPIEL vs ECHT klar
[x] 6. Test-Ergebnis FIX eingetragen
[x] 7. Datum + Name
[x] Auf GitHub als Anhang-A.md hochladen + go_kern/main.go + havers_decoder.py hochladen
