"""HAVERS Beispiel-Implementierung, nur Platzhalter, NICHT echtes HAVERS.
Ersetze diese Datei durch echten Code aus Anhang A, sobald Anhang A gefüllt ist.
Solange Beispiel-Code drin ist, ist jeder Testlauf nur SIMULATION oder DRY-RUN.
"""
def encode(klartext):
    if klartext is None:
        return None
    return {
        "kurzform": "HAVERS-KURZ:" + str(klartext),
        "klartext": str(klartext),
        "lernschritt": "Kurzform merken, Klartext prüfen, Label prüfen",
        "label": "HAVERS",
        "mensch_entscheidet": True,
    }
def decode(kurzform):
    prefix = "HAVERS-KURZ:"
    if not isinstance(kurzform, str):
        return None
    if not kurzform.startswith(prefix):
        return None
    return kurzform[len(prefix):]
def delta(a, b):
    return abs(float(a) - float(b))
