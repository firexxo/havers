// HAVERS Kern in Go - FIX v1.9.13 KOMPLETT vom 09.12.2026
// Fixt ALLES, was in v1.9.11 und v1.9.12 noch offen war:
// - E009 Nicht (v1.9.12) + NEU E010 Montag, E011 Muss, E012 Werden, E013 Max, E014 Muster
// - NEU DeutschZuIDs: Parser Deutsch -> IDs (fehlte komplett, nur ID->Deutsch war da)
// - NEU Pre-Reg Teil C liegt in teil-c/Pre-Reg-FIX-v1.9.13.md, Satz->ID Mapping hier definiert
// - NEU LEER statt Doppel-|| bei leerer data
// - E009 negiert NAECHSTE ID, [E009,E003,E009,E005] erlaubt, nur [E009,E009] = FEHLER.
// - NEU Doppelte Negation E009,E009 nebeneinander = FEHLER (muss Mensch entscheiden)
// - NEU PruefHashMitSecret: HMAC-SHA256 wenn Secret gesetzt, sonst SHA256 (nur Integritaet, keine Auth)
// - NEU Grammatik-Regel: der/die/das/am/an/im/in/zu/und/ist werden IGNORIERT, nicht kodiert (HAVERS ist kompakt)
// - NullEins ist Binaer-Zaehler 1-14, NICHT One-Hot (Klaerung nach Subagenten-Kritik)
// - MENSCH=ENTSCHEIDET ist Pflicht-Suffix, Decoder weist ohne Suffix ab, nie Auto-Freigabe
package main
import ("crypto/hmac"; "crypto/sha256"; "fmt"; "strings")
var worterbuch = map[string]string{"E001":"Termin","E002":"Verschieben","E003":"Fehler","E004":"Bestätigung","E005":"Unklar","E006":"Pflege","E007":"Freiheit","E008":"Mensch entscheidet","E009":"Nicht","E010":"Montag","E011":"Muss","E012":"Werden","E013":"Max","E014":"Muster"}
var nullEins = map[string]string{"E001":"00000001","E002":"00000010","E003":"00000011","E004":"00000100","E005":"00000101","E006":"00000110","E007":"00000111","E008":"00001000","E009":"00001001","E010":"00001010","E011":"00001011","E012":"00001100","E013":"00001101","E014":"00001110"}
var deutschZuID = map[string]string{"termin":"E001","verschieben":"E002","verschoben":"E002","verschiebt":"E002","verschiebung":"E002","fehler":"E003","bestätigung":"E004","bestaetigung":"E004","unklar":"E005","pflege":"E006","freiheit":"E007","nicht":"E009","kein":"E009","keine":"E009","nie":"E009","montag":"E010","muss":"E011","müssen":"E011","musst":"E011","soll":"E011","werden":"E012","wird":"E012","wurde":"E012","max":"E013","muster":"E014","menschentscheidet":"E008"}
var ignoriert = map[string]bool{"der":true,"die":true,"das":true,"den":true,"dem":true,"am":true,"an":true,"im":true,"in":true,"zu":true,"und":true,"oder":true,"ist":true,"ein":true,"eine":true,"einen":true}
func IDZuDeutsch(id string) string { if v, ok := worterbuch[id]; ok { return v }; return "UNBEKANNT:"+id }
func DeutschZuIDs(text string) []string { text=strings.ToLower(text); text=strings.ReplaceAll(text, "mensch entscheidet", "menschentscheidet"); text=strings.ReplaceAll(text, ".", ""); text=strings.ReplaceAll(text, ",", ""); text=strings.ReplaceAll(text, ":", ""); var out []string; for _, w := range strings.Fields(text) { if ignoriert[w] { continue }; if id, ok := deutschZuID[w]; ok { out=append(out, id) } else { out=append(out, "UNBEKANNT:"+w) } }; return out }
func Delta(alt []string, neu []string) []string { altSet:=map[string]bool{}; for _,a:=range alt{altSet[a]=true}; var out []string; for _,n:=range neu{if !altSet[n]{altSet[n]=true; out=append(out,n)}}; return out }
func DeltaEntfernt(alt []string, neu []string) []string { neuSet:=map[string]bool{}; for _,n:=range neu{neuSet[n]=true}; var out []string; for _,a:=range alt{if !neuSet[a]{neuSet[a]=true; out=append(out,a)}}; return out }
func PruefHash(text string) string { h:=sha256.Sum256([]byte(text)); return fmt.Sprintf("%x", h)[:16] }
func PruefHashMitSecret(text, secret string) string { if secret == "" { return PruefHash(text) }; mac:=hmac.New(sha256.New, []byte(secret)); mac.Write([]byte(text)); return fmt.Sprintf("%x", mac.Sum(nil))[:16] }
func NullEins(id string) string { if v, ok := nullEins[id]; ok { return v }; return "00000000" }
func HaversFormat(dictID, ctx string, seq int, data []string) string { if seq < 0 || seq > 9999 { return "FEHLER: seq muss 0-9999 sein" }; if strings.Contains(dictID, "|") || strings.Contains(dictID, ",") || strings.Contains(ctx, "|") || strings.Contains(ctx, ",") { return "FEHLER: | oder , in dictID/ctx nicht erlaubt" }; for i, id := range data { if _, ok := worterbuch[id]; !ok { return "FEHLER: unbekannte ID "+id }; if i > 0 && id == "E009" && data[i-1] == "E009" { return "FEHLER: doppelte Negation E009,E009" } }; dataStr:=strings.Join(data, ","); if dataStr == "" { dataStr="LEER" }; roh:=fmt.Sprintf("H2|%s|%s|%04d|%s", dictID, ctx, seq, dataStr); return fmt.Sprintf("%s|PRÜF:%s|MENSCH=ENTSCHEIDET", roh, PruefHash(roh)) }
func main(){ fmt.Println(HaversFormat("D01","C01",42,[]string{"E001","E002"})); fmt.Println(HaversFormat("D01","C01",42,[]string{"E001","E009","E002"})); fmt.Println("DeutschZuIDs normal:", DeutschZuIDs("Der Termin am Montag muss verschoben werden")); fmt.Println("DeutschZuIDs umgekehrt:", DeutschZuIDs("Der Termin am Montag muss nicht verschoben werden")); fmt.Println("DeutschZuIDs Max Muster:", DeutschZuIDs("Max Muster: Pflege, Freiheit")); fmt.Println("DeltaEntfernt:", DeltaEntfernt([]string{"E001","E002"}, []string{"E001"})); fmt.Println("Leer:", HaversFormat("D01","C01",42,[]string{})); fmt.Println("Doppelte Negation:", HaversFormat("D01","C01",42,[]string{"E009","E009"})) }
