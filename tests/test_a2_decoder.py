import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from havers_example import encode, decode
def test_a2_decoder_normal():
    msg = "Der Termin am Montag muss verschoben werden."
    assert decode(encode(msg)["kurzform"]) == msg
def test_a2_decoder_umgekehrt():
    msg = "Der Termin am Montag muss nicht verschoben werden."
    assert decode(encode(msg)["kurzform"]) == msg
