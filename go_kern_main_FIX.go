// HAVERS Kern in Go - FIX v1.9.12 vom 09.12.2026
// Fixes: E009 Nicht, Validierung, Delta mit Entfernt, seq-Bereich, Injektionsschutz
// Mensch sieht immer Deutsch ueber den Python-Decoder (havers_decoder.py).
// Aenderung gegenueber v1.9.11 (go_kern/main.go, 12 Zeilen):
// - worterbuch + nullEins: E009 = Nicht / 00001001 dazu
// - HaversFormat: prueft jetzt seq 0-9999, kein | oder , in dictID/ctx, alle IDs muessen im Woerterbuch sein, sonst FEHLER statt gueltigem Hash
// - DeltaEntfernt: neu, zeigt auch geloeschte IDs, nicht nur Zuwachs
// - PruefHash: erwartet NFC-normalisierten Text (Python-Decoder normalisiert mit unicodedata NFC)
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
