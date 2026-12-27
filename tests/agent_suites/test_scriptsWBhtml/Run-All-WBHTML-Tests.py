from pathlib import Path
import subprocess

# Runs every whiteboard_html script in isolation, in a fixed order, capturing
# console output. Does not touch Agent/test_scriptsA4 or Agent/test_scriptsWBpdf.
dir = Path(__file__).resolve().parent
log = dir / "run_all_output.txt"
if log.exists():
    log.unlink()
scripts = sorted(p for p in dir.glob("Run-WBHTML-*.py")
                 if p.name != "Run-WBHTML-Tests.py")
for s in scripts:
    with log.open("a", encoding="utf-8", newline="\n") as f:
        f.write("==== %s ====\n" % s.name)
    with log.open("a", encoding="utf-8", newline="\n") as f:
        subprocess.run(["py", "-3", str(s)], stdout=f, stderr=subprocess.STDOUT)
print("ALL_WBHTML_TESTS_DONE")
