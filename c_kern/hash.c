// HAVERS C-Kern - AUSNAHME, nur 1 Funktion: Prüf-Hash
// Nur wenn Messung beweist, dass Go zu langsam ist.
#include <stdio.h>
#include <stdint.h>
uint32_t havers_pruef(const char *text){ uint32_t h=2166136261u; while(*text){ h^=(unsigned char)*text++; h*=16777619u; } return h; }
int main(){ printf("C-Pruef H2|D01|C01|0042|E001,E002 = %08x\n", havers_pruef("H2|D01|C01|0042|E001,E002")); return 0; }
