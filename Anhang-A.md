# Anhang A - Code-Inventar - SO AUSFUELLEN, mit Beispiel-Code
# Datei auf GitHub: Anhang-A.md
# Diese Datei hier ist ein AUSGEFUELLTES BEISPIEL zum Abschreiben.
# Das Beispiel ist NICHT echtes HAVERS. Es zeigt nur, WIE du ausfuellst.
# Deinen echten Code kopierst du 1 zu 1 an die Stellen mit [HIER...].

Stand: 08.12.2026
Repo: github.com/firexxo/havers
Commit-Hash nach Upload: [HIER DEINEN NEUEN COMMIT-HASH EINTRAGEN, z.B. d059747...]

---

## 1. Wo liegt der Code? - SO AUSFUELLEN

Schreib hier hin, wo dein Code liegt. 3 Zeilen reichen.

BEISPIEL, so sieht ausgefuellt aus:
Echter Code liegt in Datei: havers_example.py
Pfad: / (Root, ganz oben im Repo)
Commit: d059747b118097ba33f4e2eff4632255dc3c133e

DEIN ECHTER EINTRAG, hier reinschreiben:
Echter Code liegt in Datei: [HIER DEINE DATEI, z.B. Havers/havers.py oder c_kern/havers.c oder go_kern/main.go]
Pfad: [HIER DEIN ORDNER, z.B. /Havers oder /c_kern]
Commit: [HIER DEIN COMMIT-HASH]

Wenn du noch keinen echten Code hast, schreib ehrlich:
Echter Code liegt in Datei: Kein echter Code vorhanden
Pfad: -
Commit: -

---

## 2. Woertliches Zitat - ENCODE - MIT CODE-BEISPIEL

Hier kopierst du deinen Code 1 zu 1 rein. Nichts umschreiben, nichts kuerzen, auch Fehler mitkopieren.

BEISPIEL - Das ist nur das BEISPIEL aus havers_example.py, NICHT echtes HAVERS:
Kurzform = HAVERS-KURZ: + Klartext

```python
def encode(text: str) -> str:
    # BEISPIEL, kein echtes HAVERS
    # Macht nur: HAVERS-KURZ: + Klartext
    return "HAVERS-KURZ:" + text

# Beispiel:
# Eingabe:  Der Termin am Montag muss verschoben werden.
# Ausgabe: HAVERS-KURZ:Der Termin am Montag muss verschoben werden.
```

DEIN ECHTER CODE, hier 1 zu 1 reinkopieren:

```python
[HIER DEINEN ECHTEN ENCODE-CODE EINFUEGEN]
# So geht es auf dem Handy:
# 1. Deine Code-Datei auf GitHub oeffnen
# 2. Code markieren, Kopieren
# 3. Hier einfuegen, zwischen die ```python Zeilen
```

---

## 3. Woertliches Zitat - DECODE - MIT CODE-BEISPIEL

BEISPIEL - Auch nur BEISPIEL, kein echtes HAVERS:
Decode = Prefix abziehen

```python
def decode(code: str) -> str:
    # BEISPIEL, kein echtes HAVERS
    # Macht nur: Prefix HAVERS-KURZ: abziehen
    prefix = "HAVERS-KURZ:"
    if code.startswith(prefix):
        return code[len(prefix):]
    return code

# Beispiel:
# Eingabe: HAVERS-KURZ:Der Termin am Montag muss verschoben werden.
# Ausgabe: Der Termin am Montag muss verschoben werden.
```

DEIN ECHTER CODE, hier 1 zu 1 reinkopieren:

```python
[HIER DEINEN ECHTEN DECODE-CODE EINFUEGEN]
```

---

## 4. Woerterbuch / Lern-Datei - SO AUSFUELLEN

BEISPIEL, so sieht ausgefuellt aus:
Woerterbuch-Datei: HAVERS_Sprache_v1.8_WOERTERBUCH_LERNDATEI_GETRENNT.md
Lern-Datei: learn/ (Ordner)
Wie viele Eintraege: [HIER ZAHL EINTRAGEN, z.B. 120]

DEIN ECHTER EINTRAG:
Woerterbuch-Datei: [HIER DEINE DATEI, z.B. dict/woerterbuch.txt oder HAVERS_Sprache_v1.8_...]
Lern-Datei: [HIER DEINE DATEI / ORDNER]
Wie viele Eintraege: [HIER ZAHL]

Wenn du kein Woerterbuch hast, schreib:
Woerterbuch-Datei: Kein Woerterbuch vorhanden

---

## 5. Was ist BEISPIEL und was ist ECHT? - SO AUSFUELLEN

Das musst du immer dazu schreiben, sonst ist der Test nicht pruefbar.

BEISPIEL, so ausfuellen:
- havers_example.py = NUR BEISPIEL, macht nur: HAVERS-KURZ: + Klartext
- Echter Code = [HIER DEINE DATEI, z.B. Havers/havers.py]
- Solange nur Beispiel drin ist: Lauf ist nur SIMULATION / DRY-RUN, nie BESTANDEN

Wenn du nur Beispiel hast, schreib:
- havers_example.py = NUR BEISPIEL
- Echter Code = Kein echter Code vorhanden
- Lauf ist nur SIMULATION / DRY-RUN, nie BESTANDEN fuer echtes HAVERS

---

## 6. Bestaetigung - SO AUSFUELLEN

Ich bestaetige, dass der oben zitierte Code der echte Code ist, den ich getestet habe.
Wenn es nur Beispiel ist, schreib dazu: "Nur Beispiel, kein echter Code"

Datum: 08.12.2026
Name: Frank Havers

---

## CHECK: Ist Anhang A fertig?
[ ] 1. Wo liegt der Code? - ausgefuellt
[ ] 2. ENCODE-Code 1 zu 1 reinkopiert
[ ] 3. DECODE-Code 1 zu 1 reinkopiert
[ ] 4. Woerterbuch / Lern-Datei ausgefuellt
[ ] 5. BEISPIEL vs ECHT ausgefuellt
[ ] 6. Datum + Name eingetragen
[ ] Auf GitHub als Anhang-A.md hochgeladen / ueberschrieben

Wenn alle 6 Haken drin sind, darf der Test starten.
Wenn einer fehlt, ist das Urteil NICHT PRUEFBAR.
