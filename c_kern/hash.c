// HAVERS C-Kern - AUSNAHME, nur 1 Funktion: Prüf-Hash
// Nur benutzen, wenn Messung beweist, dass Go zu langsam ist.
// Sonst bleibt alles in Go + Python. Mensch sieht immer Deutsch über Decoder.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
// Minimaler SHA256 nur für Prüf-Hash - gekürzt, in Produktion OpenSSL oder SHA256-Lib nutzen
// Hier: einfache Prüfsumme als Platzhalter, die zeigt, wo C sitzen würde.
// Echte SHA256 in C wäre 200+ Zeilen, darum hier bewusst als Ausnahme markiert.
uint32_t havers_pruef(const char *text) {
    uint32_t h = 2166136261u;
    while (*text) { h ^= (unsigned char)*text++; h *= 16777619u; }
    return h;
}
int main() {
    printf("C-Pruef H2|D01|C01|0042|E001,E002 = %08x\n", havers_pruef("H2|D01|C01|0042|E001,E002"));
    return 0;
}
