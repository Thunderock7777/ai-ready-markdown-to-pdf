#!/usr/bin/env python3
"""verify_os_independence.py -- OS-torture suite for the test-os-independence pipeline.

Implements the 9 concrete checks from the OS-independence testing workflow
(out-of-repo provenance: Agent/os-independence-testing-workflow.txt), then
(unless --skip-regression) compiles the existing regression documents with
MD2PDF_CONFIRM_EXEC=0. Exits non-zero if any single assertion breaks.

Usage:
    python3 tests/verify_os_independence.py --out-dir artifacts/local [--skip-regression]
    python3 tests/verify_os_independence.py --out-dir artifacts/ci --skip-pdf-if-no-tex
    # CI sandbox (test-os.yml's hardened no-mounts docker run):
    python3 /repo/tests/verify_os_independence.py --repo-root /repo --out-dir /out --sandbox

Design notes (deviations from the workflow text, deliberate):
  * Checks that only need fence *execution* (1,2,3-warnings,4,5,9) use
    compile.py --no-render: the Lua filters run inside pandoc, so execution
    semantics are exercised without requiring XeLaTeX. PDF/HTML assertions are
    added whenever the tools exist; --skip-pdf-if-no-tex downgrades them to
    skips instead of failures (Alpine images without TeX Live).
  * Check 4 (Java) skips loudly when no javac and no JDK 11+ are available
    (source-launch mode needs a JDK; a JRE-only host cannot run the fence).
  * Marker files prove execution more robustly than grepping PDF text.
"""

import argparse
import base64
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent          # <repo>/tests
ROOT = HERE.parent                               # repo root (test-os-independence branch)
COMPILE_PY = ROOT / "compile.py"
# documentation/ is intentionally ABSENT on the test-os-independence branch (user decision
# 2026-12-29; main keeps all of it) -- run_regressions() skips when the
# fixture files are missing, so the regression step is a no-op here. The 9
# OS-torture checks generate their own inputs and are unaffected.
DOCS = ROOT / "documentation"

# Sandbox mode (set by main() from --sandbox): checkS then ASSERTS containment
# (outbound network dead, read-only repo unwritable). SANDBOX_REPO_ROOT is the
# tree checkS probes for the write-block; default = this script's repo root
# (/repo inside the CI sandbox image).
SANDBOX_MODE = False
SANDBOX_REPO_ROOT = ROOT

# Tool detection drives graceful degradation: PDF/HTML assertions need xelatex
# (+ texlua/dvisvgm for the whiteboard path), but fence EXECUTION happens
# inside pandoc's Lua filters -- so checks 1-5/9 still run (via --no-render)
# on TeX-less hosts (Alpine containers, windows-latest). javac/java gate
# check 4: single-file source-launch needs a JDK 11+, a JRE-only host cannot
# run the fence at all, so it skips loudly instead of failing.
TOOLS = ("pandoc", "xelatex", "texlua", "dvisvgm", "gcc", "g++", "javac", "java", "node", "mmdc")
HAVE = {t: shutil.which(t) is not None for t in TOOLS}

FAILURES = []   # names of failed checks -- ANY entry => exit 1 (workflow step 2 contract)
PASSES = 0
SKIPS = 0       # skips are NOT failures: "this host cannot exercise the path"


def report(name, ok, detail=""):
    global PASSES
    tag = "PASS" if ok else "FAIL"
    if ok:
        PASSES += 1
    else:
        FAILURES.append(name)
    print(f"[{tag}] {name}" + (f" -- {detail}" if detail else ""), flush=True)


def skip(name, why):
    global SKIPS
    SKIPS += 1
    print(f"[SKIP] {name} -- {why}", flush=True)


def snip(s, head=700, tail=500):
    """Head+tail excerpt of a captured stderr for FAIL details.

    Lua/pandoc errors put the MESSAGE at the head (the traceback follows),
    while TeX-log diagnostics sit near the tail -- showing only the tail
    (the old [-300:] habit) hid the actual message in CI (check4's Lua
    error was invisible for exactly this reason). Keep both ends.
    """
    s = s or ""
    if len(s) <= head + tail:
        return s
    return s[:head] + "\n...[snip]...\n" + s[-tail:]


def compile_doc(md_path: Path, out_dir: Path, env_extra=None, extra_args=(), timeout=1200):
    """Run compile.py on md_path; return CompletedProcess (text-captured).

    env_extra maps env var -> value; a None value REMOVES the var from the
    environment -- check 1 uses it to strip PYTHON and check 9 to strip
    MD2PDF_CACHE, so the filters' own defaults/fallbacks are what get tested.
    cwd = the md file's directory: compile.py pins the pandoc cwd to the
    first input's dir (compile.bat:160 contract), and side-effect marker
    files are restored there by PY_TEMPLATE's audit-hook machinery.
    """
    env = os.environ.copy()
    for k, v in (env_extra or {}).items():
        if v is None:
            env.pop(k, None)
        else:
            env[k] = v
    cmd = [sys.executable, str(COMPILE_PY), str(md_path), "--out-dir", str(out_dir), *extra_args]
    return subprocess.run(cmd, cwd=str(md_path.parent), env=env,
                          capture_output=True, text=True, timeout=timeout)


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


PNG_1X1 = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")


def have_tex():
    return HAVE["xelatex"]


def have_html_tools():
    return HAVE["xelatex"] and HAVE["texlua"]


# ---------------------------------------------------------------------------
# Check S -- sandbox containment self-test (CI sandbox runs only)
# ---------------------------------------------------------------------------
def checkS(root: Path):
    """Prove the boundary the whole sandbox story depends on (suggestion doc §4).

    Runs ONLY with --sandbox (test-os.yml's hardened no-mounts docker run).
    The fence probes both containment guarantees from INSIDE the pipeline:
      (a) outbound network must be dead (--network none)   -> prints NETBLOCKED
      (b) writes into read-only /repo/config must fail     -> prints FSBLOCKED
    Markers carry NO underscores: the LaTeX writer's highlighter escapes them
    (the C\\_OK lesson from CI run #1), and show=false keeps the SOURCE fence
    -- which literally contains both marker words -- out of the tex, so only
    the fence's real OUTPUT can satisfy the assertions. If containment is
    broken, every "never leaves the boundary" claim is void: fail loudly.
    """
    if not SANDBOX_MODE:
        skip("checkS sandbox containment (net+fs)", "--sandbox not passed (CI sandbox only)")
        return
    d = root / "checkS"
    probe = (Path(SANDBOX_REPO_ROOT) / "config" / "__sandbox_probe__.txt").as_posix()
    md = write(d / "note.md", f'''# Check S

```python {{show=false}}
import socket
try:
    _s = socket.create_connection(("1.1.1.1", 80), timeout=2)
    _s.close()
    print("NETOPEN")
except OSError:
    print("NETBLOCKED")
try:
    with open("{probe}", "w") as _f:
        _f.write("x")
    print("FSWRITABLE")
except OSError:
    print("FSBLOCKED")
```
''')
    out = d / "out"
    r = compile_doc(md, out, extra_args=("--no-render",))
    tex = (out / "note.tex").read_text(encoding="utf-8", errors="replace") if (out / "note.tex").exists() else ""
    ok = (r.returncode == 0
          and "NETBLOCKED" in tex and "FSBLOCKED" in tex
          and "NETOPEN" not in tex and "FSWRITABLE" not in tex)
    report("checkS sandbox containment (net+fs)", ok,
           "" if ok else f"rc={r.returncode} net={'NETBLOCKED' in tex} fs={'FSBLOCKED' in tex} err={snip(r.stderr)}")


# ---------------------------------------------------------------------------
# Check 1 -- Python default executable with PYTHON stripped from the env
# ---------------------------------------------------------------------------
def check1(root: Path):
    """Workflow check 1 / report 4.1: Python fence with PYTHON stripped from
    the env. Proves the non-Windows default resolves to python3 (a bare
    `python` default dies with exit 127 on distros that ship only python3).
    The fence both prints and writes a marker file: the marker (restored into
    the doc dir by the side-effect machinery) is the execution proof, and the
    printed text must also appear in the .tex output block."""
    d = root / "check1"
    md = write(d / "note.md", '''# Check 1

```python
print("OK")
open("c1_marker.txt", "w").write("OK")
```
''')
    out = d / "out"
    r = compile_doc(md, out, env_extra={"PYTHON": None}, extra_args=("--no-render",))
    tex = (out / "note.tex").read_text(encoding="utf-8", errors="replace") if (out / "note.tex").exists() else ""
    ok = (r.returncode == 0
          and "OK" in tex
          and (d / "c1_marker.txt").exists())
    report("check1 python-default (PYTHON unset)", ok,
           "" if ok else f"rc={r.returncode} marker={(d / 'c1_marker.txt').exists()} tex_ok={'OK' in tex} err={snip(r.stderr)}")


# ---------------------------------------------------------------------------
# Check 2 -- 0-byte .out cache hit on the second run
# ---------------------------------------------------------------------------
def check2(root: Path):
    """Workflow check 2 / report 4.5: a fence with NO stdout produces a 0-byte
    .out cache artifact; the second run must report "cache hit". This is the
    regression guard for the file_exists fix -- a naive `not f:read(1)` check
    would treat the empty .out as missing and silently disable caching on
    every OS. (The workflow's "plot-only Matplotlib" variant needs matplotlib;
    any no-stdout fence exercises the identical 0-byte code path.)"""
    d = root / "check2"
    md = write(d / "note.md", '''# Check 2

```python
x = 1 + 1        # produces no stdout -> 0-byte .out artifact
```
''')
    out = d / "out"
    r1 = compile_doc(md, out, extra_args=("--no-render",))
    r2 = compile_doc(md, out, extra_args=("--no-render",))
    both_ok = r1.returncode == 0 and r2.returncode == 0
    hit = "cache hit" in (r2.stderr or "")
    report("check2 zero-byte .out cache hit", both_ok and hit,
           "" if (both_ok and hit) else f"rc1={r1.returncode} rc2={r2.returncode} hit={hit} err2={(r2.stderr or '')[-300:]}")


# ---------------------------------------------------------------------------
# Check 3 -- directory masquerading as a file (image + img= attribute)
# ---------------------------------------------------------------------------
def check3(root: Path):
    """Workflow check 3 / report 4.5+5.6: directories masquerading as files.
    On POSIX fopen(dir) succeeds, so the old file_exists returned true for
    directories. fake.png/ must be DROPPED by image_fix (its extension gate
    passes, so only the existence check can catch it) and img="dir_target"
    must warn "expected image not found" -- and the build must survive
    (XeLaTeX must not crash including a directory)."""
    d = root / "check3"
    (d / "fake.png").mkdir(parents=True, exist_ok=True)
    (d / "dir_target").mkdir(parents=True, exist_ok=True)
    md = write(d / "note.md", '''# Check 3

![fig](fake.png)

```python {img="dir_target"}
print("x")
```
''')
    out = d / "out"
    args = () if have_tex() else ("--no-render",)
    r = compile_doc(md, out, extra_args=args)
    err = r.stderr or ""
    ok = (r.returncode == 0
          and "dropped image" in err
          and "expected image not found" in err)
    if have_tex():
        ok = ok and (out / "note.pdf").exists()
    report("check3 directory-as-file (no XeLaTeX crash)", ok,
           "" if ok else f"rc={r.returncode} dropped={'dropped image' in err} imgwarn={'expected image not found' in err} err={snip(err)}")


# ---------------------------------------------------------------------------
# Check 4 -- multi-class Java fence (javac probe + Windows regression guard)
# ---------------------------------------------------------------------------
def java_version():
    if not HAVE["java"]:
        return None
    try:
        r = subprocess.run(["java", "-version"], capture_output=True, text=True, timeout=30)
        m = re.search(r'version "(\d+)[._](\d+)', (r.stderr or "") + (r.stdout or ""))
        if m:
            major = int(m.group(1))
            return major if major > 1 else int(m.group(2))   # 1.8 -> 8
    except Exception:
        pass
    return None


def check4(root: Path):
    """Workflow check 4 / report 4.2: multi-class Java fence (helper class +
    public class Main). Guards the javac-probe fix: os.execute(...)==0 never
    matched Lua 5.4's `true,"exit",0`, so has_javac was false EVERYWHERE and
    Java fences silently used source-launch mode. Fixing it switches Windows
    (and any JDK host) to javac -d + java -cp -- this check is the mandated
    regression test for that switch. Runs wherever a JDK exists; skips loudly
    on JRE-only/Java-8 hosts (like the dev machine: java 1.8, no javac)."""
    d = root / "check4"
    md = write(d / "note.md", '''# Check 4

```java
class Helper {
    static String greet() { return "hi"; }
}
public class Main {
    public static void main(String[] args) throws Exception {
        System.out.println("JAVA_OK:" + Helper.greet());
        java.nio.file.Files.writeString(java.nio.file.Path.of("java_marker.txt"), "done");
    }
}
```
''')
    jv = java_version()
    if not HAVE["javac"] and not (jv and jv >= 11):
        skip("check4 multi-class Java fence",
             f"no javac and no JDK 11+ (java={jv}); source-launch and javac paths both unavailable on this host")
        return
    out = d / "out"
    r = compile_doc(md, out, extra_args=("--no-render",))
    tex = (out / "note.tex").read_text(encoding="utf-8", errors="replace") if (out / "note.tex").exists() else ""
    # The LaTeX writer's syntax highlighter escapes underscores (C\_OK), so accept both forms.
    tex_ok = ("JAVA_OK:hi" in tex) or ("JAVA\\_OK:hi" in tex)
    ok = (r.returncode == 0 and tex_ok and (d / "java_marker.txt").exists())
    report("check4 multi-class Java fence", ok,
           "" if ok else f"rc={r.returncode} tex_ok={tex_ok} marker={(d / 'java_marker.txt').exists()} err={snip(r.stderr)}")


# ---------------------------------------------------------------------------
# Check 5 -- fractional timeout (timeout=0.5 on a 5s sleep)
# ---------------------------------------------------------------------------
def check5(root: Path):
    """Workflow check 5 / report 4.4: timeout="0.5" on a 5s sleep. Primary
    proof is functional (timeout message fired AND the post-sleep print never
    reached the output); wall time is a secondary guard. Tier coverage per
    host: gnu on Debian (fractional via %g), Python watchdog on macOS /
    Alpine-with-python3 (deterministic 124 + process-group kill), plain
    BusyBox last resort, PowerShell branch on Windows (pre-existing,
    unchanged by the patch -- hence the looser Windows wall-time bound)."""
    d = root / "check5"
    # show=false: the source fence would otherwise render SHOULD_NOT_APPEAR into the
    # tex regardless of execution, masking the kill proof.
    md = write(d / "note.md", '''# Check 5

```python {timeout="0.5" show=false}
import time
time.sleep(5)
print("SHOULD_NOT_APPEAR")
```
''')
    out = d / "out"
    t0 = time.time()
    r = compile_doc(md, out, extra_args=("--no-render",))
    dt = time.time() - t0
    err = r.stderr or ""
    tex = (out / "note.tex").read_text(encoding="utf-8", errors="replace") if (out / "note.tex").exists() else ""
    # Functional kill proof: the timeout message fired AND the post-sleep print never
    # reached the output block (highlighted output escapes underscores -> check both).
    killed = ("took too long" in err
              and "SHOULD_NOT_APPEAR" not in tex
              and "SHOULD\\_NOT\\_APPEAR" not in tex)
    # Wall-time guard: <4s per the workflow (POSIX tiers kill fast). On Windows the
    # pre-existing PowerShell branch (taskkill + py launcher) measured 2.8-5.0s jitter
    # on the dev host, so use a looser bound there; the functional proof above is the
    # primary assertion on every platform.
    bound = 4.0 if platform.system() != "Windows" else 7.0
    ok = r.returncode == 0 and killed and dt < bound
    report("check5 fractional timeout=0.5", ok,
           "" if ok else f"rc={r.returncode} dt={dt:.1f}s killed={killed} err={snip(err)}")
    print(f"       (wall time {dt:.2f}s; bound {bound}s; platform={platform.system()})", flush=True)


# ---------------------------------------------------------------------------
# Check 6 -- hostile POSIX path ($ and spaces) for cache + working dir
# ---------------------------------------------------------------------------
def check6(root: Path):
    """Workflow check 6 / report 4.6+9.1: hostile path ($ + spaces) for BOTH
    the working dir AND MD2PDF_CACHE. The cache path is what actually reaches
    the shell: out/err/script paths inside it get interpolated into
    os.execute command lines, where POSIX sh expands $ inside double quotes
    (the old bug -- fixed by q_path/shq single-quote escaping) and the
    preprocessor's `>nul` leaked a stray file (fixed: NULL_DEV). Compiles
    PDF + whiteboard HTML; requires exit 0 and the outputs to exist."""
    d = root / "work $dir space"
    d.mkdir(parents=True, exist_ok=True)
    hostile_cache = d / "cache $space"
    md = write(d / "note.md", '''# Check 6

```python
print("HOSTILE_OK")
open("c6_marker.txt", "w").write("OK")
```
''')
    out = d / "out"
    env_extra = {"MD2PDF_CACHE": str(hostile_cache)}
    args = () if have_tex() else ("--no-render",)
    r = compile_doc(md, out, env_extra=env_extra, extra_args=args)
    ok = r.returncode == 0
    if have_tex():
        ok = ok and (out / "note.pdf").exists()
    else:
        ok = ok and (out / "note.tex").exists()
    report("check6 hostile path ($ + spaces), PDF", ok,
           "" if ok else f"rc={r.returncode} err={snip(r.stderr)}")

    wb_md = write(d / "board.md", '''```yaml
page-layout: whiteboard_html
```

# Check 6 board

```python
print("HOSTILE_HTML_OK")
```
''')
    if have_html_tools():
        r2 = compile_doc(wb_md, out, env_extra=env_extra)
        ok2 = r2.returncode == 0 and (out / "board.html").exists()
        report("check6 hostile path, whiteboard HTML", ok2,
               "" if ok2 else f"rc={r2.returncode} err={r2.stderr[-400:]}")
    else:
        skip("check6 hostile path, whiteboard HTML", "texlua/xelatex missing")


# ---------------------------------------------------------------------------
# Check 7 -- file:/// URLs, localhost, backslash image paths, html-fence CSS
# ---------------------------------------------------------------------------
def check7(root: Path):
    """Workflow check 7 / report 4.3+5.1+5.2+5.4: every file-URL shape that
    used to lose its root slash (or crash XeLaTeX on the raw URL):
      ![a](file:///<abs>)         -> native path (drive-aware on Windows)
      ![b](file://localhost/...)  -> localhost host stripped, root preserved
      ![c](sub\fig.png)           -> Windows-authored backslash path
                                     (candidate sequence: literal wins on
                                     Windows, slashed variant on POSIX)
      html fence <link href=file:///...css> -> resolve_local_ref (4.3) must
                                     inline it with no "[html] Missing local
                                     asset" warning.
    NOTE: image_fix's src rewrite only sticks if the filter RETURNS the
    element -- pandoc 3.11 mutation semantics discovered during patching;
    the old `el.src = ...; return nil` was dead code even in the root copy."""
    d = root / "check7"
    d.mkdir(parents=True, exist_ok=True)
    (d / "fig.png").write_bytes(PNG_1X1)
    (d / "sub").mkdir(exist_ok=True)
    (d / "sub" / "fig.png").write_bytes(PNG_1X1)
    (d / "panel.css").write_text("body { color: black; }\n", encoding="utf-8")
    abs_url = "file:///" + str((d / "fig.png").as_posix())
    md = write(d / "note.md", f'''# Check 7

![a]({abs_url})

![b](file://localhost/{(d / "fig.png").as_posix()})

![c](sub\\fig.png)
''')
    out = d / "out"
    args = () if have_tex() else ("--no-render",)
    r = compile_doc(md, out, extra_args=args)
    err = r.stderr or ""
    ok = r.returncode == 0 and "dropped image" not in err
    report("check7 file:/// + localhost + backslash images", ok,
           "" if ok else f"rc={r.returncode} err={err[-400:]}")

    wb_md = write(d / "board.md", f'''```yaml
page-layout: whiteboard_html
```

# Check 7 board

```html
<link rel="stylesheet" href="{abs_url.replace("fig.png", "panel.css")}">
<div style="color:red">panel</div>
```
''')
    if have_html_tools():
        r2 = compile_doc(wb_md, out)
        err2 = r2.stderr or ""
        ok2 = r2.returncode == 0 and "Missing local asset" not in err2 and (out / "board.html").exists()
        report("check7 html-fence file:/// CSS asset", ok2,
               "" if ok2 else f"rc={r2.returncode} err={err2[-400:]}")
    else:
        skip("check7 html-fence file:/// CSS asset", "texlua/xelatex missing")


# ---------------------------------------------------------------------------
# Check 8 -- whiteboard HTML contains <svg and no stray "nul" file
# ---------------------------------------------------------------------------
def check8(root: Path):
    """Workflow check 8 / report 9.1: whiteboard_html doc with a TikZ fence.
    Asserts the preprocessor's XeLaTeX+dvisvgm pipeline actually embedded
    <svg> into the HTML, and that no stray `nul` file appeared -- on POSIX
    the old `>nul 2>&1` created a regular file named "nul" in the cwd
    instead of hitting the null device. (On Windows "nul" is a reserved
    device name: .exists() is always true there and the leak could only ever
    happen on POSIX, so the stray-file assertion is Windows-gated off.)"""
    if not have_html_tools() or not HAVE["dvisvgm"]:
        skip("check8 whiteboard SVG + no stray nul", "texlua/xelatex/dvisvgm missing")
        return
    d = root / "check8"
    md = write(d / "note.md", '''```yaml
page-layout: whiteboard_html
```

# Check 8

```latex
\\begin{tikzpicture}
  \\draw[red, thick] (0,0) circle (1);
\\end{tikzpicture}
```
''')
    out = d / "out"
    r = compile_doc(md, out)
    html = (out / "note.html")
    html_text = html.read_text(encoding="utf-8", errors="replace") if html.exists() else ""
    if platform.system() == "Windows":
        # "nul" is a reserved device name on Windows (.exists() is always true and the
        # pre-fix `>nul` leak could only ever create a stray file on POSIX).
        stray_nul = False
    else:
        stray_nul = (d / "nul").exists() or (out / "nul").exists() or Path("nul").exists()
    ok = r.returncode == 0 and "<svg" in html_text and not stray_nul
    report("check8 whiteboard <svg> + no stray nul", ok,
           "" if ok else f"rc={r.returncode} svg={'<svg' in html_text} stray_nul={stray_nul} err={snip(r.stderr)}")


# ---------------------------------------------------------------------------
# Check 9 -- C/C++ fences with MD2PDF_CACHE unset (fallback must not pollute)
# ---------------------------------------------------------------------------
def check9(root: Path):
    """Workflow check 9 / report 4.7: C and C++ fences with MD2PDF_CACHE
    UNSET. The filters must fall back to TEMP/TMPDIR (Windows) or
    XDG_CACHE_HOME -> HOME/.cache -> TMPDIR -> /tmp (POSIX) -- and critically
    the notes folder must stay clean (no ./md2pdf_cache pollution). Markers
    written by the compiled binaries prove execution; the tex must contain
    the output blocks (the highlighter escapes underscores, so the C\\_OK
    form is accepted alongside C_OK)."""
    if not (HAVE["gcc"] and HAVE["g++"]):
        skip("check9 C/C++ with unset MD2PDF_CACHE", "gcc/g++ missing")
        return
    d = root / "check9"
    md = write(d / "note.md", '''# Check 9

```c
#include <stdio.h>
int main(void) {
    printf("C_OK\\n");
    FILE *f = fopen("c_marker.txt", "w");
    if (f) { fputs("done", f); fclose(f); }
    return 0;
}
```

```cpp
#include <iostream>
#include <fstream>
int main() {
    std::cout << "CPP_OK" << std::endl;
    std::ofstream f("cpp_marker.txt");
    f << "done";
    return 0;
}
```
''')
    out = d / "out"
    r = compile_doc(md, out, env_extra={"MD2PDF_CACHE": None}, extra_args=("--no-render",))
    tex = (out / "note.tex").read_text(encoding="utf-8", errors="replace") if (out / "note.tex").exists() else ""
    # Highlighted output escapes underscores (C\_OK); accept both forms.
    c_ok = ("C_OK" in tex) or ("C\\_OK" in tex)
    cpp_ok = ("CPP_OK" in tex) or ("CPP\\_OK" in tex)
    ok = (r.returncode == 0 and c_ok and cpp_ok
          and (d / "c_marker.txt").exists() and (d / "cpp_marker.txt").exists()
          and not (d / "md2pdf_cache").exists())
    report("check9 C/C++ with unset MD2PDF_CACHE", ok,
           "" if ok else f"rc={r.returncode} c_ok={c_ok} cpp_ok={cpp_ok} markers={(d / 'c_marker.txt').exists(), (d / 'cpp_marker.txt').exists()} polluted={(d / 'md2pdf_cache').exists()} err={snip(r.stderr)}")


# ---------------------------------------------------------------------------
# Regression documents (workflow step 2, tail)
# ---------------------------------------------------------------------------
def run_regressions(out_dir: Path):
    """Workflow step 2 tail: the existing regression documents, compiled with
    MD2PDF_CONFIRM_EXEC=0 (compile.py's default) so executable fences actually
    run instead of being declined at the trust prompt. Full PDF/HTML render
    when TeX exists; --no-render (fences still execute inside pandoc) when
    it does not."""
    for name in ("compiled-fence-test.md", "filter-feature-regression.md"):
        doc = DOCS / name
        if not doc.exists():
            skip(f"regression {name}", f"not found at {doc}")
            continue
        args = () if have_tex() else ("--no-render",)
        r = compile_doc(doc, out_dir / name.replace(".md", ""), extra_args=args, timeout=1800)
        ok = r.returncode == 0
        report(f"regression {name}" + ("" if have_tex() else " (tex-only)"), ok,
               "" if ok else f"rc={r.returncode} err={snip(r.stderr)}")


def main():
    ap = argparse.ArgumentParser(description="OS-independence verification suite (test-os-independence pipeline).")
    ap.add_argument("--out-dir", required=True,
                    help="directory for generated artifacts AND test documents "
                         "(one shared tree: compile.py's cwd = the doc dir, and "
                         "the CI sandbox extracts this tree from its volume)")
    ap.add_argument("--repo-root", default=None,
                    help="repo root for the checkS containment probe "
                         "(default: the root this script lives in; /repo in CI)")
    ap.add_argument("--work-dir", default=None,
                    help="optional separate directory for test documents; "
                         "default: same as --out-dir")
    ap.add_argument("--sandbox", action="store_true",
                    help="enable the checkS containment self-test (CI sandbox only)")
    ap.add_argument("--skip-pdf-if-no-tex", action="store_true",
                    help="downgrade PDF/HTML assertions to skips when TeX tools are missing")
    ap.add_argument("--skip-regression", action="store_true", help="skip the regression documents")
    ap.add_argument("--only", default=None, help="comma-separated check names (e.g. check1,check5)")
    args = ap.parse_args()

    # Sandbox globals for checkS (set before any check runs).
    global SANDBOX_MODE, SANDBOX_REPO_ROOT
    SANDBOX_MODE = bool(args.sandbox)
    if args.repo_root:
        SANDBOX_REPO_ROOT = Path(args.repo_root).resolve()

    # Documents live under --work-dir when given, else under --out-dir (the CI
    # sandbox passes only --out-dir /out: a writable named volume where docs,
    # compile cwd, and artifacts share one tree for clean volume extraction).
    root = Path(args.work_dir or args.out_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    print(f"platform={platform.system()} {platform.release()} pandoc={HAVE['pandoc']} "
          f"tex={HAVE['xelatex']} texlua={HAVE['texlua']} dvisvgm={HAVE['dvisvgm']} "
          f"gcc={HAVE['gcc']} gpp={HAVE['g++']} javac={HAVE['javac']} java={HAVE['java']}", flush=True)

    checks = [
        # checkS FIRST: containment is proven before any untrusted fence code
        # runs inside the sandbox (skips cleanly outside --sandbox mode).
        ("checkS", checkS),
        ("check1", check1), ("check2", check2), ("check3", check3), ("check4", check4),
        ("check5", check5), ("check6", check6), ("check7", check7), ("check8", check8),
        ("check9", check9),
    ]
    wanted = set(args.only.split(",")) if args.only else None
    for name, fn in checks:
        if wanted and name not in wanted:
            continue
        try:
            fn(root)
        except subprocess.TimeoutExpired:
            report(name, False, "compile timed out")
        except Exception as e:                                    # noqa: BLE001
            report(name, False, f"exception: {e}")

    if not args.skip_regression:
        run_regressions(root)

    print(f"\n==== {PASSES} passed, {len(FAILURES)} failed, {SKIPS} skipped ====", flush=True)
    if FAILURES:
        print("FAILED checks: " + ", ".join(FAILURES), flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
