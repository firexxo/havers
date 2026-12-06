# Tests für Hybrid-Paket: Python + Go-Kern Logik
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "Havers" / "KI"))
import havers

def test_format():
    f = havers.havers_format_erstellen(seq=42, data_ids=["E001","E002"])
    assert f.startswith("H2|D01|C01|0042|E001,E002|PRÜF:")
    assert "MENSCH=ENTSCHEIDET" in f

def test_decoder():
    f = havers.havers_format_erstellen(seq=1, data_ids=["E001","E002"])
    assert havers.havers_format_decodieren(f) == "Termin + Verschieben"

def test_delta():
    assert havers.delta_berechnen(["E001"], ["E001","E002"]) == ["E002"]
    assert havers.delta_berechnen([], ["E001"]) == ["E001"]

def test_null_eins():
    assert havers.null_eins_umwandeln("E001") == "00000001"

def test_3x():
    assert "3x gleich" in havers.drei_mal_regel_entscheidungen(["A","A","A"])
    assert "Noch nicht" in havers.drei_mal_regel_entscheidungen(["A","A"])

def test_hash_gleich_go():
    # Python-Hash muss zu Go-Hash passen: ersten 16 Zeichen SHA256
    import hashlib
    roh = "H2|D01|C01|0042|E001,E002"
    assert havers.pruef_hash_erstellen(roh) == hashlib.sha256(roh.encode()).hexdigest()[:16]

if __name__ == "__main__":
    for fn in [test_format, test_decoder, test_delta, test_null_eins, test_3x, test_hash_gleich_go]:
        fn(); print(f"PASS {fn.__name__}")
    print("Alle Python-Tests PASS")
