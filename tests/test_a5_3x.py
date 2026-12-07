import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from havers_example import encode
def test_a5_3x():
    msg = "Der Termin am Montag muss verschoben werden."
    r1 = encode(msg)
    r2 = encode(msg)
    r3 = encode(msg)
    assert r1 == r2 == r3
