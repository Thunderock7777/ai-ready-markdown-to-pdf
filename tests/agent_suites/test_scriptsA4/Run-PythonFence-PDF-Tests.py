from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## PYTHON FENCE LOOPHOLE TESTS (A4 PDF ONLY)")

PIC_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)

# aliases + env override
pdf_case("PY_alias_py", "§11.2b python aliases", '```py trusted=true\nprint("ALIAS_PY")\n```', "py alias")
pdf_case("PY_alias_python3", "§11.2b python aliases", '```python3 trusted=true\nprint("ALIAS_PYTHON3")\n```', "python3 alias")
pdf_case("PY_alias_py3", "§11.2b python aliases", '```py3 trusted=true\nprint("ALIAS_PY3")\n```', "py3 alias")
pdf_case("PY_env_override", "§11.2b PYTHON env", '```python trusted=true\nimport sys\nprint("PY_ENV", sys.executable)\n```', "PYTHON set to the working interpreter running this harness", env_extra={"PYTHON": sys.executable}, pdf_checks=["PY_ENV"])

# render flags
pdf_case("PY_output_false", "§11.2c output=false", '```python trusted=true output=false\nprint("HIDDEN_OUTPUT_MARKER")\n```', "output=false hides OUTPUT", pdf_checks=["HIDDEN_OUTPUT_MARKER"], pdf_not_checks=["OUTPUT:"])
pdf_case("PY_show_false", "§11.2c show=false", '```python trusted=true show=false\nprint("SHOWOFF_MARKER")\n```', "show=false hides source")
pdf_case("PY_error_false", "§11.2c error=false", '```python trusted=true error=false\nraise ValueError("PY_ERR_FALSE")\n```', "error=false hides error block but stderr still echoed to console")
pdf_case("PY_maxlines", "§11.2c maxlines", '```python trusted=true maxlines=2\nfor i in range(5): print("L", i)\n```', "maxlines=2 with ... (N more lines)", pdf_checks=["L 0", "L 1", r"\.\.\. \(3 more lines\)"], pdf_not_checks=["L 4"])
pdf_case("PY_unicode_output", "§11.5c UTF-8 reconfigure", '```python trusted=true\nprint("α β ≤ ∞")\n```', "UTF-8 stdout")
pdf_case("PY_crlf_output", "§11.5c crlf_to_lf", '```python trusted=true\nprint("A\\r\\nB")\n```', "CRLF output normalized")

# exit / error semantics
pdf_case("PY_systemexit0", "§11.5c SystemExit re-raised", '```python trusted=true\nprint("BEFORE_EXIT")\nraise SystemExit(0)\n```', "SystemExit(0) no traceback, output preserved")
pdf_case("PY_systemexit_msg", "§11.5c SystemExit string", '```python trusted=true\nraise SystemExit("SYS_EXIT_MSG")\n```', "SystemExit('msg') error path")
pdf_case("PY_empty_stdin", "§11.5c empty stdin", '```python trusted=true\nx = input()\nprint(x)\n```', "empty stdin -> EOFError error block")
pdf_case("PY_error_30_lines", "§11.2c ERR_LINES=30", """```python trusted=true
import sys
for i in range(35):
    print("E" + str(i), file=sys.stderr)
raise ValueError("END_ERR")
```
""", "last 30 error lines + actual '... (9 earlier lines omitted)' marker", pdf_checks=[r"\(\d+ earlier lines omitted\)", "E9", "E34", "END_ERR"], report_extras=["workflow.md says 'more lines'; source last_lines() emits 'earlier lines omitted'."])

# timeout
pdf_case("PY_timeout_real", "§11.2c timeout / MD2PDF_TIMEOUT", '```python trusted=true\nimport time\ntime.sleep(3)\nprint("NO_TIMEOUT_OUTPUT")\n```', "MD2PDF_TIMEOUT=1 with no per-block override -> timeout", env_extra={"MD2PDF_TIMEOUT": "1"}, pdf_checks=[r"Python took too long \(stopped after 1s\)"], pdf_not_checks=["NO_TIMEOUT_OUTPUT"])
pdf_case("PY_timeout_zero", "§11.2c timeout=0", '```python trusted=true timeout=0\nimport time\ntime.sleep(2)\nprint("TIMEOUT0_OK")\n```', "timeout=0 disables env timeout", env_extra={"MD2PDF_TIMEOUT": "1"})

# figures
pdf_case("PY_savefig_svg_fallback", "§11.5c _FIG_EXT svg->png", """```python trusted=true
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([1,2],[2,1])
fig.savefig('user_fig.svg')
print('SVG_SAVED')
```
""", "svg user file + extra PNG captured for PDF")
pdf_case("PY_empty_figure_no_capture", "§11.5c _has_content", """```python trusted=true
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig = plt.figure()
plt.show()
print('EMPTY_FIGURE')
```
""", "empty figure not captured")
pdf_case("PY_img_fallback", "§11.2c img fallback", """```python trusted=true img=fallback_img.png
import base64
open('fallback_img.png','wb').write(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/dX8AAAAASUVORK5CYII='))
print('IMG_WRITTEN')
```
""", "code writes img file; render uses img fallback")
pdf_case("PY_width_caption", "§11.2c width/caption", """```python trusted=true width=50% caption=Captioned\\ figure
import matplotlib.pyplot as plt
plt.plot([1,2],[2,1])
plt.show()
```
""", "image width/caption")

# consent/cache (core)
pdf_case("PY_trusted_no_prompt", "§11.2c E4 trusted=true", '```python trusted=true\nprint("TRUSTED_OK")\n```', "trusted skips normal prompt")
pdf_case("PY_run_new_prompt", "§11.2c run=new", '```python trusted=true run=new\nprint("RUN_NEW")\n```', "run=new forces fresh prompt; feed y", feed_yes=True)
pdf_case("PY_cache_false_prompt", "§11.2c cache=false", '```python trusted=true cache=false\nprint("CACHE_FALSE")\n```', "cache=false forces fresh prompt; feed y", feed_yes=True)

pdf_case("PY_show_false_output_true", "§11.2c show=false + output=true", '```python trusted=true show=false output=true\nprint("OUTPUT_ONLY")\n```', "source hidden, output forced", pdf_checks=["OUTPUT:", "OUTPUT_ONLY"], pdf_not_checks=["print"])
pdf_case("PY_figures_false", "§11.2c figures=false", """```python trusted=true figures=false
import matplotlib.pyplot as plt
plt.plot([1,2],[2,1])
plt.show()
print("NO_FIG")
```
""", "figures=false suppresses captured image", pdf_checks=["NO_FIG"])
pdf_case("PY_img_valid_asset", "§11.2c img fallback with valid local PNG", """```python trusted=true img=local.png
print("IMG_ASSET")
```
""", "valid PNG asset supplied by harness; img fallback path", assets={"local.png": PIC_BYTES}, pdf_checks=["IMG_ASSET"], report_extras=["Separate retest Run-Flagged-Retests.py showed a `\\pandocbounded` LaTeX error on img fallback; this case keeps the fixture isolated."])
pdf_case("PY_run_new_yes", "§11.2c run=new forced consent accepted", '```python trusted=true run=new\nprint("RUN_NEW_YES")\n```', "forced fresh prompt accepted", feed_yes=True, pdf_checks=["RUN_NEW_YES"], log_checks=[r"fresh run requested"])
pdf_case("PY_cache_false_yes", "§11.2c cache=false forced consent accepted", '```python trusted=true cache=false\nprint("CACHE_FALSE_YES")\n```', "forced fresh prompt accepted", feed_yes=True, pdf_checks=["CACHE_FALSE_YES"], log_checks=[r"fresh run requested"])

# sequence tests: deps, side effects, pycache, cache hit
def run_twice(name, body, files=None, mutate_between=None, env_extra=None, expect_cache_hit=None, expected_text=None):
    d = ROOT / ("pdfpy_" + name)
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    if files:
        for fn, txt in files.items(): write_utf8(d / fn, txt)
    inp = d / (name + ".md")
    write_utf8(inp, body)
    logs = []
    for i in range(2):
        if mutate_between and i == 1:
            mutate_between(d)
        env = os.environ.copy()
        if env_extra: env.update(env_extra)
        p = subprocess.run(["cmd", "/c", str(REPO / "compile.bat"), str(inp)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=env)
        logs.append(p.stdout or "")
    pdf = d / (name + ".pdf")
    pt = d / (name + ".txt")
    if pdf.exists():
        subprocess.run(["pdftotext", str(pdf), str(pt)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    text = pt.read_text(encoding="utf-8", errors="replace") if pt.exists() else ""
    cache_hit = "cache hit" in logs[1].lower()
    ok = pdf.exists()
    if expect_cache_hit is not None:
        ok = ok and (cache_hit == expect_cache_hit)
    if expected_text:
        ok = ok and (expected_text in text)
    env_line = "\n**Environment:**\n" + env_note(env_extra, forced=["MD2PDF_CACHE", "MD2PDF_CONFIRM_PYTHON"])
    append(f"""## PDF TEST PYSEQ_{name} — {'PASS' if ok else 'FAIL'}

**Node:** §11.5c deps / side effects / cache
**Command:** compile.bat run twice on `{inp}`{env_line}
**Second-run cache hit:** {cache_hit} (expected: {expect_cache_hit})
**Expected PDF text:** `{expected_text}`
**PDF text excerpt:**
```
{text[:1500]}
```
**Second-run log tail:**
```
{chr(10).join(logs[1].splitlines()[-25:])}
```
""")
    print(f"{'PASS' if ok else 'FAIL'} PYSEQ_{name} cache_hit={cache_hit}")
    return d, text, logs

run_twice("cache_hit", '```python trusted=true\nprint("PY_CACHE_HIT")\n```\n', expect_cache_hit=True, expected_text="PY_CACHE_HIT")

run_twice("auto_deps", """```python trusted=true
print(open('data.txt', encoding='utf-8').read())
```
""", files={"data.txt":"FIRST\n"}, mutate_between=lambda d: write_utf8(d/"data.txt","SECOND\n"), expect_cache_hit=False, expected_text="SECOND")

run_twice("explicit_deps", """```python trusted=true deps=data.txt
print(open('data.txt', encoding='utf-8').read())
```
""", files={"data.txt":"FIRST\n"}, mutate_between=lambda d: write_utf8(d/"data.txt","SECOND\n"), expect_cache_hit=False, expected_text="SECOND")

def del_sidefx(d):
    p = d / "side_effect.txt"
    if p.exists(): p.unlink()

run_twice("side_effect_restore", """```python trusted=true
open('side_effect.txt','w',encoding='utf-8').write('RESTORED')
print('WROTE_SIDEFX')
```
""", mutate_between=del_sidefx, expect_cache_hit=True, expected_text="WROTE_SIDEFX")

def make_helper(d):
    write_utf8(d/"helper_mod.py", "VALUE = 'LOCAL_IMPORT'\n")

dpy, txt, logs = run_twice("local_import_no_pycache", """```python trusted=true
import helper_mod
print(helper_mod.VALUE)
```
""", mutate_between=make_helper, expect_cache_hit=False, expected_text="LOCAL_IMPORT")
pycache = (dpy / "__pycache__").exists()
append(f"""## PDF TEST PYSEQ_local_import_pycache — {'FAIL' if pycache else 'PASS'}

**Node:** §11.5c sys.dont_write_bytecode
**__pycache__ exists:** {pycache}
**Observation:** no __pycache__ expected in notes folder.
""")
print("PYSEQ_local_import_pycache", "FAIL" if pycache else "PASS")

print("python fence tests done.")
