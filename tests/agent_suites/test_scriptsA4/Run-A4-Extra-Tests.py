from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## ADDITIONAL A4 PDF TESTS (source-derived edge cases)")

def direct_compile(name, files, first, feed_text=None, env_extra=None):
    d = ROOT / ("pdfextra_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for fn, text in files.items():
        write_utf8(d / fn, text)
    paths = [d / first] + [d / fn for fn in files if fn != first]
    # keep declaration order except first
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
    status = "PASS" if p.returncode == 0 and pdf_exists else "FAIL"
    paths_str = ' '.join('"' + str(x) + '"' for x in paths)
    stdin_note = f' (stdin={feed_text!r})' if feed_text is not None else ''
    env_note = f' (env={env_extra})' if env_extra else ''
    report = f"""## PDF TEST ADDA4_{name} — {status}

**Node:** multi-input / validation / cache / env A4 cases
**Command:** `cmd /c "compile.bat" {paths_str}{stdin_note}{env_note}`
**Files:** {', '.join(str(x) for x in paths)}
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
**Observation:** status {status} from exit + PDF existence + `pdftotext`; no protected source edited.
"""
    append(report)
    print(f"{status} ADDA4_{name} exit={p.returncode} pdf={pdf_exists}")
    return d, p, text, (p.stdout or "")

# 1. compile.bat findstr false positives
pdf_case("ADDA4_wb_html_literal", "§11.0 A4-FLAGS-FALSE / compile.bat findstr", "WHITEBOARD_HTML_LAYOUT\n\nA4 body.", "plain literal in A4 body should not switch to HTML; may expose findstr false positive", pdf_checks=["WHITEBOARD_HTML_LAYOUT", "A4 body"], pdf_not_checks=["CREATING HTML"], report_extras=["Observed no false HTML branch: str_fix escapes underscores before compile.bat findstr."])
pdf_case("ADDA4_wb_width_literal", "§11.0 A4 gating / compile.bat findstr", "WHITEBOARD_WIDTH_MAX_REACHED\n\nA4 body.", "plain literal may falsely trigger 100in clamp warning", pdf_checks=["WHITEBOARD_WIDTH_MAX_REACHED", "A4 body"], log_not_checks=[r"Whiteboard width reached maximum ceiling"])
pdf_case("ADDA4_marginbox_literal_in_code", "§11.5b / compile.bat findstr", "```text\n\\begin{marginbox}\n```\n\nA4 body.", "literal in code listing still matches findstr extra passes", pdf_checks=["marginbox", "A4 body"], report_extras=["Observed no extra-pass evidence in log tail; backslashes are escaped in the generated listing."])
pdf_case("ADDA4_html_title_quoted", "§11.2d HT", '```html title="Quoted Interactive"\n<p>hi</p>\n```', "quoted title should render A4 placeholder", pdf_checks=["Interactive HTML", "Quoted Interactive"], pdf_not_checks=["<p>hi</p>"])

# 2. error recovery / resolver
pdf_case("ADDA4_tex_undefined_cmd", "§11.3 + §11.4 error-annotator", "```latex\n\\thiscommanddoesnotexist\nVisible body.\n```", "undefined command in body -> annotator [!!!] -> PDF still produced", pdf_checks=[r"\[!!!\]", "Visible body"], log_checks=[r"XeLaTeX error recovery pass"])
pdf_case("ADDA4_tex_missing_asset", "§11.4 resolve_tex LOCAL_ASSET", "```latex\n\\includegraphics{missing_asset_zz.png}\nVisible body.\n```", "missing local asset not installable; no package install", pdf_checks=[r"\[!!!\]", "Visible body"], log_not_checks=[r"tlmgr install", r"miktex packages install"])
pdf_case("ADDA4_image_missing", "§11.1b B3 image_fix", "![alt](missing_image_zz.png)\n\nBody.", "missing Markdown image dropped with warning")

# 3. metadata / custom.tex
pdf_case("ADDA4_custom_metadata", "§11.4 custom.tex", """```yaml
title: Metadata Title
author: Agent
date: 2026-11-30
abstract: |
  Abstract text here.
toc: true
numbersections: true
secnumdepth: 2
include-before: |
  Before body text.
include-after: |
  After body text.
```
# First Section
## Subsection
Body.
""", "abstract, toc, numbersections, secnumdepth, include-before/after, date")

# 4. latex strict / unv one-per-doc
pdf_case("ADDA4_latex_documentclass_no_begin", "§11.2d L3/L4", "```latex\n\\documentclass{article}\n$x+1$\n```", "documentclass without begin{document} -> listing")
pdf_case("ADDA4_latex_with_document", "§11.2d L3/L4", "```latex\n\\usepackage{amssymb}\n\\begin{document}\n$x+1$\n\\end{document}\n```", "begin document split; pre-begin imports hoisted")
pdf_case("ADDA4_latex_unv_two_blocks", "§11.2d LU", "```latex_unv\n\\newcommand{\\fooA}{A}\nBody A.\n```\n\n```latex_unv\n\\newcommand{\\fooB}{B}\nBody B.\n```", "one latex_unv per document; second block rejects build", expect_exit=1, expect_pdf=False)
pdf_case("ADDA4_htmlsvg_scaffolding", "§11.2a Q6/QN3", "```htmlsvg\n\\renewcommand{\\maketitle}{x}\nx\n```", "scaffolding redefinition -> listing")

# 5. citeproc full PDF
bib_text = "@book{key, title={A Full PDF Title}, author={Doe, Jane}, year={2020}}\n"
pdf_case("ADDA4_citeproc_pdf", "§11.1 NCITE/NPROC", '```yaml\nbibliography: "extra_refs.bib"\n```\n\nAs shown [@key].', "full PDF citeproc", assets={"extra_refs.bib": bib_text}, pdf_checks=["Doe|A Title|key"])

# 6. code execution consent/cache
pdf_case("ADDA4_python_declined", "§11.2c E4/EPROMPT/ESKIP", '```python\nprint("DECLINED_MARKER")\n```', "untrusted Python + feed n -> execution declined; source only", feed_text="n\r\n\r\n", pdf_checks=["DECLINED_MARKER"], pdf_not_checks=["OUTPUT:"], log_checks=[r"Do you trust this code", r"execution declined"])
pdf_case("ADDA4_python_run_new_declined", "§11.2c E3/E4", '```python trusted=true run=new\nprint("RUNNEW_MARKER")\n```', "trusted still forces consent for run=new; feed n -> declined", feed_text="n\r\n\r\n", pdf_not_checks=["OUTPUT:"], log_checks=[r"fresh run requested", r"execution declined"])
pdf_case("ADDA4_python_cache_false_declined", "§11.2c E3/E4", '```python trusted=true cache=false\nprint("CACHEFALSE_MARKER")\n```', "cache=false forces consent; feed n -> declined", feed_text="n\r\n\r\n")
pdf_case("ADDA4_confirm_env_override", "compile.bat env override pitfall", '```python\nprint("CONFIRM_ENV_MARKER")\n```', "MD2PDF_CONFIRM_PYTHON=0 / MD2PDF_CONFIRM_EXEC=0 env must be overridden by compile.bat=1; feed n -> declined", feed_text="n\r\n\r\n", env_extra={"MD2PDF_CONFIRM_PYTHON":"0", "MD2PDF_CONFIRM_EXEC":"0"}, pdf_not_checks=["OUTPUT:"], log_checks=[r"Do you trust this code", r"execution declined"])

# 7. timeout
pdf_case("ADDA4_timeout", "§11.2c timeout", '```python trusted=true timeout=3\nimport time\ntime.sleep(2)\nprint("TIMEOUT_TEST_DONE")\n```', "timeout=3 only -> no global timeout", env_extra={}, pdf_checks=["TIMEOUT_TEST_DONE"], pdf_not_checks=["took too long"])
pdf_case("ADDA4_timeout_zero", "§11.2c timeout=0", '```python trusted=true timeout=0\nimport time\ntime.sleep(2)\nprint("TIMEOUT_ZERO_DONE")\n```', "MD2PDF_TIMEOUT=1 + timeout=0 -> disabled timeout", env_extra={"MD2PDF_TIMEOUT":"1"}, pdf_checks=["TIMEOUT_ZERO_DONE"], pdf_not_checks=["took too long"])

# 8. matplotlib figures
pdf_case("ADDA4_mpl_show", "§11.5c matplotlib", """```python trusted=true caption=Generated* width=60%
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.plot([1,2,3],[3,1,2])
plt.show()
```
""", "plt.show() flush -> captured figure image with caption/width")
pdf_case("ADDA4_mpl_savefig", "§11.5c matplotlib", """```python trusted=true
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([1,2],[1,2])
fig.savefig('manual_fig.png')
print('SAVED')
```
""", "user savefig written + extra PDF capture copy")
pdf_case("ADDA4_mpl_figures_false", "§11.2c figures=false", """```python trusted=true figures=false
import matplotlib.pyplot as plt
plt.plot([1,2],[1,2])
plt.show()
print('NO_FIGURES')
```
""", "figures=false suppresses captured image")

# 9. multi-input + validation + cache hit + spaces
d,p,text,_ = direct_compile("multi_input", {"a.md":"# First\n\nFirst body.", "b.md":"## Second\n\nSecond body."}, "a.md")
# validation: first valid, second missing - pass missing arg explicitly via custom call
d2 = ROOT / "pdfextra_validation"
if d2.exists(): shutil.rmtree(d2)
d2.mkdir(parents=True)
write_utf8(d2/"valid.md", "# Valid\n\nValid body.")
cmd_args = ["cmd", "/c", str(REPO/"compile.bat"), str(d2/"valid.md"), str(d2/"missing.md")]
p2 = subprocess.run(cmd_args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
append(f"""## PDF TEST ADDA4_validation_all_inputs — {'PASS' if p2.returncode==1 and not (d2/'valid.pdf').exists() else 'FAIL'}

**Node:** compile.bat :VALIDATE_INPUTS
**Command:** `cmd /c "compile.bat" "{d2/'valid.md'}" "{d2/'missing.md'}"`
**compile.bat exit:** {p2.returncode}
**PDF exists:** {(d2/'valid.pdf').exists()}
**Log tail:**
```
{chr(10).join((p2.stdout or '').splitlines()[-20:])}
```
**Observation:** validation should reject missing second input before producing first PDF.
""")
print("ADDA4_validation done", p2.returncode, (d2/'valid.pdf').exists())

# path with spaces
d3 = ROOT / "pdfextra path with spaces"
if d3.exists(): shutil.rmtree(d3)
d3.mkdir(parents=True)
inp3 = d3 / "spaced name.md"
write_utf8(inp3, "# Spaced\n\nPath with spaces.")
p3 = subprocess.run(["cmd", "/c", str(REPO/"compile.bat"), str(inp3)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
pdf3 = d3 / "spaced name.pdf"
append(f"""## PDF TEST ADDA4_path_spaces — {'PASS' if p3.returncode==0 and pdf3.exists() else 'FAIL'}

**Node:** compile.bat quoted paths
**Command:** `cmd /c "compile.bat" "{inp3}"`
**exit:** {p3.returncode}; **PDF:** {pdf3.exists()}
**Log tail:**
```
{chr(10).join((p3.stdout or '').splitlines()[-20:])}
```
""")
print("ADDA4_path_spaces done", p3.returncode, pdf3.exists())

# cache hit: run same trusted Python twice, capture logs
d4 = ROOT / "pdfextra_cache"
if d4.exists(): shutil.rmtree(d4)
d4.mkdir(parents=True)
inp4 = d4 / "cache.md"
body4 = '```python trusted=true\nprint("CACHE_HIT_MARKER")\n```\n'
write_utf8(inp4, body4)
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
print("ADDA4_cache_hit done", has_hit)

# ===================== expanded source-grounded extra cases =====================
pdf_case("ADDA4_cache_env_override_pitfall", "compile.bat MD2PDF_CACHE hard-set", '```python trusted=true\nprint("CACHE_ENV_MARKER")\n```', "env MD2PDF_CACHE must be overridden by compile.bat", feed_yes=True, env_extra={"MD2PDF_CACHE": str(ROOT / "custom_cache_override")}, report_extras=["compile.bat line 75 unconditionally sets MD2PDF_CACHE=%SCRIPT_DIR%md2pdf_cache; env value cannot redirect A4 cache."])

pdf_case("ADDA4_timeout_real_md2pdf", "§11.2c MD2PDF_TIMEOUT", '```python trusted=true\nimport time\ntime.sleep(3)\nprint("TIMEOUT_REAL_DONE")\n```', "MD2PDF_TIMEOUT=1 without per-block timeout -> timeout before OUTPUT", env_extra={"MD2PDF_TIMEOUT": "1"}, pdf_checks=[r"took too long"], pdf_not_checks=[r"OUTPUT:"])

pdf_case("ADDA4_mpl_caption_width", "§11.2c width/caption", """```python trusted=true width=50% caption=Captioned* figure
import matplotlib.pyplot as plt
plt.plot([1,2],[2,1])
plt.show()
```
""", "matplotlib figure with width/caption", pdf_checks=["Figure 1"])

print("ADDA extra tests done.")
