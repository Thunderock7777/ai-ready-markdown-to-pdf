#!/usr/bin/env python3
"""verify_extension.py -- test suite for the Whiteboard HTML Preview VS Code
extension (vscode-extension/).

Covers the extension-SPECIFIC surface that the render-pipeline suites
(test-os / layout-matrix / human-sim) do not: packaging metadata, the
cross-platform installer, the .bat shim, and the three patches that keep the
webview preview in sync with this repo's current config/ (forced
page-layout=whiteboard_html, the Mermaid data-URI wrapper replacement, and the
older bare-PDF-embed fallback).

Every check is stdlib-only and dependency-light: node/pandoc are used when
present and skipped loudly when not, so the suite runs green on bare CI
runners. Exits non-zero if any single assertion breaks.

Usage:
    python3 tests/verify_extension.py [--ext-dir vscode-extension]
"""

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent          # <repo>/tests
ROOT = HERE.parent                               # repo root
REPO_CONFIG = ROOT / "config"

FAILURES = []
PASSES = 0
SKIPS = 0


def report(name, ok, detail=""):
    global PASSES
    if ok:
        PASSES += 1
    else:
        FAILURES.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail else ""),
          flush=True)


def skip(name, why):
    global SKIPS
    SKIPS += 1
    print(f"[SKIP] {name} -- {why}", flush=True)


def have(tool):
    return shutil.which(tool) is not None


# ---------------------------------------------------------------------------
# 1. package.json -- packaging metadata the VS Code loader depends on
# ---------------------------------------------------------------------------
def check_package_json(ext_dir):
    pkg_path = ext_dir / "package.json"
    if not pkg_path.is_file():
        report("package.json exists", False, f"missing {pkg_path}")
        return None
    try:
        pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 -- surface any parse error verbatim
        report("package.json is valid JSON", False, str(exc))
        return None
    report("package.json is valid JSON", True)

    missing = [k for k in ("name", "publisher", "version", "main", "engines")
               if not pkg.get(k)]
    report("package.json required fields (name/publisher/version/main/engines)",
           not missing, f"missing: {missing}" if missing else "")

    main = pkg.get("main", "")
    main_file = ext_dir / main.lstrip("./")
    report("package.json main entry point exists", main_file.is_file(),
           f"{main} -> {main_file}")

    # Every contributed command must have a matching activation event, or the
    # command is unreachable until some other activation fires.
    commands = {c["command"] for c in pkg.get("contributes", {}).get("commands", [])}
    events = set(pkg.get("activationEvents", []))
    uncovered = sorted(c for c in commands if f"onCommand:{c}" not in events)
    report("every contributed command has an activationEvent", not uncovered,
           f"uncovered: {uncovered}" if uncovered else f"{len(commands)} commands")
    return pkg


# ---------------------------------------------------------------------------
# 2. extension.js -- syntax + the three sync patches
# ---------------------------------------------------------------------------
def check_extension_js(ext_dir):
    js = ext_dir / "extension.js"
    if not js.is_file():
        report("extension.js exists", False, f"missing {js}")
        return
    report("extension.js exists", True)

    if have("node"):
        r = subprocess.run(["node", "--check", str(js)],
                           capture_output=True, text=True, errors="replace")
        report("extension.js passes node --check", r.returncode == 0,
               (r.stderr or "").strip()[-300:])
    else:
        skip("extension.js node --check", "node not on PATH")

    src = js.read_text(encoding="utf-8", errors="replace")
    # Patch 1: force whiteboard_html so plain case files preview without a yaml
    # fence (mirrors compile.py --serve's -M injection).
    report("patch: -M page-layout=whiteboard_html injected",
           "'page-layout=whiteboard_html'" in src or '"page-layout=whiteboard_html"' in src)
    # Patch 2: Mermaid replacement matches the current aspect-ratio data-URI
    # wrapper html-collapsible-boxes.lua emits (webviews cannot render PDFs).
    report("patch: Mermaid data-URI wrapper replacement present",
           "data:application\\/pdf;base64" in src or "data:application/pdf;base64" in src)
    # Patch 3: the older bare <embed src="...fence_*.pdf"> fallback still works.
    report("patch: bare Mermaid PDF embed fallback present",
           "fence_[^\"']*\\.pdf" in src)

    # Functional check of transformHtmlForWebview: the webview MUST link
    # latex.css even when the word appears only inside wb-viewer.js comments,
    # and MUST hide browser-only viewer overlays (see extension_webview_probe.js).
    probe = HERE / "extension_webview_probe.js"
    if have("node") and probe.is_file():
        r = subprocess.run(["node", str(probe)],
                           capture_output=True, text=True, errors="replace")
        report("transformHtmlForWebview links latex.css and hides browser chrome",
               r.returncode == 0, (r.stderr or "").strip()[-300:])
    elif not probe.is_file():
        report("extension_webview_probe.js exists", False, f"missing {probe}")
    else:
        skip("transformHtmlForWebview functional probe", "node not on PATH")

    # Brutal fault-injection suite (T1-T10: PATH, setup dispatch, hostile repo/
    # cache, config fallback, HTTPS faults, races, XSS, Mermaid, CSP).
    brutal = HERE / "extension_brutal.test.js"
    if have("node") and brutal.is_file():
        r = subprocess.run(["node", "--test", str(brutal)],
                           capture_output=True, text=True, errors="replace")
        report("brutal fault-injection suite (T1-T10)", r.returncode == 0,
               (r.stderr or r.stdout or "").strip()[-600:])
    elif not brutal.is_file():
        report("extension_brutal.test.js exists", False, f"missing {brutal}")
    else:
        skip("brutal fault-injection suite", "node not on PATH")


# ---------------------------------------------------------------------------
# 3. install_vscode_extension.py -- the cross-platform installer
# ---------------------------------------------------------------------------
def run_installer(script, extra=(), cwd=None):
    return subprocess.run(
        [sys.executable, str(script), *extra],
        capture_output=True, text=True, errors="replace",
        cwd=str(cwd) if cwd else None)


def check_installer(ext_dir):
    script = ext_dir / "install_vscode_extension.py"
    if not script.is_file():
        report("install_vscode_extension.py exists", False, f"missing {script}")
        return
    report("install_vscode_extension.py exists", True)

    # Dry run must succeed and name a source + target without writing anything.
    r = run_installer(script, ["--dry-run"])
    ok = r.returncode == 0 and "Source :" in r.stdout and "Target :" in r.stdout
    report("installer --dry-run exits 0 and prints Source/Target", ok,
           (r.stderr or "").strip()[-300:] if not ok else "")

    with tempfile.TemporaryDirectory(prefix="wbext-install-") as tmp:
        dest_root = Path(tmp)
        r = run_installer(script, ["--extensions-dir", str(dest_root)])
        report("installer isolated install exits 0", r.returncode == 0,
               (r.stderr or "").strip()[-300:])
        if r.returncode != 0:
            return

        # Folder name is derived from package.json (publisher.name-version).
        folders = [p for p in dest_root.iterdir() if p.is_dir()]
        report("installer created exactly one extension folder", len(folders) == 1,
               f"found: {[p.name for p in folders]}")
        if len(folders) != 1:
            return
        dest = folders[0]
        report("installer folder name matches publisher.name-version",
               dest.name == "thunderock7777.whiteboard-html-preview-1.0.0",
               dest.name)

        # The files a working install needs (root trio + core config the
        # extension loads at runtime).
        required = [
            "package.json", "extension.js", "README.md",
            os.path.join("config", "markdown-normalizer.lua"),
            os.path.join("config", "code-fence-runner.lua"),
            os.path.join("config", "custom.tex"),
            os.path.join("config", "wb-viewer.js"),
            os.path.join("config", "markmap", "build-graph.js"),
        ]
        absent = [rel for rel in required if not (dest / rel).is_file()]
        report("installer copied all required files", not absent,
               f"missing: {absent}" if absent else f"{len(required)} files")

        # The installed extension.js must be byte-identical to the source.
        src_js = ext_dir / "extension.js"
        dst_js = dest / "extension.js"
        identical = (dst_js.is_file() and src_js.is_file()
                     and dst_js.read_bytes() == src_js.read_bytes())
        report("installed extension.js byte-identical to source", identical)

        # --keep-cache must preserve a pre-existing md2pdf_cache.
        cache = dest / "md2pdf_cache"
        cache.mkdir(parents=True, exist_ok=True)
        (cache / "marker.txt").write_text("keepme", encoding="utf-8")
        r = run_installer(script, ["--extensions-dir", str(dest_root), "--keep-cache"])
        preserved = r.returncode == 0 and (cache / "marker.txt").is_file()
        report("installer --keep-cache preserves md2pdf_cache", preserved,
               (r.stderr or "").strip()[-200:] if not preserved else "")


# ---------------------------------------------------------------------------
# 4. install-vscode-extension.bat -- Windows cmd shim (Windows-only)
# ---------------------------------------------------------------------------
def check_bat_shim(ext_dir):
    bat = ext_dir / "install-vscode-extension.bat"
    if not bat.is_file():
        report("install-vscode-extension.bat exists", False, f"missing {bat}")
        return
    report("install-vscode-extension.bat exists", True)
    # CRLF line endings are mandatory for strict cmd compatibility.
    raw = bat.read_bytes()
    crlf = raw.count(b"\r\n")
    bare_lf = raw.count(b"\n") - crlf
    report("install-vscode-extension.bat uses CRLF endings",
           crlf > 0 and bare_lf == 0, f"CRLF={crlf} bare-LF={bare_lf}")
    if platform.system() != "Windows":
        skip("install-vscode-extension.bat runs under cmd", "non-Windows host")
        return
    r = subprocess.run(["cmd", "/c", str(bat), "--dry-run"],
                       capture_output=True, text=True, errors="replace")
    report("install-vscode-extension.bat --dry-run exits 0 via cmd",
           r.returncode == 0, (r.stdout or r.stderr or "").strip()[-300:])


# ---------------------------------------------------------------------------
# 5. bundled config completeness -- what the installer copies from config/
# ---------------------------------------------------------------------------
def check_config_bundle():
    if not REPO_CONFIG.is_dir():
        skip("repo config/ bundle completeness", f"{REPO_CONFIG} absent")
        return
    required = [
        "markdown-normalizer.lua", "code-fence-runner.lua",
        "html-collapsible-boxes.lua", "tex-to-html-preprocessor.lua",
        "error-annotator.lua", "graph-markdown-extractor.lua",
        "custom.tex", "latex.css", "wb-viewer.js",
        os.path.join("markmap", "build-graph.js"),
    ]
    absent = [rel for rel in required if not (REPO_CONFIG / rel).is_file()]
    report("repo config/ has every file the installer bundles", not absent,
           f"missing: {absent}" if absent else f"{len(required)} files")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ext-dir", default=str(ROOT / "vscode-extension"),
                    help="extension source folder (default: <repo>/vscode-extension)")
    args = ap.parse_args()
    ext_dir = Path(args.ext_dir).resolve()
    if not ext_dir.is_dir():
        print(f"ERROR: extension folder not found: {ext_dir}", file=sys.stderr)
        return 2

    print(f"=== Whiteboard HTML Preview extension suite ({ext_dir}) ===", flush=True)
    check_package_json(ext_dir)
    check_extension_js(ext_dir)
    check_installer(ext_dir)
    check_bat_shim(ext_dir)
    check_config_bundle()

    print(f"\n==== {PASSES} passed, {len(FAILURES)} failed, {SKIPS} skipped ====",
          flush=True)
    if FAILURES:
        print("FAILED: " + ", ".join(FAILURES), flush=True)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())