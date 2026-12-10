# HAVERS CHECK v1.9.13 - Nach Upload automatisch pruefen
# Befehl: python check.py
# Im entpackten Ordner oder im Repo-Root ausfuehren, keine Argumente, keine Installation, nur Stdlib.
# Gibt BESTANDEN / NICHT BESTANDEN aus, Exit 0 = bestanden, 1 = nicht bestanden.
# Prueft: Dateien + Pfade, Woerterbuch 14, Parser, PRUEF-Hashes, LEER, doppelte Negation, HMAC, NFC.
# Falsche Datei go_kern_main_FIX.go in Root = FEHLER (Pfad-Fehler aus v1.9.12).
import argparse
import datetime
import hashlib
import hmac
import io
import os
import re
import sys
import unicodedata

VERSION = "v1.9.13"
OK = 0
FEHLER = 0

def ok(msg):
    global OK
    OK += 1
    print(f"[OK] {msg}")

def fehler(msg, tun=""):
    global FEHLER
    FEHLER += 1
    print(f"[FEHLER] {msg}")
    if tun:
        print(f"         -> {tun}")

def pruef_hash(text, secret=""):
    text = unicodedata.normalize("NFC", text)
    if not secret:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
    mac = hmac.new(secret.encode("utf-8"), text.encode("utf-8"), hashlib.sha256)
    return mac.hexdigest()[:16]

# Erwartungswerte v1.9.13 - fest, nicht beweglich
ERWARTET_WORTERBUCH = {
    "E001": "Termin", "E002": "Verschieben", "E003": "Fehler", "E004": "Bestätigung",
    "E005": "Unklar", "E006": "Pflege", "E007": "Freiheit", "E008": "Mensch entscheidet",
    "E009": "Nicht", "E010": "Montag", "E011": "Muss", "E012": "Werden",
    "E013": "Max", "E014": "Muster",
}
ERWARTET_PRUEF = {
    "Bild01": ("H2|D01|C01|0001|E001,E010,E011,E002,E012", "cfce95dcdb7c6310"),
    "Bild03": ("H2|D01|C01|0003|E001,E010,E011,E009,E002,E012", "e33cbf7048f819ca"),
    "Bild05": ("H2|D01|C01|0005|E003,E005", "2b04490422c62467"),
    "Bild07": ("H2|D01|C01|0007|E009,E003,E009,E005", "c17c15329a61aaf3"),
    "Bild09": ("H2|D01|C01|0009|E013,E014,E006,E007", "1640405d85f3f1cf"),
    "Bild11": ("H2|D01|C01|0011|E013,E014,E009,E006,E009,E007", "f06606fffa00b158"),
    "Alt-Beispiel": ("H2|D01|C01|0042|E001,E002", "55822af1ca7515e1"),
    "LEER": ("H2|D01|C01|0042|LEER", "e73be16d57e21383"),
}
PARSER_FAELLE = [
    ("Der Termin am Montag muss verschoben werden.", ["E001", "E010", "E011", "E002", "E012"]),
    ("Der Termin am Montag muss nicht verschoben werden.", ["E001", "E010", "E011", "E009", "E002", "E012"]),
    ("Fehler, unklar.", ["E003", "E005"]),
    ("Kein Fehler, nicht unklar.", ["E009", "E003", "E009", "E005"]),
    ("Max Muster: Pflege, Freiheit.", ["E013", "E014", "E006", "E007"]),
    ("Max Muster: Keine Pflege, nicht Freiheit.", ["E013", "E014", "E009", "E006", "E009", "E007"]),
    ("Mensch entscheidet.", ["E008"]),
]

def main():
    global OK, FEHLER
    print(f"HAVERS CHECK {VERSION}")
    print("Befehl: python check.py, keine Argumente, keine Installation")
    print("")

    # 1. Dateien + Pfade
    print("-- Dateien + Pfade --")
    for pfad in ["go_kern/main.go", "havers_decoder.py", "Anhang-A.md", "teil-c/Pre-Reg-FIX-v1.9.13.md"]:
        if os.path.exists(pfad):
            ok(f"Datei da: {pfad}")
        else:
            fehler(f"Datei fehlt: {pfad}", f"Datei {pfad} auf GitHub hochladen, Ziel-Ordner zuerst öffnen")
    if os.path.exists("go_kern_main_FIX.go"):
        fehler("Falsche Datei da: go_kern_main_FIX.go in Root", "Datei auf GitHub löschen, richtiger Pfad ist go_kern/main.go")
    else:
        ok("Falsche Datei nicht da: go_kern_main_FIX.go in Root (gut)")
    print("")

    # 2. Datei-Inhalte
    print("-- Datei-Inhalte --")
    go_text = ""
    if os.path.exists("go_kern/main.go"):
        go_text = open("go_kern/main.go", encoding="utf-8", errors="ignore").read()
        if VERSION in go_text:
            ok(f"go_kern/main.go enthält {VERSION}")
        else:
            fehler(f"go_kern/main.go enthält nicht {VERSION}", "go_kern/main.go neu hochladen, alte überschreiben")
        fehlende = [k for k in ERWARTET_WORTERBUCH if k not in go_text]
        if not fehlende:
            ok("go_kern/main.go: Wörterbuch 14/14 (E001-E014 alle da)")
        else:
            fehler(f"go_kern/main.go: Wörterbuch fehlt {fehlende}", "go_kern/main.go ist noch alt (12 Zeilen, nur E001-E008), neu hochladen")
        for stichwort, tun in [("DeutschZuIDs", "Parser fehlt, go_kern/main.go neu hochladen"), ("LEER", "LEER fehlt, go_kern/main.go neu hochladen"), ("menschentscheidet", "Phrase-Fix fehlt, go_kern/main.go neu hochladen")]:
            if stichwort in go_text:
                ok(f"go_kern/main.go enthält {stichwort}")
            else:
                fehler(f"go_kern/main.go fehlt {stichwort}", tun)
    dec_text = ""
    if os.path.exists("havers_decoder.py"):
        dec_text = open("havers_decoder.py", encoding="utf-8", errors="ignore").read()
        if VERSION in dec_text:
            ok(f"havers_decoder.py enthält {VERSION}")
        else:
            fehler(f"havers_decoder.py enthält nicht {VERSION}", "havers_decoder.py neu hochladen")
        if "deutsch_zu_ids" in dec_text:
            ok("havers_decoder.py enthält deutsch_zu_ids (Parser)")
        else:
            fehler("havers_decoder.py fehlt deutsch_zu_ids", "havers_decoder.py neu hochladen")
    if os.path.exists("Anhang-A.md"):
        anhang = open("Anhang-A.md", encoding="utf-8", errors="ignore").read()
        if VERSION in anhang:
            ok(f"Anhang-A.md enthält {VERSION}")
        else:
            fehler(f"Anhang-A.md enthält nicht {VERSION}", "Anhang-A.md neu hochladen")
    if os.path.exists("teil-c/Pre-Reg-FIX-v1.9.13.md"):
        prereg = open("teil-c/Pre-Reg-FIX-v1.9.13.md", encoding="utf-8", errors="ignore").read()
        if "cfce95dcdb7c6310" in prereg:
            ok("Pre-Reg enthält Bild01 PRÜF cfce95dcdb7c6310")
        else:
            fehler("Pre-Reg fehlt Bild01 PRÜF", "teil-c/Pre-Reg-FIX-v1.9.13.md neu hochladen")
    print("")

    # 3. PRÜF-Hashes nachrechnen
    print("-- PRÜF-Hashes nachrechnen (SHA256, erste 16 Hex, NFC) --")
    for name, (roh, soll) in ERWARTET_PRUEF.items():
        ist = pruef_hash(roh)
        if ist == soll:
            ok(f"PRÜF {name}: {soll}")
        else:
            fehler(f"PRÜF {name}: Soll {soll} Ist {ist}", "havers_decoder.py / go_kern/main.go prüfen, neu hochladen")
    # NFC
    if pruef_hash("Bestätigung") == pruef_hash(unicodedata.normalize("NFD", "Bestätigung")):
        ok("NFC: Bestätigung NFC vs NFD gleich nach Normalisierung")
    else:
        fehler("NFC: Bestätigung NFC vs NFD verschieden", "Decoder muss NFC normalisieren")
    # ß bleibt ß
    if pruef_hash("Straße") != pruef_hash("STRASSE"):
        ok("ß bleibt ß: Straße != STRASSE (kein SS, kein Casefold)")
    else:
        fehler("ß-Regel: Straße == STRASSE", "Kein Casefold / ß->ss machen")
    print("")

    # 4. Decoder-Funktionen, wenn importierbar
    print("-- Decoder-Funktionen (havers_decoder.py importieren) --")
    try:
        sys.path.insert(0, ".")
        import havers_decoder as dec
        # Parser
        for satz, soll_ids in PARSER_FAELLE:
            try:
                ist_ids = dec.deutsch_zu_ids(satz)
            except Exception as e:
                fehler(f"Parser '{satz}': Absturz {e}", "havers_decoder.py prüfen")
                continue
            if ist_ids == soll_ids:
                ok(f"Parser '{satz[:30]}...' -> {soll_ids}")
            else:
                fehler(f"Parser '{satz}': Soll {soll_ids} Ist {ist_ids}", "havers_decoder.py prüfen, Parser-Regel: Grammatik ignoriert, E009 negiert nächste ID")
        # LEER
        try:
            leer = dec.havers_format("D01", "C01", 42, [])
            if "LEER" in leer:
                ok("LEER: leere data -> LEER, nicht Doppel-||")
            else:
                fehler(f"LEER: leere data gibt {leer}", "havers_decoder.py / go_kern/main.go prüfen")
        except Exception as e:
            fehler(f"LEER: Absturz {e}", "havers_decoder.py prüfen")
        # Doppelte Negation
        try:
            doppelt = dec.havers_format("D01", "C01", 42, ["E009", "E009"])
            if doppelt.startswith("FEHLER:"):
                ok("Doppelte Negation [E009,E009] -> FEHLER")
            else:
                fehler(f"Doppelte Negation gibt {doppelt}", "Nur [E009,E009] nebeneinander = FEHLER, getrennt erlaubt")
        except Exception as e:
            fehler(f"Doppelte Negation: Absturz {e}", "havers_decoder.py prüfen")
        # Decode Bild01
        try:
            r = dec.decode("H2|D01|C01|0001|E001,E010,E011,E002,E012|PRÜF:cfce95dcdb7c6310|MENSCH=ENTSCHEIDET")
            if r.get("ok") and r.get("deutsch") == ["Termin", "Montag", "Muss", "Verschieben", "Werden"]:
                ok("Decode Bild01 -> Termin, Montag, Muss, Verschieben, Werden")
            else:
                fehler(f"Decode Bild01: {r}", "havers_decoder.py prüfen")
        except Exception as e:
            fehler(f"Decode Bild01: Absturz {e}", "havers_decoder.py prüfen")
        # Gefälschter Hash
        try:
            r = dec.decode("H2|D01|C01|0042|E001,E002|PRÜF:0000000000000000|MENSCH=ENTSCHEIDET")
            if not r.get("ok"):
                ok("Gefälschter Hash wird abgewiesen")
            else:
                fehler("Gefälschter Hash wird akzeptiert", "Decoder muss PRÜF prüfen")
        except Exception as e:
            fehler(f"Gefälschter Hash: Absturz {e}", "havers_decoder.py prüfen")
        # HMAC (optional, nur wenn vorhanden)
        try:
            mit = dec.havers_format("D01", "C01", 42, ["E001", "E002"], secret="test-secret")
            ohne = dec.havers_format("D01", "C01", 42, ["E001", "E002"])
            if mit != ohne and dec.decode(mit, secret="test-secret").get("ok") and not dec.decode(mit).get("ok"):
                ok("HMAC: mit Secret ok, ohne Secret nicht ok")
            else:
                fehler("HMAC: mit/ohne Secret nicht unterschieden", "HMAC nur wenn Secret gesetzt, sonst SHA256")
        except TypeError:
            fehler("HMAC: secret-Parameter fehlt", "havers_decoder.py muss secret unterstützen")
        except Exception as e:
            fehler(f"HMAC: Absturz {e}", "havers_decoder.py prüfen")
    except Exception as e:
        fehler(f"havers_decoder.py nicht importierbar: {e}", "havers_decoder.py in Root hochladen, Syntax prüfen")
    print("")

    # Gesamt
    gesamt = OK + FEHLER
    print(f"Ergebnis: {OK}/{gesamt} Checks OK")
    if FEHLER == 0:
        print("BESTANDEN")
        return 0
    else:
        print("NICHT BESTANDEN")
        print("Nächster Schritt: FEHLER oben abarbeiten, betroffene Datei neu hochladen, dann python check.py nochmal")
        return 1

def _run_with_save():
    parser = argparse.ArgumentParser(description="HAVERS CHECK v1.9.13 - python check.py [--save --ki NAME]")
    parser.add_argument("--save", action="store_true", help="Ergebnis auch in test-ergebnisse/TESTERGEBNIS-<KI>-<Datum>.txt speichern")
    parser.add_argument("--ki", default="META-AI", help="KI-Name, nur A-Z 0-9 - , z.B. META-AI, GEMINI, GROK")
    args = parser.parse_args()
    # Output abfangen, damit --save exakt gleiche Ausgabe speichert wie Konsole
    buf = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = buf
    try:
        code = main()
    finally:
        sys.stdout = old_stdout
    text = buf.getvalue()
    print(text, end="")
    if args.save:
        ki = args.ki.upper()
        if not re.fullmatch(r"[A-Z0-9\-]+", ki):
            print("[FEHLER] --ki darf nur A-Z 0-9 - enthalten, z.B. META-AI")
            return 1
        os.makedirs("test-ergebnisse", exist_ok=True)
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S")
        base_name = f"TESTERGEBNIS-{ki}-{stamp}.txt"
        path = os.path.join("test-ergebnisse", base_name)
        n = 1
        while os.path.exists(path):
            n += 1
            path = os.path.join("test-ergebnisse", f"TESTERGEBNIS-{ki}-{stamp}-{n}.txt")
        header = f"KI: {ki}\nDatum: {stamp}\nVersion: v1.9.13\nBefehl: python check.py --save --ki {ki}\n" + "="*50 + "\n"
        with open(path, "w", encoding="utf-8") as f:
            f.write(header + text)
        print(f"[OK] Ergebnis gespeichert: {path}")
        print("[HINWEIS] Nicht direkt auf GitHub gepusht. Bitte Datei prüfen und per GitHub-Web-Upload in Ordner test-ergebnisse/ hochladen. Mensch entscheidet.")
    return code

if __name__ == "__main__":
    sys.exit(_run_with_save())
