import os
import re
import shlex
import shutil
import subprocess
from pathlib import Path

# whiteboard_html-only harness. Three node positions under test:
#  N1: first Pandoc pass (normalizer + code-fence-runner) -> .tex / custom fence conversion
#  N2: texlua tex-to-html-preprocessor SVG safety-net + graph pass + final pandoc -f latex -t html5
#  N3: final HTML assembly (wb-latex-svg, latex.css/wb-viewer.js, cdn vs offline)
# Does not touch Agent/test_scriptsA4 or Agent/test_scriptsWBpdf.
REPO = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_DIR = REPO / "config"
ROOT = SCRIPTS_DIR / "_scratch"
TEST_MD = SCRIPTS_DIR / "test_wbhtml.md"
COMPILE_BAT = REPO / "compile.bat"
CACHE_DIR = REPO / "md2pdf_cache"  # compile.bat hard-sets MD2PDF_CACHE here
WBHTML_SOURCE_FILES = [
    REPO / "compile.bat",
    CONFIG_DIR / "markdown-normalizer.lua",
    CONFIG_DIR / "code-fence-runner.lua",
    CONFIG_DIR / "custom.tex",
    CONFIG_DIR / "tex-to-html-preprocessor.lua",
    CONFIG_DIR / "graph-markdown-extractor.lua",
    CONFIG_DIR / "html-collapsible-boxes.lua",
    CONFIG_DIR / "wb-viewer.js",
    CONFIG_DIR / "latex.css",
    CONFIG_DIR / "markmap" / "build-graph.js",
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


def run_checks(checks, not_checks, text: str, label: str):
    results = []
    for c in checks or []:
        results.append(f"{label} CHECK `{c}` => {re.search(c, text) is not None}")
    for c in not_checks or []:
        results.append(f"{label} NOTCHECK `{c}` => {re.search(c, text) is None}")
    return results


FILTER_FORCED_ENV = ["MD2PDF_TEMPLATE_PATH", "MD2PDF_WORKING_DIR", "MD2PDF_CACHE",
                     "MD2PDF_CONFIRM_EXEC", "MD2PDF_CONFIRM_PYTHON", "MD2PDF_CONFIRM_C",
                     "MD2PDF_CONFIRM_CPP", "MD2PDF_CONFIRM_JAVA"]
HTML_FORCED_ENV = ["MD2PDF_CACHE", "MD2PDF_CONFIRM_EXEC", "MD2PDF_CONFIRM_PYTHON",
                   "MD2PDF_CONFIRM_C", "MD2PDF_CONFIRM_CPP", "MD2PDF_CONFIRM_JAVA",
                   "MD2PDF_WORKING_DIR", "MD2PDF_TEMPLATE_PATH"]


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


def wbhtml_markers(tex_text: str) -> str:
    head = tex_text.split("\\begin{document}", 1)[0]
    def line(k, v):
        return f"- `{k}`: {v}"
    out = []
    for key, pat in [
        ("WHITEBOARD_HTML_LAYOUT", "WHITEBOARD_HTML_LAYOUT"),
        ("HTML_BOX_MODE", r"% HTML_BOX_MODE: (\S+)"),
        ("HTML_ASSETS", r"% HTML_ASSETS: (\S+)"),
        ("HTML_CDN_BASE", r"% HTML_CDN_BASE: (\S+)"),
        ("WHITEBOARD_WIDTH", r"% WHITEBOARD_WIDTH: (\S+)"),
        ("WHITEBOARD_WIDTH_MAX_REACHED", "WHITEBOARD_WIDTH_MAX_REACHED"),
        ("a4paper", "a4paper"),
        ("pagestyle_empty", r"\\pagestyle\{empty\}"),
    ]:
        m = re.search(pat, head if key not in ("WHITEBOARD_WIDTH",) else tex_text)
        out.append(line(key, m.group(1) if m and m.lastindex else (m is not None)))
    out.append(line("wbhtmlembed", "\\begin{wbhtmlembed}" in tex_text))
    out.append(line("wb_latex_svg_includegraphics", "wb-latex-svg" in tex_text))
    return "\n".join(out)


def filter_case(
    name, node, body, feature="", checks=None, not_checks=None,
    log_checks=None, log_not_checks=None, assets=None, env_extra=None,
    source_map=False, source_map_checks=None, responsible=None, report_extras=None,
):
    checks, not_checks = checks or [], not_checks or []
    d = ROOT / ("wbhfilter_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    inp = d / "input.md"
    write_utf8(inp, body)
    for rel, value in (assets or {}).items():
        write_asset(d / rel, value)

    tex = d / "out.tex"
    log = d / "pandoc.log"
    env = os.environ.copy()
    env.update({
        "MD2PDF_TEMPLATE_PATH": str(CONFIG_DIR / "custom.tex"),
        "MD2PDF_WORKING_DIR": str(d),
        "MD2PDF_CACHE": str(d / "cache"),
        "MD2PDF_CONFIRM_EXEC": "1", "MD2PDF_CONFIRM_PYTHON": "1",
        "MD2PDF_CONFIRM_C": "1", "MD2PDF_CONFIRM_CPP": "1", "MD2PDF_CONFIRM_JAVA": "1",
    })
    if env_extra:
        env.update(env_extra)
    if source_map:
        env["MD2PDF_SOURCE_MAP_JSON"] = str(d / "source_map.json")
    cmd = [
        "pandoc", str(inp),
        "-f", "markdown-yaml_metadata_block-simple_tables-raw_tex",
        "--lua-filter=" + str(CONFIG_DIR / "markdown-normalizer.lua"),
        "--lua-filter=" + str(CONFIG_DIR / "code-fence-runner.lua"),
        "--wrap=none", "--template=" + str(CONFIG_DIR / "custom.tex"),
        "-o", str(tex),
    ]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, env=env, cwd=str(d), text=True,
                       encoding="utf-8", errors="replace")
    log_text = p.stdout or ""
    write_utf8(log, log_text)
    tex_text = tex.read_text(encoding="utf-8", errors="replace") if tex.exists() else ""
    results = run_checks(checks, not_checks, tex_text, "TEX")
    results += run_checks(log_checks, log_not_checks, log_text, "LOG")
    if source_map and source_map_checks:
        sm_p = d / "source_map.json"
        sm_txt = sm_p.read_text(encoding="utf-8", errors="replace") if sm_p.exists() else ""
        results += run_checks(source_map_checks, None, sm_txt, "SM")
    all_ok = p.returncode == 0 and tex.exists() and all(r.endswith("=> True") for r in results)
    status = "PASS" if all_ok else "FAIL"

    log_tail = "\n".join(log_text.splitlines()[-12:])
    body_m = re.search(r"(?s)\\begin\{document\}(.*?)\\end\{document\}", tex_text)
    body_tex = body_m.group(1).strip()[:1600] if body_m else ""
    command_str = " ".join(shlex.quote(x) for x in cmd)
    feature_line = f"\n**Feature:** {feature}" if feature else ""
    checks_line = "\n**Checks:**\n" + "\n".join("- " + x for x in results) if results else ""
    marker_line = "\n**Generated markers:**\n" + wbhtml_markers(tex_text) if tex_text else ""
    env_line = "\n**Environment:**\n" + env_note(env_extra) + ("\n" if env_extra else "") + effective_env_note(env, FILTER_FORCED_ENV)
    asset_line = "\n**Fixture assets:**\n" + "\n".join(f"- `{r}`" for r in assets) if assets else ""
    source_map_line = ""
    if source_map:
        sm = d / "source_map.json"
        source_map_line = f"\n**Source map:** `{sm}` (exists: {sm.exists()})"
        if sm.exists():
            sm_txt = sm.read_text(encoding="utf-8", errors="replace")
            source_map_line += "\n```json\n" + sm_txt[:1000] + ("\n...<truncated>" if len(sm_txt) > 1000 else "") + "\n```"
    responsible_line = "\n**Responsible source files:**\n" + "\n".join(f"- {x}" for x in responsible) if responsible else ""
    extras_line = "\n**Extra observations:**\n" + "\n".join(f"- {x}" for x in report_extras) if report_extras else ""

    report = f"""## WBHTML FILTER TEST {name} — {status}

**Node:** {node}{feature_line}
**Command:** `{command_str}`
**Fixture:** `{inp}`{asset_line}{env_line}
**Source files compared:** {', '.join(str(x.relative_to(REPO)) for x in WBHTML_SOURCE_FILES)}
**Fixture body:**
```markdown
{body}
```
**Pandoc exit:** {p.returncode}
**Generated .tex:** `{tex}` (exists: {tex.exists()})
**Log tail:**
```
{log_tail}
```
{checks_line}{marker_line}{source_map_line}{responsible_line}{extras_line}
**Body excerpt:**
```latex
{body_tex}
```
**Observation:** status {status} from exit + generated-LaTeX/log checks. Filter-only; no HTML/PDF; no protected source edited.
"""
    append(report)
    print(f"{status} {name} exit={p.returncode} tex={tex.exists()}")
    return d, p, tex_text, log_text


def html_case(
    name, node, body, feature="", assets=None, env_extra=None, extra_inputs=None,
    dirs=None, expect_exit=0, expect_html=True,
    html_checks=None, html_not_checks=None, log_checks=None, log_not_checks=None,
    html_fn=None, responsible=None, report_extras=None,
):
    d = ROOT / ("wbhtml_" + name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    inp = d / (name + ".md")
    write_utf8(inp, body)
    for rel, value in (assets or {}).items():
        write_asset(d / rel, value)
    for rel in dirs or []:
        (d / rel).mkdir(parents=True, exist_ok=True)
    extra_paths = []
    for rel, value in (extra_inputs or {}).items():
        p = d / rel
        write_utf8(p, value)
        extra_paths.append(str(p))

    html = d / (name + ".html")
    log = d / "compile.log"
    all_inputs = [str(inp)] + extra_paths
    command = 'cmd /c "' + str(COMPILE_BAT) + '" ' + " ".join('"' + x + '"' for x in all_inputs)
    cmd_args = ["cmd", "/c", str(COMPILE_BAT)] + all_inputs
    run_env = os.environ.copy()
    if env_extra:
        run_env.update(env_extra)

    before_svgs = set(CACHE_DIR.glob("svg_*.svg")) if CACHE_DIR.exists() else set()
    p = subprocess.run(cmd_args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                       errors="replace", env=run_env)
    after_svgs = set(CACHE_DIR.glob("svg_*.svg")) if CACHE_DIR.exists() else set()
    new_svgs = after_svgs - before_svgs

    write_utf8(log, p.stdout or "")
    log_text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else (p.stdout or "")
    html_exists = html.exists() and html.is_file()
    h = html.read_text(encoding="utf-8", errors="replace") if html_exists else ""
    pdfs = list(d.glob("*.pdf"))

    results = run_checks(html_checks, html_not_checks, h, "HTML")
    results += run_checks(log_checks, log_not_checks, log_text, "LOG")
    all_ok = (p.returncode == expect_exit and html_exists == expect_html and not pdfs
              and all(r.endswith("=> True") for r in results))
    if html_fn is not None:
        ok = bool(html_fn(h, log_text, len(new_svgs)))
        results.append(f"HTMLFN CHECK => {ok}")
        all_ok = all_ok and ok
    status = "PASS" if all_ok else "FAIL"

    log_tail = "\n".join(log_text.splitlines()[-25:])
    html_excerpt = h if len(h) <= 1200 else h[:1200] + "\n...<truncated>"
    feature_line = f"\n**Feature:** {feature}" if feature else ""
    checks_line = "\n**Checks:**\n" + "\n".join("- " + x for x in results) if results else ""
    env_line = "\n**Environment:**\n" + env_note(env_extra) + ("\n" if env_extra else "") + effective_env_note(run_env, HTML_FORCED_ENV)
    asset_line = "\n**Fixture assets:**\n" + "\n".join(f"- `{r}`" for r in assets) if assets else ""
    inputs_line = "\n**Extra input .md files:**\n" + "\n".join(f"- `{r}`" for r in extra_paths) if extra_paths else ""
    responsible_line = "\n**Responsible source files:**\n" + "\n".join(f"- {x}" for x in responsible) if responsible else ""
    extras_line = "\n**Extra observations:**\n" + "\n".join(f"- {x}" for x in report_extras) if report_extras else ""

    report = f"""## WBHTML TEST {name} — {status}

**Node:** {node}{feature_line}
**Command:** `{command}`
**Fixture:** `{inp}`{inputs_line}{asset_line}{env_line}
**Source files compared:** {', '.join(str(x.relative_to(REPO)) for x in WBHTML_SOURCE_FILES)}
**Fixture body:**
```markdown
{body}
```
**compile.bat exit:** {p.returncode}
**HTML:** `{html}` (exists: {html_exists}, length: {len(h)})
**PDF files in fixture dir:** {[str(x.name) for x in pdfs]}
**New cached SVGs this run:** {[x.name for x in new_svgs]}
**HTML excerpt:**
```html
{html_excerpt}
```
**compile log tail:**
```
{log_tail}
```
{checks_line}{responsible_line}{extras_line}
**Observation:** status {status} from exit + HTML existence + no PDF + explicit HTML/log checks above; no protected source edited.
"""
    append(report)
    print(f"{status} {name} exit={p.returncode} html={html_exists} len={len(h)} new_svg={len(new_svgs)}")
    return d, p, h, log_text, new_svgs
