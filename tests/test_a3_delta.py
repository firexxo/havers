import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from havers_example import delta
def test_a3_delta():
    toleranz = 0.01
    soll = 1.00
    ist = 1.00
    assert delta(soll, ist) <= toleranz
    assert delta(1.00, 1.02) > toleranz
