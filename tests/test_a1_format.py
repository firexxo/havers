import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from havers_example import encode
def test_a1_format():
    msg = "Der Termin am Montag muss verschoben werden."
    r = encode(msg)
    assert r is not None
    assert "kurzform" in r and r["kurzform"]
    assert "klartext" in r and r["klartext"] == msg
    assert "lernschritt" in r and r["lernschritt"]
    assert "label" in r and r["label"] == "HAVERS"
    assert "mensch_entscheidet" in r and r["mensch_entscheidet"] is True
