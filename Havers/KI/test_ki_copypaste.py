import ast
from datetime import datetime
import multiprocessing, os
from pathlib import Path
import sys, traceback
def _run_isolated_ki_check(ki_dir_str: str, result_queue):
    orig = list(sys.path)
    try:
        ki_path = Path(ki_dir_str).resolve()
        if str(ki_path) not in sys.path:
            sys.path.insert(0, str(ki_path))
        loaded=[]; checks=[]
        for py_file in sorted(ki_path.glob("*.py")):
            if py_file.name == Path(__file__).name: continue
            if not py_file.stem.isidentifier(): continue
            src = py_file.read_text(encoding="utf-8")
            tree = ast.parse(src, filename=str(py_file))
            funcs = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
            for fn in ("main","run"):
                if fn in funcs: checks.append(f"{py_file.name}:{fn}() erkannt (nicht automatisch gestartet)")
            mod = __import__(py_file.stem)
            loaded.append(mod.__name__)
        result_queue.put({"ok": True, "loaded_modules": loaded, "callable_checks": checks})
    except Exception as exc:
        result_queue.put({"ok": False, "error": f"{type(exc).__name__}: {exc}"})
    finally:
        sys.path[:] = list(dict.fromkeys(orig))
def _clipboard_roundtrip(sample_text: str):
    if os.name != "nt" and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
        return "SKIP", "Kein Display verfügbar"
    root=None
    try:
        import tkinter as tk
        root=tk.Tk(); root.withdraw()
        root.clipboard_clear(); root.clipboard_append(sample_text); root.update()
        got=root.clipboard_get()
        return ("PASS", f"Roundtrip OK ({len(got)} Zeichen)") if got==sample_text else ("FAIL", f"Abweichung: {got!r}")
    except Exception as exc:
        return "SKIP", f"Kein Display ({exc})" if "display" in str(exc).lower() else ("FAIL", str(exc))
    finally:
        if root is not None:
            try: root.destroy()
            except Exception: pass
def main() -> int:
    init=list(sys.path); results=[]
    script=Path(__file__).resolve(); ki_dir=script.parent; havers_dir=ki_dir.parent
    proto=ki_dir / "Testprotokoll.txt"
    try:
        results.append(("TEST 1", "PASS" if ki_dir.is_dir() else "FAIL", f"KI-Ordner: {ki_dir}"))
        py_files=sorted([p for p in ki_dir.glob("*.py") if p.name!=script.name]) if ki_dir.is_dir() else []
        errs=[]
        for f in py_files:
            try: compile(f.read_text(encoding="utf-8"), str(f), "exec")
            except SyntaxError as e: errs.append(f"{f.name}: Zeile {e.lineno}: {e.msg}")
        if errs:
            results.append(("TEST 2","FAIL","Syntaxfehler: "+"; ".join(errs)))
        else:
            ctx=multiprocessing.get_context("spawn"); q=ctx.Queue(); p=ctx.Process(target=_run_isolated_ki_check, args=(str(ki_dir), q))
            p.start(); p.join(timeout=5.0)
            if p.is_alive():
                p.terminate(); p.join(timeout=2.0)
                if p.is_alive(): p.kill(); p.join(timeout=1.0)
                results.append(("TEST 2","FAIL","Timeout 5s"))
            else:
                if not q.empty():
                    pay=q.get_nowait()
                    if pay.get("ok"):
                        mods=", ".join(pay.get("loaded_modules",[])) or "keine"
                        checks=", ".join(pay.get("callable_checks",[])) or "kein main()/run() auto-gestartet"
                        results.append(("TEST 2","PASS",f"{len(py_files)} KI-Datei(en) OK; Module: {mods}; {checks}"))
                    else: results.append(("TEST 2","FAIL",pay.get("error","")))
                else: results.append(("TEST 2","FAIL",f"Exit {p.exitcode} ohne Ergebnis"))
        s,d=_clipboard_roundtrip("Havers / KI CopyPaste Roundtrip OK"); results.append(("TEST 3",s,d))
        sample="Äpfel äpfel, Öfen öfen, Übung übung, ß — 0123456789\n\nZeile nach Leerzeile: 42 & 99\n\nEnde"
        ok=all(c in sample for c in ("Ä","Ö","Ü","ä","ö","ü","ß")) and any(c.isdigit() for c in sample) and "\n\n" in sample
        if ok:
            s2,d2=_clipboard_roundtrip(sample)
            results.append(("TEST 4", s2, f"Umlaute/Zahlen/Leerzeilen ({d2})" if s2=="PASS" else f"Umlaute lokal OK; Clipboard {d2}" if s2=="SKIP" else d2))
        else: results.append(("TEST 4","FAIL","Testmuster unvollständig"))
        ts=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            proto.write_text("test\n", encoding="utf-8")
            test5_status, test5_detail = "PASS", f"Protokoll: {proto}"
        except Exception as e:
            test5_status, test5_detail = "FAIL", str(e)
        results.append(("TEST 5", test5_status, test5_detail))
        lines=[f"Testprotokoll KI / CopyPaste — {ts}", f"Arbeitsverzeichnis: {havers_dir}", f"KI-Verzeichnis: {ki_dir}", "-"*60]
        for n,s,d in results: lines.append(f"[{s}] {n}: {d}")
        lines.append("-"*60)
        try:
            proto.write_text("\n".join(lines)+"\n", encoding="utf-8")
        except Exception as e:
            print(f"Warnung Protokoll schreiben: {e}")
        for n,s,d in results: print(f"[{s}] {n}: {d}")
        return 1 if any(s=="FAIL" for _,s,_ in results) else 0
    finally:
        sys.path[:]=list(dict.fromkeys(init))
if __name__=="__main__": sys.exit(main())
