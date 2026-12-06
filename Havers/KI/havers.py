# HAVERS - Rest in Python (anpassbar, Deutsch-lesbar)
# Kern-Funktionen (ID, Delta, Prüf, Null-Eins) liegen in Go, hier ist die Logik drumherum.
# Mensch sieht immer Deutsch. Mensch entscheidet immer.
import json, hashlib
from pathlib import Path

WOERTERBUCH_PFAD = Path(__file__).parent.parent / "Wörterbuch" / "worterbuch.json"

def lade_worterbuch():
    return json.loads(WOERTERBUCH_PFAD.read_text(encoding="utf-8"))

def id_zu_deutsch(id_code: str) -> str:
    wb = lade_worterbuch()
    eintrag = wb["eintraege"].get(id_code)
    return eintrag["deutsch"] if eintrag else f"UNBEKANNT:{id_code}"

def deutsch_zu_id(deutsch: str) -> str:
    wb = lade_worterbuch()
    for code, e in wb["eintraege"].items():
        if e["deutsch"].lower() == deutsch.lower():
            return code
    return "E005"  # Unklar

def delta_berechnen(alt_ids: list, neu_ids: list) -> list:
    """Nur was neu ist, wird geschickt. Das ist das Delta-Prinzip."""
    return [x for x in neu_ids if x not in alt_ids]

def pruef_hash_erstellen(text: str) -> str:
    """Prüf-Hash, damit man merkt, ob was verändert wurde."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]

def havers_format_erstellen(dict_id="D01", ctx="C01", seq=1, data_ids=None, mensch="MENSCH=ENTSCHEIDET"):
    if data_ids is None:
        data_ids = []
    data_str = ",".join(data_ids)
    roh = f"H2|{dict_id}|{ctx}|{seq:04d}|{data_str}"
    pruef = pruef_hash_erstellen(roh)
    return f"{roh}|PRÜF:{pruef}|{mensch}"

def havers_format_decodieren(havers_text: str) -> str:
    """Decoder: Mensch sieht immer Deutsch, nie nur IDs oder Null-Eins."""
    try:
        teile = havers_text.split("|")
        data = teile[4] if len(teile) > 4 else ""
        ids = [x for x in data.split(",") if x]
        woerter = [id_zu_deutsch(x) for x in ids]
        return " + ".join(woerter) if woerter else "Keine Daten"
    except Exception as e:
        return f"Decoder-Fehler: {e}"

def null_eins_umwandeln(id_code: str) -> str:
    wb = lade_worterbuch()
    eintrag = wb["eintraege"].get(id_code)
    return eintrag["null_eins"] if eintrag else "00000000"

def drei_mal_regel_entscheidungen(entscheidungen: list) -> str:
    """3x-Regel: Erst nach 3x gleicher Entscheidung wird es als Muster genommen. Mensch kann jederzeit zurücknehmen."""
    if len(entscheidungen) < 3:
        return "Noch nicht 3x - weiter beobachten, Mensch entscheidet"
    if len(set(entscheidungen)) == 1:
        return f"3x gleich: {entscheidungen[0]} - Muster erkannt, Mensch kann bestätigen oder zurücknehmen"
    return "Nicht 3x gleich - kein Muster"

if __name__ == "__main__":
    print(havers_format_erstellen(seq=42, data_ids=["E001", "E002"]))
    print(havers_format_decodieren(havers_format_erstellen(seq=42, data_ids=["E001", "E002"])))
    print("Delta:", delta_berechnen(["E001"], ["E001", "E002"]))
    print("Null-Eins E001:", null_eins_umwandeln("E001"))
    print(drei_mal_regel_entscheidungen(["Termin verschieben", "Termin verschieben", "Termin verschieben"]))
