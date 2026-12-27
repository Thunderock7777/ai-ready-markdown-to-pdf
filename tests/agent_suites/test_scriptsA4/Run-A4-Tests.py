import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

# A4-only harness. Expanded by comparing each reported field against the A4-relevant
# config\ sources: compile.bat, markdown-normalizer.lua, code-fence-runner.lua,
# custom.tex, error-annotator.lua, resolve_tex.py, and workflow.md §11.
REPO = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_DIR = REPO / "config"
ROOT = SCRIPTS_DIR / "_scratch"
TEST_MD = SCRIPTS_DIR / "test.md"
A4_SOURCE_FILES = [
    REPO / "compile.bat",
    CONFIG_DIR / "markdown-normalizer.lua",
    CONFIG_DIR / "code-fence-runner.lua",
    CONFIG_DIR / "custom.tex",
    CONFIG_DIR / "error-annotator.lua",
    CONFIG_DIR / "resolve_tex.py",
]
ROOT.mkdir(parents=True, exist_ok=True)


def append(text: str) -> None:
    with TEST_MD.open("a", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def write_utf8(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def write_asset(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, bytes):
        path.write_bytes(value)
    else:
        path.write_text(str(value), encoding="utf-8", newline="\n")


def preamble_markers(tex_text: str) -> str:
    """Report template-selection markers actually emitted in the generated .tex preamble."""
    head = tex_text.split("\\begin{document}", 1)[0]
    markers = {
        "a4paper": "a4paper" in head,
        "12pt": "\\documentclass[a4paper,12pt]" in head or ",12pt" in head,
        "geometry_2_5cm": "a4paper,margin=2.5cm" in head,
        "fancyhdr": "\\usepackage{fancyhdr}" in head,
        "pagestyle_fancy": "\\pagestyle{fancy}" in head,
        "title_rule": "\\hrule" in tex_text,
        "presentation_layout": "\\documentclass[paperwidth=13.333333in" in head,
        "whiteboard_layout": "paperheight=100in" in head or "\\pagestyle{empty}" in head,
        "whiteboard_html_layout": "WHITEBOARD_HTML_LAYOUT" in head,
        "WHITEBOARD_WIDTH_MAX_REACHED": "WHITEBOARD_WIDTH_MAX_REACHED" in head,
        "HTML_ASSETS_CDN": "HTML_ASSETS: cdn" in head,
        "htmlsvg_env": "\\newenvironment{htmlsvg}{}{}" in head,
        "marginbox_env": "\\DeclareDocumentEnvironment{marginbox}" in head,
        "genbox_color": "genboxT" in head or "\\definecolor" in head,
        "header_includes": "header-includes" in head or "\\newcommand" in head,
    }
    return "\n".join(f"- `{k}`: {v}" for k, v in markers.items())


def run_checks(checks, not_checks, text: str, label: str):
    results = []
    for c in checks or []:
        ok = re.search(c, text) is not None
        results.append(f"{label} CHECK `{c}` => {ok}")
    for c in not_checks or []:
        ok = re.search(c, text) is None
        results.append(f"{label} NOTCHECK `{c}` => {ok}")
    return results


def env_note(env_extra=None, forced=None) -> str:
    items = []
    if env_extra:
        for k, v in env_extra.items():
            items.append(f"- `{k}={v}` (requested override)")
    for k in forced or []:
        items.append(f"- `{k}={os.environ.get(k, '')}` (forced by harness/compile.bat)")
    return "\n".join(items) if items else "- none"


def effective_env_note(env, keys) -> str:
    return "\n".join(f"- `{k}={env.get(k, '')}` (forced by harness/compile.bat)" for k in keys)


def filter_case(
    name: str,
    node: str,
    body: str,
    feature: str = "",
    checks=None,
    not_checks=None,
    input_name="input.md",
    env_extra=None,
    assets=None,
    log_checks=None,
    log_not_checks=None,
    stdin_text=None,
    source_map=False,
    responsible=None,
    report_extras=None,
):
    checks = checks or []
    not_checks = not_checks or []
    d = ROOT / ("filter_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    inp = d / input_name
    write_utf8(inp, body)
    for rel, value in (assets or {}).items():
        write_asset(d / rel, value)

    tex = d / "out.tex"
    log = d / "pandoc.log"
    env = os.environ.copy()
    env["MD2PDF_TEMPLATE_PATH"] = str(CONFIG_DIR / "custom.tex")
    env["MD2PDF_WORKING_DIR"] = str(d)
    env["MD2PDF_CACHE"] = str(d / "cache")
    env["MD2PDF_CONFIRM_EXEC"] = "1"
    env["MD2PDF_CONFIRM_PYTHON"] = "1"
    env["MD2PDF_CONFIRM_C"] = "1"
    env["MD2PDF_CONFIRM_CPP"] = "1"
    env["MD2PDF_CONFIRM_JAVA"] = "1"
    if env_extra:
        env.update(env_extra)
    if source_map:
        env["MD2PDF_SOURCE_MAP_JSON"] = str(d / "source_map.json")

    input_arg = "-" if stdin_text is not None else str(inp)
    cmd = [
        "pandoc", input_arg,
        "-f", "markdown-yaml_metadata_block-simple_tables-raw_tex",
        "--lua-filter=" + str(CONFIG_DIR / "markdown-normalizer.lua"),
        "--lua-filter=" + str(CONFIG_DIR / "code-fence-runner.lua"),
        "--wrap=none", "--template=" + str(CONFIG_DIR / "custom.tex"),
        "-o", str(tex),
    ]
    if stdin_text is not None:
        p = subprocess.run(cmd, input=stdin_text, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=str(d), text=True, encoding="utf-8", errors="replace")
    else:
        p = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=str(d), text=True, encoding="utf-8", errors="replace")

    log_text = p.stdout or ""
    write_utf8(log, log_text)
    tex_text = tex.read_text(encoding="utf-8", errors="replace") if tex.exists() else ""

    check_results = run_checks(checks, not_checks, tex_text, "TEX")
    check_results += run_checks(log_checks, log_not_checks, log_text, "LOG")
    all_ok = p.returncode == 0 and tex.exists() and all(r.endswith("=> True") for r in check_results)
    status = "PASS" if all_ok else "FAIL"

    body_tex = ""
    m = re.search(r"(?s)\\begin\{document\}(.*?)\\end\{document\}", tex_text)
    if m:
        body_tex = m.group(1).strip()
    if len(body_tex) > 2400:
        body_tex = body_tex[:2400] + "\n...<truncated>"
    log_tail = "\n".join(log_text.splitlines()[-12:])
    command_str = " ".join(shlex.quote(x) for x in cmd)
    feature_line = f"\n**Feature:** {feature}" if feature else ""
    checks_line = ""
    if check_results:
        checks_line = "\n**Checks:**\n" + "\n".join("- " + x for x in check_results)
    marker_line = "\n**Generated preamble/pipeline markers:**\n" + preamble_markers(tex_text) if tex_text else ""
    env_line = "\n**Environment:**\n" + env_note(env_extra) + ("\n" if env_extra else "") + effective_env_note(env, ["MD2PDF_TEMPLATE_PATH", "MD2PDF_WORKING_DIR", "MD2PDF_CACHE", "MD2PDF_CONFIRM_EXEC", "MD2PDF_CONFIRM_PYTHON", "MD2PDF_CONFIRM_C", "MD2PDF_CONFIRM_CPP", "MD2PDF_CONFIRM_JAVA"])
    asset_line = ""
    if assets:
        asset_line = "\n**Extra fixture files:**\n" + "\n".join(f"- `{rel}`" for rel in assets)
    source_map_line = ""
    if source_map:
        sm = d / "source_map.json"
        source_map_line = f"\n**Source map:** `{sm}` (exists: {sm.exists()})"
        if sm.exists():
            sm_text = sm.read_text(encoding="utf-8", errors="replace")
            source_map_line += "\n```json\n" + sm_text[:1200] + ("\n...<truncated>" if len(sm_text) > 1200 else "") + "\n```"
    responsible_line = ""
    if responsible:
        responsible_line = "\n**Responsible source files:**\n" + "\n".join(f"- {x}" for x in responsible)
    extras_line = ""
    if report_extras:
        extras_line = "\n**Extra observations:**\n" + "\n".join(f"- {x}" for x in report_extras)
    stdin_line = "\n**Stdin fixture:** supplied via Pandoc `-`" if stdin_text is not None else ""

    report = f"""## TEST {name} — {status}

**Node:** {node}{feature_line}
**Command:** `{command_str}`
**Fixture path:** `{inp}`{stdin_line}{asset_line}{env_line}
**A4 source files compared:** {', '.join(str(p.relative_to(REPO)) for p in A4_SOURCE_FILES)}
**Fixture body (verbatim, UTF-8 no BOM):**
```markdown
{body}
```
**Pandoc exit:** {p.returncode}
**Generated .tex:** `{tex}` (exists: {tex.exists()})
**Pandoc log tail:**

```
{log_tail}
```
{checks_line}{marker_line}{source_map_line}{responsible_line}{extras_line}
**Generated body excerpt:**
```latex
{body_tex}
```
**Observation:** status {status} from exit + required/forbidden generated-LaTeX/log checks above. No protected source edited; no PDF produced in this filter-only test.
"""
    append(report)
    print(f"{status} {name} exit={p.returncode} tex={tex.exists()}")
    return d, p, tex_text, log_text


def pdf_case(
    name: str,
    node: str,
    body: str,
    feature: str = "",
    feed_yes=False,
    feed_text=None,
    input_suffix=".md",
    env_extra=None,
    assets=None,
    pdf_checks=None,
    pdf_not_checks=None,
    log_checks=None,
    log_not_checks=None,
    responsible=None,
    report_extras=None,
    expect_exit=0,
    expect_pdf=True,
):
    d = ROOT / ("pdf_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    inp = d / (name + input_suffix)
    write_utf8(inp, body)
    for rel, value in (assets or {}).items():
        write_asset(d / rel, value)

    pdf = d / (name + ".pdf")
    log = d / "compile.log"
    pdftext = d / (name + ".pdftotext.txt")
    compile_bat = str(REPO / "compile.bat")
    yes = d / "yes.txt"
    write_utf8(yes, feed_text if feed_text is not None else "y\r\n\r\n")
    command = 'cmd /c "' + compile_bat + '" "' + str(inp) + '"'
    cmd_args = ["cmd", "/c", compile_bat, str(inp)]
    run_env = os.environ.copy()
    if env_extra:
        run_env.update(env_extra)
    if feed_yes or feed_text is not None:
        with yes.open("r", encoding="utf-8", newline="") as f:
            p = subprocess.run(cmd_args, stdin=f, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=run_env)
    else:
        p = subprocess.run(cmd_args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=run_env)

    write_utf8(log, p.stdout or "")
    log_text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else (p.stdout or "")
    pdf_exists = pdf.exists()
    text = ""
    if pdf_exists:
        subprocess.run(["pdftotext", str(pdf), str(pdftext)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if pdftext.exists():
            text = pdftext.read_text(encoding="utf-8", errors="replace")
    log_tail = "\n".join(log_text.splitlines()[-25:])
    text_excerpt = text if len(text) <= 1800 else text[:1800] + "\n...<truncated>"
    pdf_len = pdf.stat().st_size if pdf_exists else 0

    check_results = run_checks(pdf_checks, pdf_not_checks, text, "PDF")
    check_results += run_checks(log_checks, log_not_checks, log_text, "LOG")
    all_ok = (p.returncode == expect_exit and pdf_exists == expect_pdf
              and all(r.endswith("=> True") for r in check_results))
    status = "PASS" if all_ok else "FAIL"

    feature_line = f"\n**Feature:** {feature}" if feature else ""
    checks_line = ""
    if check_results:
        checks_line = "\n**Checks:**\n" + "\n".join("- " + x for x in check_results)
    env_line = "\n**Environment:**\n" + env_note(env_extra) + ("\n" if env_extra else "") + effective_env_note(run_env, ["MD2PDF_CACHE", "MD2PDF_CONFIRM_EXEC", "MD2PDF_CONFIRM_PYTHON", "MD2PDF_CONFIRM_C", "MD2PDF_CONFIRM_CPP", "MD2PDF_CONFIRM_JAVA", "MD2PDF_WORKING_DIR", "MD2PDF_TEMPLATE_PATH"])
    stdin_line = ""
    if feed_text is not None:
        stdin_line = f"\n**Stdin feed:** `{feed_text!r}`"
    elif feed_yes:
        stdin_line = "\n**Stdin feed:** `y\\r\\n\\r\\n`"
    asset_line = ""
    if assets:
        asset_line = "\n**Extra fixture files:**\n" + "\n".join(f"- `{rel}`" for rel in assets)
    responsible_line = ""
    if responsible:
        responsible_line = "\n**Responsible source files:**\n" + "\n".join(f"- {x}" for x in responsible)
    extras_line = ""
    if report_extras:
        extras_line = "\n**Extra observations:**\n" + "\n".join(f"- {x}" for x in report_extras)

    report = f"""## PDF TEST {name} — {status}

**Node:** {node}{feature_line}
**Command:** `{command}`
**Fixture path:** `{inp}`{stdin_line}{asset_line}{env_line}
**A4 source files compared:** {', '.join(str(p.relative_to(REPO)) for p in A4_SOURCE_FILES)}
**Fixture body (verbatim, UTF-8 no BOM):**
```markdown
{body}
```
**compile.bat exit:** {p.returncode}
**PDF:** `{pdf}` (exists: {pdf_exists}, length: {pdf_len})
**pdftotext command:** `pdftotext "{pdf}" "{pdftext}"`
**PDF text excerpt:**
```
{text_excerpt}
```
**compile log tail:**
```
{log_tail}
```
{checks_line}{responsible_line}{extras_line}
**Observation:** status {status} from exit + PDF existence + `pdftotext` + explicit checks above; no protected source edited.
"""
    append(report)
    print(f"{status} {name} exit={p.returncode} pdf={pdf_exists} len={pdf_len}")
    return d, p, text, log_text
