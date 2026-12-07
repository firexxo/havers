import hashlib, os
def test_a6_hash():
    data = b"HAVERS-Test-Paket-V2.3"
    h = hashlib.sha256(data).hexdigest()
    assert len(h) == 64
    assert h == hashlib.sha256(data).hexdigest()
    p = os.path.join(os.path.dirname(__file__), "..", "teil-b", "B4-Testtext.txt")
    assert os.path.exists(p)
