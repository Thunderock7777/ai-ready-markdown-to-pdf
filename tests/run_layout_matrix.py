#!/usr/bin/env python3
"""run_layout_matrix.py -- compile every test_caseN.md under all 5 page-layout variants.

Provenance / inputs
-------------------
  * tests/cases/test_case1.md .. test_case9.md are renamed copies of the 9 clean
    files from Agent\\txt_md; tests/cases/manifest.json maps each test_caseN.md
    back to its original filename. (Surrogate-only files were removed first.)
  * The five layout prefixes come from Agent/page-layouts.txt (deduping the
    repeated `page-layout: whiteboard` block) PLUS the "write nothing" variant
    that lets custom.tex fall through to its default A4 layout:
      a4                      -> "" (no prefix -> A4)
      presentation            -> ```yaml / page-layout: presentation
      whiteboard              -> ```yaml / page-layout: whiteboard
      whiteboard_html_cdn     -> ```yaml / page-layout: whiteboard_html + html-assets: cdn
      whiteboard_html_offline -> ```yaml / page-layout: whiteboard_html + html-assets: offline

Design notes
------------
  * markdown-normalizer.lua's apply_page_layout() reads `page-layout` from a
    ```yaml metadata fence (compile.py deliberately disables Pandoc's
    yaml_metadata_block extension), so PREPENDING the fence to a copy of the
    document is exactly how the layout is selected. A4 = no fence at all.
  * Cases are copied from --cases-dir into --work-dir before prepending: in the
    Linux sandbox /repo is root-owned READ-ONLY, so the prefixed files must
    live in a writable tree. Using ONE fixed filename per case inside
    --work-dir keeps compile.py's cwd constant across all 5 variants, so
    code-fence-runner's cache (shared via MD2PDF_CACHE) hits on variants 2..5
    instead of re-executing every code fence five times.
  * A one-time guarded matplotlib import happens BEFORE any fence runs: on a
    cold macOS runner the first import builds the font cache (minutes, far over
    the 30s fence watchdog), so warming it outside any fence prevents every
    Python fence from being killed mid-scan (the 1939db2 failure).
  * Outputs live under <out-dir>/<layout>/test_caseN.{pdf,html} plus a compact
    report.json / summary.txt. The generated documents are NOT uploaded as
    artifacts (9 cases x 5 layouts x 4 OS = 180 full PDFs/HTMLs would be
    hundreds of MB); the report records rc, output path and byte size for
    every compile, and stderr tails for failures.

Usage
-----
  python3 tests/run_layout_matrix.py --cases-dir tests/cases \
      --work-dir "$RUNNER_TEMP/cases" --out-dir artifacts/matrix-macos \
      --cache-dir "$RUNNER_TEMP/md2pdf_cache"
"""

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent          # <repo>/tests
COMPILE_PY = HERE.parent / "compile.py"

# The five variants: name -> (YAML prefix to prepend, expected output suffix).
# Prefixes are verbatim from Agent/page-layouts.txt; the "" entry is the
# "write nothing -> A4" default. Offline vs cdn selects the embedded-resources
# vs MathJax-CDN-only branch in compile.py:whiteboard_html().
LAYOUTS = {
    "a4": ("", ".pdf"),
    "presentation": ("```yaml\npage-layout: presentation\n```\n\n", ".pdf"),
    "whiteboard": ("```yaml\npage-layout: whiteboard\n```\n\n", ".pdf"),
    "whiteboard_html_cdn": (
        "```yaml\npage-layout: whiteboard_html\nhtml-assets: cdn\n```\n\n", ".html"),
    "whiteboard_html_offline": (
        "```yaml\npage-layout: whiteboard_html\nhtml-assets: offline\n```\n\n", ".html"),
}

def warm_matplotlib():
    """Build matplotlib's font cache ONCE, outside any 30s fence watchdog.

    Guarded by ImportError: Linux sandbox images and the Windows host may not
    have matplotlib, in which case PY_TEMPLATE's own guarded import fails fast
    and there is nothing to warm.
    """
    try:
        import matplotlib.font_manager  # noqa: F401 -- import is the warm-up
    except ImportError:
        pass


def tool_inventory():
    """Record the toolchain each OS job actually ran with (for the report)."""
    return {t: (shutil.which(t) is not None) for t in
            ("pandoc", "xelatex", "texlua", "dvisvgm", "python3", "python")}


def main():
    ap = argparse.ArgumentParser(
        description="Compile all test_caseN.md files under all 5 page-layout variants.")
    ap.add_argument("--cases-dir", default=str(HERE / "cases"),
                    help="directory holding the original test_caseN.md files "
                         "(default: <repo>/tests/cases)")
    ap.add_argument("--work-dir", required=True,
                    help="writable directory for the prefixed per-case copies "
                         "(constant cwd -> shared fence cache; /work/cases in sandbox)")
    ap.add_argument("--out-dir", required=True,
                    help="directory for generated PDFs/HTMLs and report.json")
    ap.add_argument("--cache-dir", default=None,
                    help="optional shared MD2PDF_CACHE (set recursively if given)")
    ap.add_argument("--only-case", default=None,
                    help="optional comma-separated case numbers, e.g. 1,8 (debug)")
    ap.add_argument("--only-layout", default=None,
                    help="optional comma-separated layout names (debug)")
    args = ap.parse_args()

    cases_dir = Path(args.cases_dir).resolve()
    work_dir = Path(args.work_dir).resolve()
    out_dir = Path(args.out_dir).resolve()
    work_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Scope = tests/cases/manifest.json, the documented source of truth for the
    # matrix (its "cases" map is exactly the 9 canonical test_caseN.md files the
    # workflow title promises). Globbing test_case*.md instead would silently
    # pull in ANY extra file dropped into tests/cases/ -- notably
    # test_case10.md, the interactive/animation acceptance case, whose
    # `presentation` (16:9 landscape) layout makes macOS xelatex hang for the
    # full 1800s cap (run #44: the only macOS failure; test_case10 a4 /
    # whiteboard / whiteboard_html* all pass there, and every layout passes on
    # Linux + Windows). Keeping the matrix on the manifest restores the 9-case
    # contract; test_case10 stays covered by the local/extension workflows.
    # Falls back to globbing only if the manifest is ever absent.
    manifest_path = cases_dir / "manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        names = sorted(manifest.get("cases", {}).keys(),
                       key=lambda n: int(n.replace("test_case", "").split(".")[0]))
        case_files = [cases_dir / n for n in names if (cases_dir / n).is_file()]
        missing = [n for n in names if not (cases_dir / n).is_file()]
        if missing:
            print(f"ERROR: manifest lists missing case files: {missing}", flush=True)
            sys.exit(2)
        print(f"layout matrix scope: manifest.json ({len(case_files)} cases)", flush=True)
    else:
        case_files = sorted(cases_dir.glob("test_case*.md"),
                            key=lambda p: int(p.stem.replace("test_case", "")))
        print("layout matrix scope: glob test_case*.md (manifest.json absent)", flush=True)
    if not case_files:
        print(f"ERROR: no test_case*.md files in {cases_dir}", flush=True)
        sys.exit(2)
    wanted_cases = set(args.only_case.split(",")) if args.only_case else None
    wanted_layouts = set(args.only_layout.split(",")) if args.only_layout else None

    env = os.environ.copy()
    if args.cache_dir:
        cache_dir = Path(args.cache_dir).resolve()
        # Recursive mkdir (report 9.2): filters expect the cache dir to exist
        # before pandoc's Lua make_directory / side-effect machinery starts.
        cache_dir.mkdir(parents=True, exist_ok=True)
        env["MD2PDF_CACHE"] = str(cache_dir)

    inventory = {"platform": platform.system(), "release": platform.release(),
                 "python": sys.version.split()[0], "tools": tool_inventory(),
                 "cases": [p.name for p in case_files],
                 "layouts": [k for k in LAYOUTS
                             if not wanted_layouts or k in wanted_layouts]}
    print("layout matrix: " + json.dumps(inventory, sort_keys=True), flush=True)

    # Warm the font cache BEFORE any subprocess/fence starts (see docstring).
    warm_matplotlib()

    results = []
    t_all = time.time()
    for src in case_files:
        num = src.stem.replace("test_case", "")
        if wanted_cases and num not in wanted_cases:
            continue
        # Read the pristine case once; errors="replace" keeps odd source bytes
        # from killing the whole matrix (the compiler reports real failures).
        base_text = src.read_text(encoding="utf-8", errors="replace")
        dst = work_dir / f"test_case{num}.md"

        for layout, (prefix, expected_suffix) in LAYOUTS.items():
            if wanted_layouts and layout not in wanted_layouts:
                continue
            # Fixed dst path + constant cwd -> code-fence cache reuse.
            dst.write_text(prefix + base_text, encoding="utf-8")
            case_out = out_dir / layout / f"test_case{num}"
            case_out.mkdir(parents=True, exist_ok=True)
            t0 = time.time()
            try:
                # sys.executable is the concrete python.exe / python3 binary
                # behind `py -3` on Windows or `python3` on POSIX.
                r = subprocess.run(
                    [sys.executable, str(COMPILE_PY), str(dst),
                     "--out-dir", str(case_out)],
                    cwd=str(work_dir), env=env,
                    capture_output=True, text=True, errors="replace",
                    timeout=1800)
                rc, err = r.returncode, (r.stderr or "")
            except subprocess.TimeoutExpired:
                rc, err = -1, "compile.py exceeded 1800s"
            dt = time.time() - t0
            expected = case_out / f"test_case{num}{expected_suffix}"
            size = expected.stat().st_size if expected.is_file() else 0
            ok = rc == 0 and size > 0
            # Surface compile.py's honest missing-resource notification OR the
            # first real TeX error line in BOTH the CI log and report.json (the
            # new "error" field). Two format traps made the old grep miss every
            # failure (verified against a synthetic -file-line-error compile):
            #   * compile.py's fail() prefixes the whole message with
            #     "[compile.py] ERROR: ", so the MISSING TEX marker sits
            #     MID-line, never at the start -> match with `in`, not startswith.
            #   * compile.py passes -file-line-error, so TeX errors render as
            #     "path/file.tex:12: Undefined control sequence." with NO leading
            #     "! " -> a startswith("! ") grep misses them. compile.bat's own
            #     :PDF_FAILED grep (compile.bat:287) is the proven pattern --
            #     \.tex:<digits>: OR ^! -- mirrored here (broadened to any TeX
            #     file extension). Without this the real cause hides behind the
            #     -vv xdvipdfmx font dump that fills stderr_tail.
            err_lines = err.splitlines()
            notice = next((ln.strip() for ln in err_lines
                           if "MISSING TEX RESOURCE:" in ln), "")
            tex_err = next((ln.strip() for ln in err_lines
                            if ln.startswith("! ")
                            or re.search(r"\.[A-Za-z]{2,5}:\d+: ", ln)), "")
            bang = notice or tex_err
            results.append({
                "case": src.name, "layout": layout, "ok": ok, "rc": rc,
                "expected_output": expected.name, "bytes": size,
                "seconds": round(dt, 2),
                "error": "" if ok else bang,
                "stderr_tail": "" if ok else err[-2000:],
            })
            print(f"[{'PASS' if ok else 'FAIL'}] {src.name} / {layout} "
                  f"rc={rc} {expected.name}={size}B {dt:.1f}s"
                  + ("" if ok else f" err={bang or err[-400:]}"), flush=True)

    passed = sum(1 for x in results if x["ok"])
    failed = len(results) - passed
    report = {"inventory": inventory, "passed": passed, "failed": failed,
              "total": len(results), "wall_seconds": round(time.time() - t_all, 2),
              "results": results}
    (out_dir / "report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    summary = (f"==== {passed} passed, {failed} failed of {len(results)} "
               f"({inventory['platform']}, {round(time.time() - t_all, 1)}s) ====\n")
    (out_dir / "summary.txt").write_text(summary, encoding="utf-8")
    print(summary, flush=True)
    if failed:
        print("FAILED: " + ", ".join(
            f"{x['case']}/{x['layout']}" for x in results if not x["ok"]), flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
