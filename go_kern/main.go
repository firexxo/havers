// HAVERS Kern in Go - nur die 4 wiederkehrenden Funktionen, schnell und stabil
// Mensch sieht immer Deutsch über den Python-Decoder. Go ist nur innen, außen bleibt Havers gleich.
package main

import (
	"crypto/sha256"
	"fmt"
	"strings"
)

var worterbuch = map[string]string{
	"E001": "Termin",
	"E002": "Verschieben",
	"E003": "Fehler",
	"E004": "Bestätigung",
	"E005": "Unklar",
	"E006": "Pflege",
	"E007": "Freiheit",
	"E008": "Mensch entscheidet",
}

var nullEins = map[string]string{
	"E001": "00000001",
	"E002": "00000010",
	"E003": "00000011",
	"E004": "00000100",
	"E005": "00000101",
	"E006": "00000110",
	"E007": "00000111",
	"E008": "00001000",
}

// 1. ID -> Deutsch
func IDZuDeutsch(id string) string {
	if v, ok := worterbuch[id]; ok {
		return v
	}
	return "UNBEKANNT:" + id
}

// 2. Delta: nur was neu ist
func Delta(alt []string, neu []string) []string {
	altSet := map[string]bool{}
	for _, a := range alt {
		altSet[a] = true
	}
	var out []string
	for _, n := range neu {
		if !altSet[n] {
			out = append(out, n)
		}
	}
	return out
}

// 3. Prüf-Hash: ersten 16 Zeichen von SHA256, wie in Python
func PruefHash(text string) string {
	h := sha256.Sum256([]byte(text))
	return fmt.Sprintf("%x", h)[:16]
}

// 4. Null-Eins
func NullEins(id string) string {
	if v, ok := nullEins[id]; ok {
		return v
	}
	return "00000000"
}

func HaversFormat(dictID, ctx string, seq int, data []string) string {
	roh := fmt.Sprintf("H2|%s|%s|%04d|%s", dictID, ctx, seq, strings.Join(data, ","))
	return fmt.Sprintf("%s|PRÜF:%s|MENSCH=ENTSCHEIDET", roh, PruefHash(roh))
}

func main() {
	fmt.Println(HaversFormat("D01", "C01", 42, []string{"E001", "E002"}))
	fmt.Println("Delta:", Delta([]string{"E001"}, []string{"E001", "E002"}))
	fmt.Println("Null-Eins E001:", NullEins("E001"))
	fmt.Println("Deutsch E001:", IDZuDeutsch("E001"))
}
