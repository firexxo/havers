# Havers v1.8 - Wörterbuch und Lerndatei getrennt
Festgehalten: Wörterbuch und Lerndatei müssen getrennt sein, sonst wird Wörterbuch aufgebläht. Beispiel: Arzt und Tischler sagen beide Rumpf, meinen aber anderes im anderen Zusammenhang.

## Trennung
### Wörterbuch, Kern, klein, stabil
- Nur 1 Wort, 1 Kern Bedeutung, 1 Beispiel, keine Fehler, keine langen Erklärungen.
- Domänen nur als Kurz Tag, kein eigener Eintrag pro Domäne.
- Beispiel Rumpf:
  - Kern: Hauptteil bzw. Körper eines Ganzen, mittlerer Teil ohne Kopf und Gliedmaßen
  - Beispiel: Der Rumpf trägt den Kopf.
  - Domänen: [MED] Torso, [HOLZ] Korpus aus Holz, [SCHIFF] Schiffskörper, Hull
- Regel: Wörterbuch wird nie mit Fehlern aufgebläht. Fehler bleiben in Lerndatei.

### Lerndatei, veränderlich, pro Domäne, pro Fehler
- Enthält Fehler Log, Delta, Domänen Overlay, persönliche Lern Zeilen.
- Wird nur geladen wenn Domäne aktiv ist, Lazy Load, sonst nicht.
- Beispiel Lerndatei:
  - [MED] Rumpf = Torso, Brust, Bauch. Schmerzen im Rumpf = Brust oder Bauch, nie Holz oder Schiff. Fehler: Rumpf als Holzteil gelesen, korrigiert 2026-11-29.
  - [HOLZ] Rumpf = Tragender Korpus aus Holz, z.B. Schiffsrumpf aus verleimten Planken ohne Mast und Aufbau. Fehler: Rumpf als Torso gelesen, korrigiert.
  - [SCHIFF] Rumpf = Hull, gebogener Holzkörper mit spitzem Bug, trägt Mast, Deck, Ladung. Fehler: Schnauze Fehler, Rumpf als Schnauze gebaut, korrigiert mit SHAPE:HULL=gebogen, BOW=spitz.
- Regel: Lerndatei kopiert nie Kern Bedeutung, sie verlinkt nur mit -> Rumpf und wird nur geladen wenn Fall wirklich auftritt.

## Kontext Tag
- Tag nur einmal pro Absatz oder bei Themenwechsel setzen, danach gilt er bis zum nächsten Tag.
- Beispiel: [DOM:SCHIFF] Rumpf = Schiffsrumpf, nicht Torso und nicht Möbelteil. Ohne Tag gilt Alltags Bedeutung, mit Tag überschreibt Domäne eindeutig.
- So braucht man nicht 3 Rumpf Einträge, sondern 1 Eintrag mit 3 Tags.

## Lazy Load, Token Sparen
- Lade per Triggerwort nur passenden Mini Abschnitt, z.B. Rumpf [SCHIFF], statt ganze Datei.
- Wörterbuch bleibt schlank zum Nachschlagen, Lerndatei zeigt Lernweg mit Fehlern.
- Neues erst nach zweimal richtiger Nutzung ins Wörterbuch, sonst bleibt es in Lerndatei als Vorschlag.

## Token Vergleich
- Aufgebläht, alles in Wörterbuch: 180 Token pro Prompt
- Getrennt, Wörterbuch allein: 20 Token pro Prompt
- Getrennt, Wörterbuch + 1 Domänen Overlay: 28 Token pro Prompt
- Gespart: 152 Token, 84.4% weniger, weil nur 1 Domäne geladen wird, nicht alle.

## Mensch liest mit, getrennt
- Wörterbuch zum Nachschlagen: Was heißt Rumpf grundsätzlich?
- Lerndatei zum Lernen: Was war mein Fehler mit Rumpf, was habe ich gelernt, in welcher Domäne?
- Fehler bleibt in Lerndatei sichtbar, nicht im Wörterbuch, damit Wörterbuch sauber bleibt.

## Status
Havers v1.8 festgemacht. Wörterbuch klein und stabil, Lerndatei pro Domäne und pro Fehler, Lazy Load, Kontext Tag, Mensch kann beides getrennt lesen und mitdenken.
