import re
import shlex
import shutil
import subprocess
from pathlib import Path

exec((Path(__file__).resolve().parent / "Run-WB-Tests.py").read_text(encoding="utf-8"))

TEST_MD = SCRIPTS_DIR / "auxlog_errors.md"
append("## WHITEBOARD PDF — AUX/LOG DIMENSION MEASUREMENT ERROR MODES")

BASE_BODY = ("```yaml\npage-layout: whiteboard\n```\n\n# Aux Test\n\nBody line.\n")
XELATEX_FLAGS = ["-interaction=nonstopmode", "-file-line-error", "-cnf-line=max_print_line=1000"]


def _gen_tex(d, body):
    inp = d / "job.md"
    (inp).write_text(body, encoding="utf-8", newline="\n")
    env = os.environ.copy()
    env.update({
        "MD2PDF_TEMPLATE_PATH": str(CONFIG_DIR / "custom.tex"),
        "MD2PDF_WORKING_DIR": str(d),
        "MD2PDF_CACHE": str(d / "cache"),
        "MD2PDF_CONFIRM_EXEC": "1", "MD2PDF_CONFIRM_PYTHON": "1",
        "MD2PDF_CONFIRM_C": "1", "MD2PDF_CONFIRM_CPP": "1", "MD2PDF_CONFIRM_JAVA": "1",
    })
    cmd = ["pandoc", str(inp), "-f", "markdown-yaml_metadata_block-simple_tables-raw_tex",
           "--lua-filter=" + str(CONFIG_DIR / "markdown-normalizer.lua"),
           "--lua-filter=" + str(CONFIG_DIR / "code-fence-runner.lua"),
           "--wrap=none", "--template=" + str(CONFIG_DIR / "custom.tex"),
           "-o", str(d / "job.tex")]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, env=env, text=True,
                       encoding="utf-8", errors="replace")
    return p, (d / "job.tex").read_text(encoding="utf-8", errors="replace") if (d / "job.tex").exists() else ""


def _geom(pdf):
    if not pdf.exists() or not pdf.is_file():
        return ""
    q = subprocess.run(["pdfinfo", str(pdf)], stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding="utf-8", errors="replace")
    return q.stdout or ""


def aux_case(name, aux, feature="", body=BASE_BODY, fn=None, report_extras=None):
    d = ROOT / ("wbaux_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    gen, tex = _gen_tex(d, body)
    passes, logs, geoms = [], [], []
    for i in range(1, 4):
        # XeLaTeX overwrites job.aux at \AtEndDocument; re-inject the crafted aux
        # so every pass reads the scenario under test (stale/corrupt aux).
        if aux is not None:
            (d / "job.aux").write_text(aux, encoding="utf-8", newline="\n")
        p = subprocess.run(["xelatex"] + XELATEX_FLAGS + ["job.tex"],
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, cwd=d, text=True,
                           encoding="utf-8", errors="replace")
        log_text = p.stdout or ""
        log_path = d / ("pass%d.log" % i)
        log_path.write_text(log_text, encoding="utf-8", newline="\n")
        logs.append(log_text)
        passes.append((p.returncode, log_path))
        geoms.append(_geom(d / "job.pdf"))
        if "Rerun to get" not in log_text:
            break
    errors = sorted(set(
        l.strip() for l in "\n".join(logs).splitlines()
        if re.match(r"^! ", l) or re.search(r"\.tex:\d+:", l)
        or "Illegal unit" in l or "Missing number" in l or "LaTeX Error" in l
    ))
    final_geom = geoms[-1]
    wm = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", final_geom)
    pm = re.search(r"Pages:\s+(\d+)", final_geom)
    w_pt = float(wm.group(1)) if wm else -1.0
    h_pt = float(wm.group(2)) if wm else -1.0
    pages = int(pm.group(1)) if pm else -1
    ok = bool(fn(w_pt, h_pt, pages, "\n".join(logs), errors)) if fn else True
    status = "PASS" if gen.returncode == 0 and ok else "FAIL"

    feature_line = f"\n**Feature:** {feature}" if feature else ""
    extras_line = "\n**Extra observations:**\n" + "\n".join(f"- {x}" for x in report_extras) if report_extras else ""
    report = f"""## WB AUX/LOG TEST {name} — {status}

**Node:** §13.1/§13.6 custom.tex aux read + compile.bat log rerun{feature_line}
**Aux file content:** `{aux!r}`
**Generated .tex:** `job.tex` ({len(tex)} chars); Pandoc exit {gen.returncode}
**XeLaTeX passes:** {len(passes)}; exits {[x[0] for x in passes]}
**Geometry per pass:** {[g.replace(chr(10), ' ') for g in geoms]}
**Final geometry:** width={w_pt}pt height={h_pt}pt pages={pages}
**LaTeX errors:** {errors}
**Log tails:**
```
{chr(10).join(chr(10).join(l.splitlines()[-12:]) for l in logs)}
```
{extras_line}
**Observation:** status {status} from generated .tex + XeLaTeX pass log + `pdfinfo` geometry. No protected source edited.
"""
    append(report)
    print(f"{status} {name} passes={len(passes)} w={w_pt} h={h_pt} pages={pages} errors={len(errors)}")
    return d


# ---- aux file presence / validity ----
aux_case(
    "aux_missing", None,
    "no aux on first pass -> 100in + Rerun to get dimensions right; after rerun saved height used",
    fn=lambda w, h, p, log, err: (
        "Rerun to get dimensions right" in log and abs(w - 792) < 1 and 216 <= h < 400 and p == 1 and not err),
    report_extras=["Replicates compile.bat: pass 1 at 100in writes \\wbSavedHeight, pass 2 uses it."],
)

aux_case(
    "aux_empty", "",
    "empty aux on every pass -> rerun warning each pass, capped at 3, 100in page",
    fn=lambda w, h, p, log, err: (abs(h - 7200) < 1 and log.count("Rerun to get dimensions right") >= 3 and not err))

aux_case(
    "aux_saved_100pt", r"\gdef\@abspage@last{1}" + "\n" + r"\gdef\wbSavedHeight{100pt}" + "\n",
    "saved height below 3in clamps to 3in then +1.2in => 302.4pt",
    fn=lambda w, h, p, log, err: abs(w - 792) < 1 and abs(h - 302.4) < 1 and p == 1 and not err)

aux_case(
    "aux_saved_0pt", r"\gdef\@abspage@last{1}" + "\n" + r"\gdef\wbSavedHeight{0pt}" + "\n",
    "zero saved height clamps to 3in",
    fn=lambda w, h, p, log, err: abs(h - 302.4) < 1 and not err)

aux_case(
    "aux_saved_huge", r"\gdef\@abspage@last{1}" + "\n" + r"\gdef\wbSavedHeight{20000pt}" + "\n",
    "saved height above 98in clamps to 98in then +1.2in => ~7142.4pt",
    fn=lambda w, h, p, log, err: abs(h - 7142.4) < 3 and any("Dimension too large" in x for x in err),
    report_extras=["Observed error mode: 20000pt exceeds TeX's max dimension before the 98in clamp, so 'Dimension too large' is raised even though a valid PDF is still produced."])

aux_case(
    "aux_abspage_3", r"\gdef\@abspage@last{3}" + "\n" + r"\gdef\wbSavedHeight{100pt}" + "\n",
    "\\@abspage@last>1 forces 100in even with small saved height",
    fn=lambda w, h, p, log, err: abs(h - 7200) < 1 and p >= 1 and not err)

aux_case(
    "aux_shim_commands",
    "\\gdef\\@abspage@last{1}\n\\relax\n\\pgfsyspdfmark{1}{2}{3}\n\\zref@newlabel{a}{{}{}}\n\\babel@aux{}{}\n\\hyper@newdestlabel{a}{b}\n\\HyPL@Entry{a}\n\\oddpage@label{a}{b}\n\\gdef\\wbSavedHeight{100pt}\n",
    "aux from pgf/hyperref/zref/babel must be neutralized by the shims",
    fn=lambda w, h, p, log, err: abs(h - 302.4) < 1 and not err)

aux_case(
    "aux_saved_not_gdef", r"\gdef\@abspage@last{1}" + "\n" + r"\wbSavedHeight{100pt}" + "\n",
    "definition without \\gdef leaves \\wbSavedHeight undefined -> 100in + rerun warning each pass",
    fn=lambda w, h, p, log, err: abs(h - 7200) < 1 and any("Missing \\begin{document}" in x for x in err),
    report_extras=["Observed error mode: without \\gdef the aux line calls an undefined macro, raising 'LaTeX Error: Missing \\begin{document}'."])

aux_case(
    "aux_saved_bad_unit", r"\gdef\@abspage@last{1}" + "\n" + r"\gdef\wbSavedHeight{abc}" + "\n",
    "non-dimensional saved height triggers LaTeX error in geometry calculation",
    fn=lambda w, h, p, log, err: any("Illegal unit" in x or "missing number" in x.lower() for x in err) or h < 0,
    report_extras=["Expected failure path: compile.bat would hand this to error-annotator/resolve_tex."])

aux_case(
    "aux_saved_unbalanced", r"\gdef\@abspage@last{1}" + "\n" + r"\gdef\wbSavedHeight{100pt" + "\n",
    "unbalanced brace in aux is tolerated by TeX brace grouping; saved height still applied",
    fn=lambda w, h, p, log, err: abs(h - 302.4) < 1,
    report_extras=["Observed no TeX error: the open brace absorbs the remaining aux tokens and \\wbSavedHeight still resolves to 100pt."])

aux_case(
    "aux_saved_without_abspage", r"\gdef\wbSavedHeight{100pt}" + "\n",
    r"saved height present but \@abspage@last missing -> sentinel keeps 100in",
    fn=lambda w, h, p, log, err: abs(h - 7200) < 1 and not err,
    report_extras=[r"Observed: \@abspage@last defaults to 1073741823, so \wbTotalPages>1 and the 100in branch wins over \wbSavedHeight."],
)

aux_case(
    "aux_garbage", "this is not a valid aux file\n",
    "arbitrary aux content must not silently corrupt geometry",
    fn=lambda w, h, p, log, err: bool(err) or "Rerun to get dimensions right" in log)

# ---- width parse/clamp edge cases (Lua side, no aux) ----
for name, meta, expect in [
    ("width_negative", "whiteboard-width: -5in", r"% WHITEBOARD_WIDTH: 11\.00in"),
    ("width_zero", "whiteboard-width: 0in", r"% WHITEBOARD_WIDTH: 11\.00in"),
    ("width_garbage", "whiteboard-width: nonsense", r"% WHITEBOARD_WIDTH: 11\.00in"),
    ("width_exact_100", "whiteboard-width: 100in", r"% WHITEBOARD_WIDTH: 100\.00in"),
    ("width_huge", "whiteboard-width: 100000in", r"% WHITEBOARD_WIDTH: 100\.00in"),
    ("width_negative_unit", "whiteboard-width: -3cm", r"% WHITEBOARD_WIDTH: 11\.00in"),
]:
    filter_case(
        "EDGE_" + name, "§13.2 parse_dimension_in_inches edge",
        "```yaml\npage-layout: whiteboard\n" + meta + "\n```\n\n# T\n\nBody.\n",
        "width parse/clamp edge: " + meta,
        checks=[expect],
        log_not_checks=[r"pb_brace", r"Lua error"],
    )

filter_case(
    "EDGE_extreme_code_line", "§13.2 long code line clamp",
    "```yaml\npage-layout: whiteboard\n```\n\n```text\n" + ("X" * 2000) + "\n```\n",
    "very long code line clamps to 100in without Lua error",
    checks=[r"% WHITEBOARD_WIDTH: 100\.00in", r"WHITEBOARD_WIDTH_MAX_REACHED"],
)

print("WB aux/log error-mode tests done.")
