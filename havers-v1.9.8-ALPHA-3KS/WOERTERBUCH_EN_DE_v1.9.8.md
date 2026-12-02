# Wörterbuch Havers v1.9.8 ALPHA – Englisch / Deutsch (+ Skelett PT / AR)

**Regel:** Wörterbuch ist klein und stabil. Nur BESTÄTIGT zählt. KANDIDAT bleibt im Lernfile, bis bestätigt.
**Alle Sprachen zeigen auf denselben KE-Code.**

## Tabelle

| KE-Code | EN | DE | PT-BR (Skelett) | AR-EG (Skelett) | DOM | Status |
|---|---|---|---|---|---|---|
| DOM:SCHIFF | ship | Schiff | navio | سفينة | SCHIFF | BESTÄTIGT |
| OBJ:RUMPF | hull | Rumpf | casco | هيكل | SCHIFF | BESTÄTIGT |
| ACT:FIX | fix | reparieren | consertar | إصلاح | SCHIFF | BESTÄTIGT |
| DOM:ARZT | doctor | Arzt | médico | طبيب | ARZT | BESTÄTIGT |
| OBJ:PATIENT | patient | Patient | paciente | مريض | ARZT | BESTÄTIGT |
| ACT:EXAMINE | examine | untersuchen | examinar | يفحص | ARZT | BESTÄTIGT |
| DOM:TISCHLER | carpenter | Tischler | marceneiro | نجار | TISCHLER | BESTÄTIGT |
| OBJ:TISCH | table | Tisch | mesa | طاولة | TISCHLER | BESTÄTIGT |
| OBJ:BANK | bank | Bank | banco | بنك | AMBIG | KANDIDAT – ohne DOM nicht raten |
| OBJ:RUMPF | hull | Rumpf | casco | هيكل | AMBIG | KANDIDAT – ohne DOM nicht raten |
| DOM:HAUS | house | Haus | casa | بيت | HAUS | BESTÄTIGT |
| DOM:FAMILIE | family | Familie | família | عائلة | FAMILIE | BESTÄTIGT |
| DOM:ELEKTRIZITAET | electricity | Elektrizität | eletricidade | كهرباء | ELEKTRIZITAET | BESTÄTIGT |
| OBJ:SEGELSCHIFF | sailing ship | Segelschiff | veleiro | سفينة شراعية | SCHIFF | BESTÄTIGT |
| OBJ:DELFIN | dolphin | Delfin | golfinho | دلفين | SCHIFF | BESTÄTIGT |
| OBJ:MAEDCHEN | girl | Mädchen | menina | فتاة | SCHIFF | BESTÄTIGT |
| OBJ:SONNENUNTERGANG | sunset | Sonnenuntergang | pôr do sol | غروب الشمس | SCHIFF | BESTÄTIGT |

## AMBIG-Beispiele – NICHT raten

- Bank: Schiff-Bank oder Geld-Bank? Ohne DOM = AMBIG, fragen.
- Rumpf: Schiff, Körper, Flugzeug? Ohne DOM = AMBIG, fragen.
- Strom: Fluss oder Elektrizität? DOM entscheidet.
- Doktor und Tischler können dasselbe Wort anders meinen. DOM entscheidet.

## Hot Cache

Häufige Wörter lokal gecacht: SCHIFF, RUMPF, FIX, ARZT, TISCHLER, HAUS, FAMILIE.
Hot Cache ist nur Cache, kein Ersatz für Wörterbuch. Cache wird bei BESTÄTIGT aktualisiert.

## CSV

Gleiche Daten als CSV in WOERTERBUCH_EN_DE_v1.9.8.csv für Import.
