# HAVERS Python-Decoder - FIX v1.9.13 KOMPLETT vom 09.12.2026
# Fixt ALLES: Deutsch->ID Parser, Pre-Reg Mapping, LEER, doppelte Negation, HMAC, NFC
# Wörterbuch 14 Einträge: E001 Termin, E002 Verschieben, E003 Fehler, E004 Bestätigung,
# E005 Unklar, E006 Pflege, E007 Freiheit, E008 Mensch entscheidet, E009 Nicht,
# E010 Montag, E011 Muss, E012 Werden, E013 Max, E014 Muster
# Grammatik-Regel: der/die/das/den/dem/am/an/im/in/zu/und/oder/ist/ein/eine/einen werden IGNORIERT
# NullEins ist Binär-Zähler 1-14, NICHT One-Hot
# MENSCH=ENTSCHEIDET ist Pflicht, ohne Suffix = FEHLER, nie Auto-Freigabe
# Ohne Secret: PRÜF = SHA256, nur Integrität, KEINE Auth. Mit Secret: HMAC-SHA256, Auth.
import hashlib, hmac, unicodedata, re

WORTERBUCH = {
    "E001": "Termin", "E002": "Verschieben", "E003": "Fehler", "E004": "Bestätigung",
    "E005": "Unklar", "E006": "Pflege", "E007": "Freiheit", "E008": "Mensch entscheidet",
    "E009": "Nicht", "E010": "Montag", "E011": "Muss", "E012": "Werden",
    "E013": "Max", "E014": "Muster",
}
NULLEINS = {
    "E001": "00000001", "E002": "00000010", "E003": "00000011", "E004": "00000100",
    "E005": "00000101", "E006": "00000110", "E007": "00000111", "E008": "00001000",
    "E009": "00001001", "E010": "00001010", "E011": "00001011", "E012": "00001100",
    "E013": "00001101", "E014": "00001110",
}
DEUTSCH_ZU_ID = {
    "termin": "E001", "verschieben": "E002", "verschoben": "E002", "verschiebt": "E002", "verschiebung": "E002",
    "fehler": "E003", "bestätigung": "E004", "bestaetigung": "E004", "unklar": "E005",
    "pflege": "E006", "freiheit": "E007", "nicht": "E009", "kein": "E009", "keine": "E009", "nie": "E009",
    "montag": "E010", "muss": "E011", "müssen": "E011", "musst": "E011", "soll": "E011",
    "werden": "E012", "wird": "E012", "wurde": "E012", "max": "E013", "muster": "E014",
}
IGNORIERT = {"der","die","das","den","dem","am","an","im","in","zu","und","oder","ist","ein","eine","einen"}

def normalisiere(text: str) -> str:
    # NFC: Bestätigung bleibt Bestätigung, ß bleibt ß (kein SS, kein Casefold - Teil B Regel)
    return unicodedata.normalize("NFC", text)

def pruef_hash(text: str, secret: str = "") -> str:
    text = normalisiere(text)
    if not secret:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
    mac = hmac.new(secret.encode("utf-8"), text.encode("utf-8"), hashlib.sha256)
    return mac.hexdigest()[:16]

def id_zu_deutsch(id_code: str) -> str:
    return WORTERBUCH.get(id_code, f"UNBEKANNT:{id_code}")

def null_eins(id_code: str) -> str:
    return NULLEINS.get(id_code, "00000000")

def deutsch_zu_ids(text: str) -> list:
    # Parser Deutsch -> IDs, NEU in v1.9.13
    text = normalisiere(text).lower()
    text = re.sub(r"[.,:;!?]", "", text)
    out = []
    for w in text.split():
        if w in IGNORIERT:
            continue
        if w in DEUTSCH_ZU_ID:
            out.append(DEUTSCH_ZU_ID[w])
        elif w == "mensch" or w == "entscheidet":
            # "Mensch entscheidet" ist E008, nur als Phrase, einzeln ignorieren um Doppel zu vermeiden
            continue
        else:
            out.append(f"UNBEKANNT:{w}")
    # "mensch entscheidet" als Phrase -> E008, wenn beide Wörter da waren
    if "mensch" in text.split() and "entscheidet" in text.split():
        out.append("E008")
    return out

def delta(alt: list, neu: list) -> list:
    alt_set = set(alt)
    out = []
    for n in neu:
        if n not in alt_set:
            alt_set.add(n)
            out.append(n)
    return out

def delta_entfernt(alt: list, neu: list) -> list:
    neu_set = set(neu)
    out, seen = [], set()
    for a in alt:
        if a not in neu_set and a not in seen:
            seen.add(a)
            out.append(a)
    return out

def havers_format(dict_id: str, ctx: str, seq: int, data: list, secret: str = "") -> str:
    if seq < 0 or seq > 9999:
        return "FEHLER: seq muss 0-9999 sein"
    if "|" in dict_id or "," in dict_id or "|" in ctx or "," in ctx:
        return "FEHLER: | oder , in dictID/ctx nicht erlaubt"
    for i, id_code in enumerate(data):
        if id_code not in WORTERBUCH:
            return f"FEHLER: unbekannte ID {id_code}"
        if i > 0 and id_code == "E009" and data[i-1] == "E009":
            return "FEHLER: doppelte Negation E009,E009"
    data_str = ",".join(data) if data else "LEER"
    roh = f"H2|{dict_id}|{ctx}|{seq:04d}|{data_str}"
    return f"{roh}|PRÜF:{pruef_hash(roh, secret)}|MENSCH=ENTSCHEIDET"

def decode(havers_text: str, secret: str = "") -> dict:
    havers_text = normalisiere(havers_text.strip())
    if havers_text.startswith("FEHLER:"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": havers_text, "pruef_ok": False, "mensch_muss_entscheiden": True}
    if not havers_text.startswith("H2|"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: muss mit H2| anfangen", "pruef_ok": False, "mensch_muss_entscheiden": True}
    if not havers_text.endswith("|MENSCH=ENTSCHEIDET"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: muss mit |MENSCH=ENTSCHEIDET enden, Mensch muss entscheiden", "pruef_ok": False, "mensch_muss_entscheiden": True}
    teile = havers_text.split("|")
    if len(teile) != 7:
        return {"ok": False, "ids": [], "deutsch": [], "fehler": f"FEHLER: 7 Felder erwartet, {len(teile)} gefunden", "pruef_ok": False, "mensch_muss_entscheiden": True}
    _, dict_id, ctx, seq_str, data_str, pruef_teil, _ = teile
    if not pruef_teil.startswith("PRÜF:"):
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: PRÜF-Feld fehlt", "pruef_ok": False, "mensch_muss_entscheiden": True}
    pruef_soll = pruef_teil[5:]
    roh = f"H2|{dict_id}|{ctx}|{seq_str}|{data_str}"
    pruef_ist = pruef_hash(roh, secret)
    if pruef_ist != pruef_soll:
        return {"ok": False, "ids": [], "deutsch": [], "fehler": f"FEHLER: PRÜF-Hash falsch, soll {pruef_ist}, ist {pruef_soll}", "pruef_ok": False, "mensch_muss_entscheiden": True}
    try:
        seq = int(seq_str)
    except:
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: seq muss Zahl sein", "pruef_ok": False, "mensch_muss_entscheiden": True}
    if seq < 0 or seq > 9999:
        return {"ok": False, "ids": [], "deutsch": [], "fehler": "FEHLER: seq muss 0-9999 sein", "pruef_ok": False, "mensch_muss_entscheiden": True}
    ids = [] if data_str == "LEER" else data_str.split(",")
    for i, code in enumerate(ids):
        if code not in WORTERBUCH:
            return {"ok": False, "ids": ids, "deutsch": [], "fehler": f"FEHLER: unbekannte ID {code}", "pruef_ok": False, "mensch_muss_entscheiden": True}
        if i > 0 and code == "E009" and ids[i-1] == "E009":
            return {"ok": False, "ids": ids, "deutsch": [], "fehler": "FEHLER: doppelte Negation E009,E009", "pruef_ok": False, "mensch_muss_entscheiden": True}
    deutsch = [id_zu_deutsch(i) for i in ids]
    return {"ok": True, "ids": ids, "deutsch": deutsch, "fehler": "", "pruef_ok": True, "dict_id": dict_id, "ctx": ctx, "seq": seq, "mensch_muss_entscheiden": True}

if __name__ == "__main__":
    print(decode(havers_format("D01","C01",42,["E001","E002"])))
    print(deutsch_zu_ids("Der Termin am Montag muss nicht verschoben werden"))
