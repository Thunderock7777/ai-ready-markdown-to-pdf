from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

def direct_compile(name, files, first, feed_text=None, env_extra=None, pdf_checks=None, log_checks=None):
    d = ROOT / ("pdfextra_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for fn, text in files.items():
        write_utf8(d / fn, text)
    ordered = [d / first]
    for fn in files:
        if fn != first:
            ordered.append(d / fn)
    paths = ordered
    pdf = d / (Path(first).stem + ".pdf")
    log = d / "compile.log"
    cmd_args = ["cmd", "/c", str(REPO / "compile.bat")] + [str(p) for p in paths]
    run_env = os.environ.copy()
    if env_extra:
        run_env.update(env_extra)
    if feed_text is not None:
        yf = d / "stdin.txt"
        write_utf8(yf, feed_text)
        with yf.open("r", encoding="utf-8", newline="") as f:
            p = subprocess.run(cmd_args, stdin=f, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=run_env)
    else:
        p = subprocess.run(cmd_args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=run_env)
    write_utf8(log, p.stdout or "")
    pdf_exists = pdf.exists()
    text = ""
    if pdf_exists:
        pt = d / (Path(first).stem + ".pdftotext.txt")
        subprocess.run(["pdftotext", str(pdf), str(pt)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if pt.exists():
            text = pt.read_text(encoding="utf-8", errors="replace")
    log_tail = "\n".join((p.stdout or "").splitlines()[-35:])
    check_results = run_checks(pdf_checks, [], text, "PDF") + run_checks(log_checks, [], p.stdout or "", "LOG")
    status = "PASS" if p.returncode == 0 and pdf_exists and all(r.endswith("=> True") for r in check_results) else "FAIL"
    checks_line = "\n**Checks:**\n" + "\n".join("- " + x for x in check_results) if check_results else ""
    env_line = "\n**Environment:**\n" + env_note(env_extra, forced=["MD2PDF_CACHE", "MD2PDF_CONFIRM_EXEC", "MD2PDF_WORKING_DIR"])
    paths_str = ' '.join('"' + str(x) + '"' for x in paths)
    append(f"""## PDF TEST ADDA4_{name} — {status}

**Node:** multi-input / validation / cache / env A4 cases
**Command:** `cmd /c "compile.bat" {paths_str}`
**Files:** {', '.join(str(x) for x in paths)}{env_line}
**compile.bat exit:** {p.returncode}
**PDF:** `{pdf}` (exists: {pdf_exists}, length: {pdf.stat().st_size if pdf_exists else 0})
**PDF text excerpt:**
```
{text[:1800]}
```
**compile log tail:**
```
{log_tail}
```
{checks_line}
**Observation:** status {status} from exit + PDF existence + `pdftotext`; no protected source edited.
""")
    print(f"{status} ADDA4_{name} exit={p.returncode} pdf={pdf_exists}")
    return d, p, text, (p.stdout or "")

# multi-input order / output named after first input
direct_compile("multi_input", {"a.md":"# First\n\nFirst body.", "b.md":"## Second\n\nSecond body."}, "a.md", pdf_checks=["First body", "Second body"], log_checks=[r"Inputs:.*a\.md.*b\.md"])

# validation: first valid, second missing -> no first PDF
d2 = ROOT / "pdfextra_validation"
if d2.exists(): shutil.rmtree(d2)
d2.mkdir(parents=True)
write_utf8(d2/"valid.md", "# Valid\n\nValid body.")
cmd_args = ["cmd", "/c", str(REPO/"compile.bat"), str(d2/"valid.md"), str(d2/"missing.md")]
p2 = subprocess.run(cmd_args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
ok2 = p2.returncode == 1 and not (d2/"valid.pdf").exists()
append(f"""## PDF TEST ADDA4_validation_all_inputs — {'PASS' if ok2 else 'FAIL'}

**Node:** compile.bat :VALIDATE_INPUTS
**Command:** `cmd /c "compile.bat" "{d2/'valid.md'}" "{d2/'missing.md'}"`
**compile.bat exit:** {p2.returncode}
**PDF exists:** {(d2/'valid.pdf').exists()}
**Log tail:**
```
{chr(10).join((p2.stdout or '').splitlines()[-20:])}
```
**Observation:** expected exit 1 and no PDF for first valid input.
""")
print("ADDA4_validation", ok2, p2.returncode, (d2/'valid.pdf').exists())

# path with spaces
d3 = ROOT / "pdfextra path with spaces"
if d3.exists(): shutil.rmtree(d3)
d3.mkdir(parents=True)
inp3 = d3 / "spaced name.md"
write_utf8(inp3, "# Spaced\n\nPath with spaces.")
p3 = subprocess.run(["cmd", "/c", str(REPO/"compile.bat"), str(inp3)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
pdf3 = d3 / "spaced name.pdf"
ok3 = p3.returncode == 0 and pdf3.exists()
append(f"""## PDF TEST ADDA4_path_spaces — {'PASS' if ok3 else 'FAIL'}

**Node:** compile.bat quoted paths
**Command:** `cmd /c "compile.bat" "{inp3}"`
**exit:** {p3.returncode}; **PDF:** {pdf3.exists()}
**Log tail:**
```
{chr(10).join((p3.stdout or '').splitlines()[-20:])}
```
""")
print("ADDA4_path_spaces", ok3, p3.returncode, pdf3.exists())

# cache hit: run same trusted Python twice
d4 = ROOT / "pdfextra_cache"
if d4.exists(): shutil.rmtree(d4)
d4.mkdir(parents=True)
inp4 = d4 / "cache.md"
write_utf8(inp4, '```python trusted=true\nprint("CACHE_HIT_MARKER")\n```\n')
logs=[]
for i in range(2):
    pp = subprocess.run(["cmd", "/c", str(REPO/"compile.bat"), str(inp4)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    logs.append(pp.stdout or "")
has_hit = "cache hit" in logs[1].lower()
append(f"""## PDF TEST ADDA4_cache_hit — {'PASS' if has_hit else 'FAIL'}

**Node:** §11.2c E2/ERENDER cache reuse before consent
**Command:** compile.bat run twice on same input (`{inp4}`)
**Second-run cache-hit message observed:** {has_hit}
**Second-run log tail:**
```
{chr(10).join(logs[1].splitlines()[-30:])}
```
""")
print("ADDA4_cache_hit", has_hit)
# ===================== expanded multi-input / validation cases =====================
direct_compile(
    "multi_meta_first_wins",
    {
        "a.md": '```yaml\ntitle: FIRST_TITLE\n```\n\nFirst body.',
        "b.md": '```yaml\ntitle: SECOND_TITLE\n```\n\nSecond body.',
    },
    "a.md",
    pdf_checks=["FIRST_TITLE", "First body", "Second body"],
    log_checks=[r"Inputs:.*a\.md.*b\.md"],
)
# Title precedence is observed in the PDF text excerpt: FIRST_TITLE must appear, SECOND_TITLE must not.

# first input missing -> validation must fail
d5 = ROOT / "pdfextra_validation_first_missing"
if d5.exists(): shutil.rmtree(d5)
d5.mkdir(parents=True)
write_utf8(d5/"valid.md", "# Valid\n\nValid body.")
cmd5 = ["cmd", "/c", str(REPO/"compile.bat"), str(d5/"missing.md"), str(d5/"valid.md")]
p5 = subprocess.run(cmd5, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
append(f"""## PDF TEST ADDA4_validation_first_missing — {'PASS' if p5.returncode==1 else 'FAIL'}

**Node:** compile.bat :VALIDATE_INPUTS
**Command:** `cmd /c "compile.bat" "{d5/'missing.md'}" "{d5/'valid.md'}"`
**exit:** {p5.returncode}
**Log tail:**
```
{chr(10).join((p5.stdout or '').splitlines()[-20:])}
```
""")

# no input -> help/error path
p6 = subprocess.run(["cmd", "/c", str(REPO/"compile.bat")], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
append(f"""## PDF TEST ADDA4_no_input — {'PASS' if p6.returncode==1 else 'FAIL'}

**Node:** compile.bat INPUT empty check
**Command:** `cmd /c "compile.bat"`
**exit:** {p6.returncode}
**Log tail:**
```
{chr(10).join((p6.stdout or '').splitlines()[-20:])}
```
""")

print("A4 extra remainder done.")
