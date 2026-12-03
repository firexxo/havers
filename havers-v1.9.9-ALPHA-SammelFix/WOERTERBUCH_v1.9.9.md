# Wörterbuch Havers v1.9.9 ALPHA – KE-Codes strikt Englisch

**Regel neu in v1.9.9: KE-Codes sind strikt Englisch. Alte deutsche Codes sind nur Alias, kein KE-Code.**
**TEXT bleibt in Originalsprache. Alle Sprachen zeigen auf denselben EN-KE-Code.**

## Mapping Alt -> Neu – Wichtig für Umstieg von v1.9.8

| Alt, nicht mehr verwenden | Neu, KE-Code v1.9.9 | EN | DE |
|---|---|---|---|
| DOM:SCHIFF | DOM:SHIP | ship | Schiff |
| DOM:ARZT, DOM:MEDIZIN, DOM:MEDICAL, DOM:DOCTOR | DOM:MEDICINE | medicine | Medizin |
| DOM:TISCHLER, DOM:TISCHLEREI, DOM:HANDWERK, DOM:WOODWORK, DOM:CARPENTER | DOM:CARPENTRY | carpentry | Tischlerei |
| DOM:HAUS | DOM:HOUSE | house | Haus |
| DOM:FAMILIE | DOM:FAMILY | family | Familie |
| DOM:ELEKTRIZITAET, DOM:ENERGY, DOM:ELEKTRIK | DOM:ELECTRICITY | electricity | Elektrizität |
| OBJ:RUMPF | OBJ:HULL | hull | Rumpf |
| OBJ:TISCH | OBJ:TABLE | table | Tisch |
| OBJ:MAEDCHEN | OBJ:GIRL | girl | Mädchen |
| OBJ:DELFIN | OBJ:DOLPHIN | dolphin | Delfin |
| OBJ:SONNENUNTERGANG | OBJ:SUNSET | sunset | Sonnenuntergang |
| OBJ:SEGELSCHIFF | OBJ:SAILING_SHIP | sailing ship | Segelschiff |

## Verbotene Codes – Kein KE-Code, Fehler wenn verwendet

- DOM:MEDIZIN, DOM:MEDICAL, DOM:DOCTOR, DOM:TISCHLEREI, DOM:HANDWERK, DOM:WOODWORK, DOM:IMAGE, DOM:IMAGE_SCENE, DOM:SCENE_IMAGE, DOM:ENERGY, DOM:ELEKTRIK, DOM:META_TEST
- OBJ:SUPPLY, OBJ:GIRL ist erlaubt, aber OBJ:DOCTOR, OBJ:CARPENTER als OBJ sind nicht erlaubt
- DOM:AMBIG, DOM:NONE, DOM:? – AMBIG ist STATUS, keine DOM
- SUBJ: – Feld nicht erlaubt

## CSV

Gleiche Daten als CSV in WOERTERBUCH_v1.9.9.csv für Import.
