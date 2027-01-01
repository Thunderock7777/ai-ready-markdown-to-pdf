#!/usr/bin/env python3
"""compile.py -- cross-platform launcher for the test-os-independence branch's config pipeline.

WHY THIS FILE EXISTS
--------------------
compile.bat is cmd.exe-only (and intentionally absent from the
test-os-independence branch -- main keeps it). The OS-independence work (os-independence-config-lua-report.md,
kept out-of-repo; section 4.14/X.2) requires the same pipeline to run on
Linux/macOS/Windows from one entry point, and the CI suite
(tests/verify_os_independence.py, driven by .github/workflows/test-os.yml)
uses it on every check. This launcher mirrors the parts of compile.bat the
suite needs; it is deliberately NOT a full compile.bat clone (see SCOPE).

PIPELINE (mirrors compile.bat stage-for-stage)
----------------------------------------------
    pandoc (+ markdown-normalizer, code-fence-runner) -> .tex -> xelatex -> .pdf
    whiteboard_html layout (marker in .tex, see custom.tex:91-93):
        .tex -> texlua tex-to-html-preprocessor -> .tex   (SVG conversion)
        -> pandoc -f latex -t html5 (+ html-collapsible-boxes) -> .html

SCOPE -- deliberately out (batch-only UX / recovery features, documented so
nobody mistakes their absence for a bug):
  * interactive confirmation prompts -- TTY-AWARE, not always-on. When stdin is
    a real terminal, code-fence trust prompts are on (MD2PDF_CONFIRM_*=1, like
    compile.bat:179-183); when piped/CI (no TTY) they default to "0" so the
    180-compile suite never hangs on code-fence-runner.lua's io.read. Override
    either way with --confirm 0|1.
  * package-resolution retries (resolve_tex.py) and the error-annotator
    recovery loop -- compile.bat:222-298. REMOVED COMPLETELY from this branch
    (config/resolve_tex.py is deleted here; main keeps its own copy). On a
    missing TeX package/font this launcher terminates immediately with an
    explicit notification naming the missing resource -- never silent
    degradation and never an auto-install attempt (which is impossible in
    the --network none, read-only sandbox anyway).
  * the markmap graph payload (Tree View + TOC) -- NOW BUILT for whiteboard_html
    via build_markmap_graph() (compile.bat:372-394): pandoc + graph-markdown-
    extractor -> graph.md, then `node build-graph.js` -> the MD2PDF_GRAPH_JSON
    payload that html-collapsible-boxes.lua gates BOTH the TOC drawer and the
    Tree View behind. Degrades gracefully (warn, no tree) when node / node_modules
    are absent, so a missing npm install never breaks the compile.
  * pause / color / multi-input PDF naming niceties.

ENVIRONMENT CONTRACT (same invariants compile.bat establishes)
--------------------------------------------------------------
  * process working directory = first input's directory (compile.bat:160
    `cd /d "%INPUT_DIR%"`) -- the Lua filters resolve relative assets and
    side-effect paths against it;
  * MD2PDF_WORKING_DIR = the CANONICAL (symlink-resolved) input directory --
    report finding 4.9: PY_TEMPLATE hashes os.path.realpath(getcwd()) while
    the Lua cache hash uses the raw env string; on macOS (/var -> /private/var)
    or symlinked dirs the two must not diverge, so we resolve here;
  * MD2PDF_CACHE is passed through if already set; when unset we leave it
    UNSET so the filters exercise their own fallback order (report 4.7:
    XDG_CACHE_HOME -> HOME/.cache -> TMPDIR -> /tmp, never pollute the notes
    folder). The preprocessor still needs a directory argument, so it gets
    <repo>/md2pdf_cache;
  * compiler env overrides (PYTHON, C_COMPILER, ...) are intentionally NOT
    set here, so the filters' own defaults are exercised (check 1 depends on
    PYTHON being absent).

Exit codes: 0 = success, 1 = failure (mirrors compile.bat's contract).
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

def long_win_path(p: Path) -> Path:
    """Expand Windows 8.3 short components (e.g. RUNNER~1) in the temp work dir.

    GitHub Actions sets TEMP to an 8.3 path on windows-latest, so
    tempfile.mkdtemp() returns e.g. C:\\Users\\RUNNER~1\\AppData\\Local\\Temp\\md2pdf_*.
    XeTeX interprets `~` in its input filename argument as a special character
    and truncates the path there ("! I can't find file `C:/Users/RUNNER'.",
    <*> C:/Users/RUNNER~ / 1/AppData/... -- the 467044b Windows CI failure).
    GetLongPathNameW restores the full path; no extra dependency (ctypes is
    stdlib). Non-Windows hosts return the path unchanged.
    """
    if os.name != "nt":
        return p
    import ctypes
    buf = ctypes.create_unicode_buffer(32768)
    try:
        n = ctypes.windll.kernel32.GetLongPathNameW(str(p), buf, len(buf))
    except (AttributeError, OSError):
        return p
    return Path(buf.value) if 0 < n < len(buf) else p


# Honest missing-resource detector for the xelatex failure path (see SCOPE).
# Matches the two common fatal forms: a missing .sty/.code.tex/.def file and a
# fontspec font that cannot be found. No auto-install follows -- the message
# names the resource so the toolchain image or TeX distribution can be fixed.
MISSING_TEX_RE = re.compile(
    r"! LaTeX Error: File `([^']+)' not found"
    # fontspec's real error is MULTI-LINE ("Package fontspec Error: \n
    # (fontspec) The font \"Noto Sans\" cannot be found" -- the 467044b
    # macOS failure), so match across the wrapped lines too.
    r"|Package fontspec Error:\s*\(fontspec\)\s*The font \"([^\"]+)\" cannot be found"
    r"|! Package fontspec Error: The font \"([^\"]+)\" cannot be found"
)

# Path derivation: this file sits at the repo root of the test-os-independence
# branch, so REPO is the repo root and CONFIG (config/) holds the PATCHED
# filter set under test. On main this file does not exist.
REPO = Path(__file__).resolve().parent          # repo root
CONFIG = REPO / "config"

# Every config file the pipeline touches; missing ones abort early with a
# clear message instead of a confusing pandoc/texlua error mid-run.
REQUIRED_CONFIG = (
    "custom.tex",                     # LaTeX template (pandoc --template)
    "markdown-normalizer.lua",        # filter 1 of the pandoc chain
    "code-fence-runner.lua",          # filter 2: fence execution/rendering
    "html-collapsible-boxes.lua",     # HTML-path filter (latex -> html5)
    "tex-to-html-preprocessor.lua",   # whiteboard SVG conversion (texlua)
    "latex.css",                      # embedded stylesheet for non-CDN HTML
)


def fail(msg: str) -> None:
    """Print an error and exit 1 (compile.bat's failure contract)."""
    print(f"[compile.py] ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def run_quiet(cmd, cwd, env):
    """Run a command with console output CAPTURED (not echoed); return CompletedProcess.

    Used for xelatex/texlua-preprocessor: their consoles are noisy and their
    real diagnostics live in the .log file. Capturing rather than DEVNULL lets
    xelatex_to_pdf surface a startup failure (e.g. a missing/unbuilt
    xelatex.fmt, which exits before writing any .log) instead of an empty tail.
    """
    return subprocess.run(cmd, cwd=str(cwd), env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, errors="replace")


def xelatex_to_pdf(tex_out: Path, stem: str, work: Path, out_dir: Path,
                   cwd: Path, env: dict) -> Path:
    """compile.bat's xelatex loop (:222-256), simplified but faithful.

    Pass policy:
      * at least 2 passes when the document contains \\begin{marginbox}
        (compile.bat:249-255 reruns for marginbox layout convergence);
      * otherwise 1 pass, extended while the log says "Rerun to get" /
        "Label(s) may have changed" (compile.bat:244-248);
      * hard stop after 3 passes (compile.bat caps at PASS>=3).
    -cnf-line=max_print_line=1000 is NOT optional: error-annotator.lua
    rejoins log lines at exactly 1000 columns (report section 6).
    On failure we dump the last 40 log lines -- the same triage window
    AGENTS.md mandates for compile.bat failures.
    """
    log = work / (stem + ".log")            # xelatex writes <stem>.log into -output-directory
    pdf = work / (stem + ".pdf")
    tex_text = tex_out.read_text(encoding="utf-8", errors="replace")
    min_passes = 2 if "\\begin{marginbox}" in tex_text else 1
    for p in range(1, 4):
        r = run_quiet([
            "xelatex", "-cnf-line=max_print_line=1000",
            f"-output-directory={work}",    # all build artifacts stay in the temp dir
            "-interaction=nonstopmode",     # never block on prompts
            "-halt-on-error",               # fail fast on the first TeX error
            "-file-line-error",             # log lines greppable by the annotator/tests
            str(tex_out),
        ], cwd, env)
        log_text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        if r.returncode != 0:
            # Surface the actionable tail of the log, then abort (no resolver/
            # annotator recovery in this launcher -- see module docstring SCOPE).
            tail = "\n".join(log_text.splitlines()[-40:])
            console = ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
            if not log_text:
                # xelatex died BEFORE writing a .log (missing format / broken TeX
                # tree / missing executable). Its captured console is the only
                # evidence -- never fail with an empty diagnostic tail.
                tail = console[-2000:] or "(no .log and no console output)"
            elif console:
                # xdvipdfmx / driver errors frequently go to the console rather
                # than the .log: TeX only prints "Error 1 (driver return code)
                # generating output" (the 6185f1c Windows failure). Appending
                # the console tail makes the real driver error visible.
                tail += "\n--- xelatex console (tail) ---\n" + console[-1500:]
            # xdvipdfmx -vv on the surviving .xdv prints the EXACT font file it
            # was embedding when it died ("Invalid font: -1 (N)" gives only an
            # opaque .xdv font slot). Run it once on failure so the real culprit
            # (e.g. a variable CascadiaMono.ttf or a Windows system font) is
            # named in the report instead of guessed from adjacent kpathsea
            # probe noise. -o keeps any output inside the temp work dir.
            if tex_out.is_file() and shutil.which("xdvipdfmx"):
                # xelatex deletes its .xdv after a driver failure, so regenerate
                # it explicitly with -no-pdf (no driver run -> always succeeds),
                # then ask xdvipdfmx -vv which font file slot (N) really is.
                subprocess.run(
                    ["xelatex", "-no-pdf", "-cnf-line=max_print_line=1000",
                     f"-output-directory={work}", "-interaction=nonstopmode",
                     str(tex_out)], cwd=str(cwd), env=env,
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                xdv = work / (stem + ".xdv")
                if xdv.is_file():
                    dv = subprocess.run(
                        ["xdvipdfmx", "-vv", "-o", str(work / (stem + "_diag.pdf")),
                         str(xdv)], cwd=str(cwd), env=env,
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                        text=True, errors="replace")
                    tail += "\n--- xdvipdfmx -vv (tail) ---\n" + (dv.stdout or "")[-2000:]
            # Preserve the FULL log next to the deliverables: the temp work dir
            # is wiped in `finally`, and the suite's snip() cuts the missing-file
            # line from the CI log -- without this the exact TeX gap (e.g. the
            # 2026-12-29 BasicTeX "tikzfill.image.sty not found") is unrecoverable.
            (out_dir / (stem + ".log")).write_text(
                log_text or tail, encoding="utf-8", errors="replace")
            # Honest notification: name the exact missing TeX resource and state
            # plainly that no auto-resolution will be attempted. This branch has
            # no resolve_tex.py by design, so the fix belongs in the toolchain
            # image / TeX distribution, not in a retry loop.
            miss = MISSING_TEX_RE.search(log_text or tail)
            notice = ""
            if miss:
                resource = next(g for g in miss.groups() if g)
                notice = (
                    f"[compile.py] MISSING TEX RESOURCE: {resource} -- "
                    "no automatic package resolution on this branch; install the "
                    "owning TeX package/font in the toolchain image or distribution "
                    "and re-run.\n"
                )
            fail(notice + f"xelatex pass {p} failed (exit {r.returncode}):\n{tail}")
        if not pdf.exists() and p == 3:
            fail("xelatex produced no PDF")
        # Rerun markers: LaTeX asks for another pass when labels/TOC moved.
        rerun = ("Rerun to get" in log_text) or ("Label(s) may have changed" in log_text)
        if p < min_passes or (rerun and p < 3):
            continue
        break
    # copy2 (not move): the work dir is wiped in `finally`; the deliverable
    # must survive it. compile.bat does the same (copy /Y at :348).
    dest = out_dir / (stem + ".pdf")
    shutil.copy2(pdf, dest)
    return dest


def whiteboard_html(tex_out: Path, stem: str, work: Path, out_dir: Path,
                    cwd: Path, env: dict, cache_dir: Path) -> Path:
    """compile.bat's :CREATE_HTML section (:356-407), without the node step.

    Stage 1 -- tex-to-html-preprocessor.lua (texlua): converts rendered LaTeX
    fence bodies / tikzpicture / htmlsvg blocks into cached SVGs via
    XeLaTeX -no-pdf + dvisvgm (report 9.1 is the >nul leak this exercises).
    Non-fatal on failure: compile.bat falls back to copying the .tex
    (:365-367), so a broken snippet degrades to un-converted HTML instead of
    killing the build. The SVG cache lives in `cache_dir` (arg[3]).
    Stage 2 -- pandoc latex -> html5 with html-collapsible-boxes.lua, which
    reads MD2PDF_CONFIG_DIR (set in main) to embed wb-viewer.js.
    CDN vs embedded branch mirrors compile.bat:395-399: the "%% HTML_ASSETS:
    cdn" marker (written by the template when html-assets: cdn) selects the
    mathjax-CDN-only build; otherwise resources + latex.css are embedded.
    The markmap Tree View / TOC payload (compile.bat:372-394) is built by
    build_markmap_graph() in main() before this call and handed down via env
    (MD2PDF_GRAPH_JSON / MD2PDF_GRAPH_VENDOR); it degrades to no-tree if the
    node prerequisites are missing.
    """
    html_tex = work / (stem + "_html.tex")
    pre = CONFIG / "tex-to-html-preprocessor.lua"
    if pre.exists():
        # Non-fatal on failure: compile.bat falls back to copying the .tex.
        run_quiet(["texlua", str(pre), str(tex_out), str(html_tex), str(cache_dir)], cwd, env)
    if not html_tex.exists():
        shutil.copy2(tex_out, html_tex)     # compile.bat:365-367 fallback

    tex_text = tex_out.read_text(encoding="utf-8", errors="replace")
    cdn = "%% HTML_ASSETS: cdn" in tex_text  # compile.bat:369-370 marker probe
    html_out = out_dir / (stem + ".html")
    cmd = [
        "pandoc", str(html_tex), "-f", "latex", "-t", "html5",
        # Same MathJax URL as compile.bat:396/:398 (both branches use it).
        "--mathjax=https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg-full.js",
        "--standalone",
        "--lua-filter", str(CONFIG / "html-collapsible-boxes.lua"),
        "-o", str(html_out),
    ]
    if not cdn:
        # Embedded build: inline everything so the HTML works offline
        # (compile.bat:398 --embed-resources --css=latex.css).
        cmd[4:4] = ["--embed-resources", "--css", str(CONFIG / "latex.css")]
    r = subprocess.run(cmd, cwd=str(cwd), env=env)
    if r.returncode != 0 or not html_out.exists():
        fail("HTML creation failed")
    return html_out


def build_markmap_graph(inputs, work: Path, tex_text: str, env: dict, cwd: Path) -> dict:
    """Build the markmap Tree View / TOC payload (compile.bat:372-394).

    html-collapsible-boxes.lua gates BOTH the TOC drawer and the Tree View
    behind MD2PDF_GRAPH_JSON (load_graph_bundle -> `if graph_bundle then`), so
    without this payload the whiteboard HTML has neither. Returns the env
    additions {MD2PDF_GRAPH_JSON[, MD2PDF_GRAPH_VENDOR]}.

    Steps (OS-independent: node + pandoc are cross-platform):
      1. pandoc with markdown-normalizer + graph-markdown-extractor -> graph.md
         (the code-fence-runner is deliberately NOT applied -- the tree is
         structural; fences already ran in the main pass and are cached).
      2. `node build-graph.js graph.md payload [vendor]` -> gzipped markmap
         payload (+ offline vendor bundle; vendor skipped for cdn assets,
         mirroring compile.bat:380-384).

    Degrades GRACEFULLY to {} (no Tree View, no error) when node / build-graph.js
    / the extractor / node_modules are absent or the build fails -- exactly
    compile.bat's "continuing without Tree View" behaviour, so a missing npm
    install never breaks the compile.
    """
    out = {}
    build_js = CONFIG / "markmap" / "build-graph.js"
    graph_filter = CONFIG / "graph-markdown-extractor.lua"
    mm_view = (CONFIG / "markmap" / "node_modules" / "markmap-view"
               / "dist" / "browser" / "index.js")
    # Prereqs mirror compile.bat:375-377; any miss -> no tree (never fatal).
    if (shutil.which("node") is None or not build_js.is_file()
            or not graph_filter.is_file() or not mm_view.is_file()):
        return out
    cdn = "%% HTML_ASSETS: cdn" in tex_text
    graph_md = work / "graph.md"
    payload = work / "graph_payload.json"
    vendor = work / "graph_vendor.json"
    pandoc_inputs = [str(Path(p).resolve()) for p in inputs]
    r = run_quiet(
        ["pandoc", *pandoc_inputs,
         "-f", "markdown-yaml_metadata_block-simple_tables-raw_tex",
         "--lua-filter", str(CONFIG / "markdown-normalizer.lua"),
         "--lua-filter", str(graph_filter),
         "-t", "html", "-o", str(graph_md)], cwd, env)
    if r.returncode != 0 or not graph_md.is_file():
        print("[compile.py] WARN: markmap graph.md extraction failed; "
              "continuing without Tree View.", file=sys.stderr)
        return out
    cmd = ["node", str(build_js), str(graph_md), str(payload)]
    if not cdn:
        cmd.append(str(vendor))
    r = run_quiet(cmd, cwd, env)
    if r.returncode != 0 or not payload.is_file():
        print("[compile.py] WARN: markmap tree build failed; "
              "continuing without Tree View.", file=sys.stderr)
        return out
    out["MD2PDF_GRAPH_JSON"] = str(payload)
    if not cdn and vendor.is_file():
        out["MD2PDF_GRAPH_VENDOR"] = str(vendor)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Cross-platform compile.py for the test-os-independence pipeline.")
    # Exactly ONE input file (nargs=1 still yields a list, so args.inputs[0]
    # and the pandoc_inputs loop below keep working unchanged).
    ap.add_argument("inputs", nargs=1, help="exactly one .md/.txt file")
    ap.add_argument("--out-dir", default=None,
                    help="directory for generated .pdf/.html (default: next to the input)")
    ap.add_argument("--confirm", default=None, choices=("0", "1"),
                    help="MD2PDF_CONFIRM_* value: 1 = prompt to approve uncached "
                         "code-fence runs, 0 = never prompt. Default (unset): "
                         "auto -- 1 when stdin+stdout are a TTY (interactive), "
                         "else 0 so CI/piped/harness runs never hang on a prompt.")
    ap.add_argument("--no-render", action="store_true",
                    help="run pandoc only (executes code fences, writes the .tex); "
                         "skip xelatex/HTML -- used by the OS-independence test suite")
    ap.add_argument("--keep-work", action="store_true",
                    help="keep the temporary work directory for inspection")
    ap.add_argument("--serve", action="store_true",
                    help="whiteboard_html only: after building the HTML, start the "
                         "live matplotlib server (config/serve_live.py) so python "
                         "fences run with real, interactive widgets in the browser")
    ap.add_argument("--port", type=int, default=8765,
                    help="port for --serve (default 8765; +1..+9 on collision)")
    args = ap.parse_args()

    if args.serve and args.no_render:
        fail("--serve cannot be combined with --no-render (it needs the built HTML)")

    # TTY-aware interactive default: code-fence trust prompts (compile.bat's
    # MD2PDF_CONFIRM_*=1 UX) only when BOTH stdin and stdout are a real terminal.
    # stdout matters because code-fence-runner.lua writes the prompt via io.write
    # -- prompting with stdout piped would block invisibly. The test harnesses run
    # compile.py with capture_output=True (stdout piped) and CI has neither, so
    # both auto-resolve to "0" (non-interactive); a human in a terminal gets "1".
    confirm = args.confirm if args.confirm is not None else (
        "1" if (sys.stdin.isatty() and sys.stdout.isatty()) else "0")

    # ---- input validation (compile.bat :92-159, minus the pause/color UX) ----
    first = Path(args.inputs[0]).resolve()
    if not first.is_file():
        fail(f"input file does not exist: {first}")
    for name in REQUIRED_CONFIG:
        if not (CONFIG / name).is_file():
            fail(f"config\\{name} not found")
    if shutil.which("pandoc") is None:
        fail("pandoc not found on PATH")

    out_dir = Path(args.out_dir).resolve() if args.out_dir else first.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    # Temporary work dir: mirrors compile.bat's %TEMP%\md2pdf_<rand> (:79).
    # All intermediates (.tex/.log/.pdf/.xdv) live here and die in `finally`,
    # so a failed run never litters the notes folder.
    work = long_win_path(Path(tempfile.mkdtemp(prefix="md2pdf_")))
    try:
        env = os.environ.copy()
        # Template path: code-fence-runner.lua:1149 reads it for the
        # template-package/definition checks (compile.bat:32-33 equivalent).
        env["MD2PDF_TEMPLATE_PATH"] = str(CONFIG / "custom.tex")
        cache = env.get("MD2PDF_CACHE")
        if cache:
            # Caller-supplied cache: create it recursively (the preprocessor's
            # own mkdir is recursive too now -- report 9.2 -- but pandoc's
            # filter wants the dir to exist before make_directory runs).
            Path(cache).mkdir(parents=True, exist_ok=True)
        else:
            # Leave MD2PDF_CACHE unset so the filters exercise their own
            # fallback order (report 4.7); the preprocessor still needs a
            # directory argument, so point it at the repo cache.
            cache = str(REPO / "md2pdf_cache")
        # Canonical (symlink-resolved) input dir: keeps the Lua cache hash and
        # PY_TEMPLATE's os.path.realpath(os.getcwd()) in agreement (report 4.9).
        env["MD2PDF_WORKING_DIR"] = str(first.parent.resolve())
        # TTY-aware confirm value (resolved above): "1" prompts to approve
        # uncached fence runs (compile.bat:179-183 UX); "0" never prompts.
        for suffix in ("EXEC", "PYTHON", "C", "CPP", "JAVA"):
            env[f"MD2PDF_CONFIRM_{suffix}"] = confirm
        # html-collapsible-boxes.lua:92 reads this to locate wb-viewer.js when
        # PANDOC_SCRIPT_FILE is bare/relative (compile.bat:371 equivalent).
        env["MD2PDF_CONFIG_DIR"] = str(CONFIG)
        # --serve: code-fence-runner emits md2pdflive markers for python fences
        # (and skips the passive frame players); serve_live.py re-runs those
        # fences with real matplotlib widgets at serve time. Not part of the
        # fence cache key: render-only difference, cached runs stay valid.
        # page-layout is injected via -M so --serve works on plain documents
        # (case files usually carry no ```yaml fence; the whiteboard copy does
        # -- same value, no conflict when both are present).
        if args.serve:
            env["MD2PDF_LIVE"] = "1"
            print("[compile.py] --serve: page-layout forced to whiteboard_html "
                  "(live matplotlib fences need the whiteboard shell)")

        # cwd = first input's directory -- compile.bat:160 `cd /d "%INPUT_DIR%"`.
        # The filters resolve relative image/asset/side-effect paths against it.
        cwd = first.parent
        pandoc_inputs = [str(Path(p).resolve()) for p in args.inputs]
        tex_out = work / (first.stem + ".tex")
        # Flag string mirrors compile.bat:185 exactly: yaml_metadata_block is
        # DISABLED (the normalizer handles ```yaml metadata fences itself),
        # simple_tables and raw_tex are disabled per the product decision.
        stage1_cmd = ["pandoc", *pandoc_inputs,
                      "-f", "markdown-yaml_metadata_block-simple_tables-raw_tex",
                      "--lua-filter", str(CONFIG / "markdown-normalizer.lua"),
                      "--lua-filter", str(CONFIG / "code-fence-runner.lua"),
                      "--wrap=none", "--template", str(CONFIG / "custom.tex")]
        if args.serve:
            stage1_cmd[1:1] = ["-M", "page-layout=whiteboard_html"]
        stage1_cmd += ["-o", str(tex_out)]
        r = subprocess.run(stage1_cmd, cwd=str(cwd), env=env)
        if r.returncode != 0 or not tex_out.exists():
            fail("pandoc failed")

        if args.no_render:
            # Test-suite mode: the fences already EXECUTED inside pandoc (the
            # Lua filters run there), and the .tex carries their rendered
            # output -- everything checks 1-5/9 need to assert. Deliver the
            # .tex and skip the TeX toolchain entirely.
            dest = out_dir / (first.stem + ".tex")
            shutil.copy2(tex_out, dest)
            print(f"TEX   : {dest}")
            return

        # Whiteboard detection: custom.tex:91-93 emits "% WHITEBOARD_HTML_LAYOUT"
        # only inside $if(whiteboard_layout)$/$if(whiteboard_html)$, which the
        # template variables (derived from the ```yaml page-layout metadata)
        # set. compile.bat probes the same marker with findstr (:198-200).
        tex_text = tex_out.read_text(encoding="utf-8", errors="replace")
        if "WHITEBOARD_HTML_LAYOUT" in tex_text:
            if shutil.which("texlua") is None or shutil.which("xelatex") is None:
                fail("whiteboard_html layout requires texlua and xelatex on PATH")
            # markmap Tree View + TOC payload (compile.bat:372-394). Both are
            # gated behind MD2PDF_GRAPH_JSON; build_markmap_graph degrades to {}
            # (no tree, no error) when node/node_modules are absent.
            env.update(build_markmap_graph(args.inputs, work, tex_text, env, cwd))
            html_out = whiteboard_html(tex_out, first.stem, work, out_dir, cwd, env, Path(cache))
            print(f"HTML  : {html_out}")
            if args.serve:
                sys.path.insert(0, str(CONFIG))
                import serve_live
                # Blocks until Ctrl+C; the finally below cleans the work dir.
                # Browser auto-open only on a real terminal (same TTY rule as
                # the trust prompt): piped/CI/harness runs stay headless.
                serve_live.serve(html_out, args.port,
                                 auto_open=sys.stdout.isatty())
                return
        else:
            if args.serve:
                fail("--serve requires a page-layout: whiteboard_html document "
                     "(add the ```yaml page-layout fence; see "
                     "documentation/installation-and-usage.md)")
            if shutil.which("xelatex") is None:
                fail("xelatex not found on PATH")
            pdf_out = xelatex_to_pdf(tex_out, first.stem, work, out_dir, cwd, env)
            print(f"PDF   : {pdf_out}")
    finally:
        # Always clean the temp work dir (compile.bat:410/:433 rmdir both
        # paths); --keep-work exists for CI failure triage.
        if args.keep_work:
            print(f"[compile.py] work dir kept: {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    # Error-free contract: a user mistake or unexpected failure prints a clean
    # message and exits 1 -- never a Python traceback that closes the window
    # abruptly. fail()'s SystemExit and Ctrl-C are handled explicitly.
    try:
        main()
    except SystemExit:
        raise
    except KeyboardInterrupt:
        print("\n[compile.py] interrupted.", file=sys.stderr)
        sys.exit(130)
    except Exception as exc:  # last-resort graceful handler (no traceback dump)
        print(f"[compile.py] ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
