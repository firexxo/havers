import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from havers_example import encode, decode
def test_a4_null_eins():
    assert encode("")["klartext"] == ""
    assert decode("") is None
    assert encode("0")["klartext"] == "0"
    assert encode("1")["klartext"] == "1"
    assert encode(None) is None
