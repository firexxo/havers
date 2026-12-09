# HAVERS Python-Decoder - FIX v1.9.12 vom 09.12.2026
# Damit Mensch wirklich Deutsch sieht, wie im Go-Kommentar versprochen.
# Decodiert H2|...|PRÜF:...|MENSCH=ENTSCHEIDET und prueft den Hash.
# Normalisiert Umlaute mit NFC (unicodedata), damit Bestätigung immer gleich gehasht wird.
# Neu: E009 = Nicht, damit normal vs. umgekehrt unterscheidbar ist.
# Beispiel:
#   H2|D01|C01|0042|E001,E002|PRÜF:55822af1ca7515e1|MENSCH=ENTSCHEIDET -> Termin, Verschieben
#   H2|D01|C01|0042|E001,E009,E002|PRÜF:...|MENSCH=ENTSCHEIDET -> Termin, Nicht, Verschieben
import hashlib
import unicodedata

WORTERBUCH = {
    "E001": "Termin",
    "E002": "Verschieben",
    "E003": "Fehler",
    "E004": "Bestätigung",
    "E005": "Unklar",
    "E006": "Pflege",
    "E007": "Freiheit",
    "E008": "Mensch entscheidet",
    "E009": "Nicht",
}

NULLEINS = {
    "E001": "00000001",
    "E002": "00000010",
    "E003": "00000011",
    "E004": "00000100",
    "E005": "00000101",
    "E006": "00000110",
    "E007": "00000111",
    "E008": "00001000",
    "E009": "00001001",
}

def normalisiere(text: str) -> str:
    # NFC: Bestätigung bleibt Bestätigung, egal ob als 1 Zeichen oder 2 Zeichen eingegeben
    return unicodedata.normalize("NFC", text)

def pruef_hash(text: str) -> str:
    text = normalisiere(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]

def id_zu_deutsch(id_code: str) -> str:
    return WORTERBUCH.get(id_code, f"UNBEKANNT:{id_code}")

def null_eins(id_code: str) -> str:
    return NULLEINS.get(id_code, "00000000")

def delta(alt: list, neu: list) -> list:
    # Nur Zuwachs, wie im Go-Kern
    alt_set = set(alt)
    out = []
    for n in neu:
        if n not in alt_set:
            alt_set.add(n)
            out.append(n)
    return out

def delta_entfernt(alt: list, neu: list) -> list:
    # Neu im FIX: auch Loeschung zeigen
    neu_set = set(neu)
    out = []
    seen = set()
    for a in alt:
        if a not in neu_set and a not in seen:
            seen.add(a)
            out.append(a)
    return out

def decode(havers_text: str) -> dict:
    # Gibt dict zurueck: ok, ids, deutsch, fehler, pruef_ok
    havers_text = normalisiere(havers_text.strip())
    if havers_text.startswith("FEHLER:"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": havers_text, "pruef_ok": False}
    if not havers_text.startswith("H2|"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: muss mit H2| anfangen", "pruef_ok": False}
    if not havers_text.endswith("|MENSCH=ENTSCHEIDET"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: muss mit |MENSCH=ENTSCHEIDET enden", "pruef_ok": False}
    try:
        # H2|D01|C01|0042|E001,E002|PRÜF:xxx|MENSCH=ENTSCHEIDET
        teile = havers_text.split("|")
        # teile = [H2, D01, C01, 0042, E001,E002, PRÜF:xxx, MENSCH=ENTSCHEIDET]
        if len(teile) != 7:
            return {"ok": False, "ids": [], "deutsch": [], "fehler": f"FEHLER: 7 Felder erwartet, {len(teile)} gefunden (Injektion mit |?)", "pruef_ok": False}
        _, dict_id, ctx, seq_str, data_str, pruef_teil, _ = teile
        if not pruef_teil.startswith("PRÜF:"):
            return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: PRÜF-Feld fehlt", "pruef_ok": False}
        pruef_soll = pruef_teil[5:]
        roh = f"H2|{dict_id}|{ctx}|{seq_str}|{data_str}"
        pruef_ist = pruef_hash(roh)
        pruef_ok = (pruef_ist == pruef_soll)
        if not pruef_ok:
            return {"ok": False, "ids": [], "deutsch": [], "fehler": f"FEHLER: PRÜF-Hash falsch, soll {pruef_ist}, ist {pruef_soll}", "pruef_ok": False}
        seq = int(seq_str)
        if seq < 0 or seq > 9999:
            return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: seq muss 0-9999 sein", "pruef_ok": False}
        if data_str == "":
            ids = []
        else:
            ids = data_str.split(",")
        # Validierung: alle IDs muessen im Woerterbuch sein
        for i in ids:
            if i not in WORTERBUCH:
                return {"ok": False, "ids": ids, "deutsch": [], "fehler": f"FEHLER: unbekannte ID {i}", "pruef_ok": False}
        deutsch = [id_zu_deutsch(i) for i in ids]
        return {"ok": True, "ids": ids, "deutsch": deutsch, "fehler": "", "pruef_ok": True, "dict_id": dict_id, "ctx": ctx, "seq": seq}
    except Exception as e:
        return {"ok": False, "ids": [], "deutsch": [], "fehler": f"FEHLER: {e}", "pruef_ok": False}

if __name__ == "__main__":
    # Beispiele aus dem Go-Kern
    print(decode("H2|D01|C01|0042|E001,E002|PRÜF:55822af1ca7515e1|MENSCH=ENTSCHEIDET"))
    # Negation neu:
    # E001,E009,E002 = Termin, Nicht, Verschieben = "muss nicht verschoben werden"
    print("Negation muss noch mit neuem Hash berechnet werden - siehe Test unten")
