import subprocess, sys
print("HAVERS Test Paket V2.3, run_all.py")
print("BEISPIEL-Code aktiv, kein echtes HAVERS. Siehe README.md")
result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"])
print("Exit-Code:", result.returncode)
print("Wenn Exit-Code 0: Alle Beispiel-Tests bestehen. Das heißt NICHT, dass echtes HAVERS besteht.")
