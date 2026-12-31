#!/usr/bin/env python3
"""setup.py -- one-time, cross-platform prerequisite installer for the
Markdown -> PDF/HTML toolchain on the `test-os-independence` branch.

Why this exists
---------------
This branch intentionally removed auto-install from the runtime:
`config/resolve_tex.py` is deleted, and `compile.py` emits an honest
`[compile.py] MISSING TEX RESOURCE` notice instead of installing packages
mid-compile. All installation moved into CI jobs and prebuilt Docker images.
That makes CI hermetic, but leaves a brand-new user with no single command to
prepare a native host. THIS script fills that gap as an explicit, separate,
one-time setup step -- it is NEVER invoked by compile.py or any Lua filter.

What it installs (mirrors .github/workflows/layout-matrix.yml and
docker/Dockerfile.{debian,alpine}, so local output matches CI):
  1. Pandoc 3.11 (pinned to the dev host / CI Windows+macOS version), into a
     user-local tool directory -- no admin rights required.
  2. TinyTeX (full prebuilt bundle from rstudio/tinytex-releases, discovered
     via the GitHub API so no version is hardcoded) if xelatex is absent,
     plus the explicit union of CI's tlmgr package lists and fmtutil-sys --all.
  3. Python modules numpy, matplotlib, scipy (used by python fences), plus a
     one-time matplotlib font-cache warm-up (avoids the 30s fence watchdog
     dying on a cold first import -- the local checkS failure we observed).
  4. Node.js presence check, global @mermaid-js/mermaid-cli (mmdc), and
     `npm install` in config/markmap (Tree View + TOC deps; gitignored).
  5. macOS CoreText fonts: FandolSong OTF + Noto Sans TTF into ~/Library/Fonts
     (user-local, no sudo). CoreText resolves family names ONLY from system /
     user font directories, not the TeX tree -- see commit 887c7ba and the
     FandolSong note in layout-matrix.yml.

Modes
-----
  py -3 setup.py            install missing prerequisites (idempotent)
  py -3 setup.py --check    read-only status report; exit 1 if incomplete
  py -3 setup.py --dry-run  print the exact plan without installing anything
  py -3 setup.py --yes      skip the interactive confirmation prompt

Standard library only. Safe to re-run. Never modifies compile.py, custom.tex,
Lua filters, or any tracked CI/workflow file.
"""

import argparse
import json
import lzma
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

# ---------------------------------------------------------------------------
# Constants -- kept in sync with .github/workflows/layout-matrix.yml and
# docker/Dockerfile.{debian,alpine}. Update those together if custom.tex gains
# a new mandatory \usepackage.
# ---------------------------------------------------------------------------
BRANCH = "test-os-independence"
PANDOC_VERSION = "3.11"
TINYTEX_RELEASES_API = "https://api.github.com/repos/rstudio/tinytex-releases/releases/latest"
FANDOLSONG_URL = (
    "https://raw.githubusercontent.com/Yixf-Self/fandol-fonts/master/"
    "FandolSong-Regular/FandolSong-Regular.otf"
)

# Explicit union of the Windows tlmgr list (layout-matrix.yml), the macOS
# tlmgr list (layout-matrix.yml), and ARG TL_PACKAGES (both Dockerfiles).
# On the full TinyTeX bundle most of these are already installed -> no-ops.
TL_PACKAGES = (
    "amsmath", "amssymb", "amsthm", "bm", "fontspec", "xcolor",
    "etoolbox", "microtype", "parskip", "babel-english", "geometry",
    "fancyhdr", "graphics", "tools", "caption", "float",
    "hyperref", "bookmark", "xparse", "environ", "refcount",
    "makeidx", "iftex", "ifluatex", "verbatim",
    "mathtools", "placeins", "tcolorbox", "tikzfill", "pdfcol",
    "pgfplots", "circuitikz", "physics", "siunitx", "cancel",
    "mhchem", "chemfig", "listings", "enumitem", "adjustbox",
    "booktabs", "multirow", "footnotehyper", "newunicodechar",
    "xurl", "fvextra", "algorithm", "algpseudocode", "subcaption",
    "zref", "pgfplotstable", "tikz-cd", "dvisvgm",
    "collection-fontsrecommended", "noto", "dejavu", "gnu-freefont",
)

# Files whose presence proves TeX completeness (custom.tex's mandatory set;
# the same four files layout-matrix.yml gates on after tlmgr install).
TL_GATE_FILES = (
    "siunitx.sty", "tikzfill.image.sty", "pdfcol.sty", "hyperref.sty",
    "bookmark.sty", "mathtools.sty", "placeins.sty", "newunicodechar.sty",
    "pgfplots.sty",
)

# Pinned Pandoc 3.11 binaries (verified 200 OK; matches CI's native jobs).
PANDOC_ASSETS = {
    ("Windows", "amd64"): "pandoc-3.11-windows-x86_64.zip",
    ("Darwin", "x86_64"): "pandoc-3.11-x86_64-macOS.zip",
    ("Darwin", "arm64"): "pandoc-3.11-arm64-macOS.zip",
    ("Linux", "x86_64"): "pandoc-3.11-linux-amd64.tar.gz",
    ("Linux", "aarch64"): "pandoc-3.11-linux-arm64.tar.gz",
}

REPO = Path(__file__).resolve().parent
HOME = Path.home()
if platform.system() == "Windows":
    USER_DATA = Path(os.environ.get("LOCALAPPDATA", str(HOME / "AppData" / "Local"))) / "Programs" / "md2pdf"
else:
    USER_DATA = HOME / ".local" / "share" / "md2pdf"

# Module-level runtime state, set once in main().
DRY_RUN = False
PATH_EXTRAS = []  # directories prepended to os.environ["PATH"] after installs


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------
def log(msg):
    print(f"[setup.py] {msg}", flush=True)


def extend_path():
    """Prepend installed user-local binaries to PATH for this process only."""
    for d in reversed(PATH_EXTRAS):
        cur = os.environ.get("PATH", "")
        if str(d).lower() not in cur.lower().split(os.pathsep):
            os.environ["PATH"] = str(d) + os.pathsep + cur


def run(cmd, *, check=False, capture=False, read_only=False):
    """Run a command, honouring --dry-run; return CompletedProcess or None.

    `read_only=True` marks pure inspection commands (--version, kpsewhich,
    import probes) that are safe to execute even in --dry-run so the plan
    is based on real host state rather than guesses.
    """
    extend_path()
    printable = " ".join(str(c) for c in cmd)
    if DRY_RUN and not read_only:
        print(f"  [dry-run] {printable}", flush=True)
        return None
    log(f"run: {printable}")
    try:
        return subprocess.run(
            [str(c) for c in cmd],
            check=check, text=True, errors="replace",
            stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.STDOUT if capture else None,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        log(f"command failed ({printable}): {exc}")
        return None


def which(name):
    """shutil.which with our user-local PATH extras included."""
    extend_path()
    return shutil.which(name)


def download(url, dest, *, retries=3):
    """Download a URL to dest with retries; raise on final failure."""
    if DRY_RUN:
        print(f"  [dry-run] download {url} -> {dest}", flush=True)
        return None
    dest.parent.mkdir(parents=True, exist_ok=True)
    last = None
    for attempt in range(1, retries + 1):
        try:
            log(f"download ({attempt}/{retries}): {url}")
            req = urllib.request.Request(url, headers={"User-Agent": f"md2pdf-setup-{BRANCH}"})
            with urllib.request.urlopen(req, timeout=180) as resp, open(dest, "wb") as fh:
                shutil.copyfileobj(resp, fh)
            return dest
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
            log(f"download attempt {attempt} failed: {exc}")
            if dest.exists():
                dest.unlink()
            time.sleep(5)
    raise RuntimeError(f"could not download {url}: {last}")


def extract_archive(archive, target):
    """Extract .zip / .tar.gz / .tar.xz / .tar.gz archive into target."""
    if DRY_RUN:
        print(f"  [dry-run] extract {archive} -> {target}", flush=True)
        return
    target.mkdir(parents=True, exist_ok=True)
    name = archive.name.lower()
    if name.endswith(".zip"):
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(target)
    elif name.endswith((".tar.gz", ".tgz", ".tar.xz", ".tar")):
        # lzma is imported so .tar.xz works on every Python build.
        with tarfile.open(archive, "r:*") as tf:
            tf.extractall(target)
    else:
        raise RuntimeError(f"unsupported archive format: {archive}")
    log(f"extracted to {target}")


def first_version_line(cmd):
    """Return the first line of a `--version` command, or None."""
    r = run(cmd, capture=True, read_only=True)
    if not r or r.returncode != 0:
        return None
    return (r.stdout or "").strip().splitlines()[0] if (r.stdout or "").strip() else None


def kpsewhich(file_name):
    """Return the path to a TeX file via kpsewhich, or None."""
    exe = which("kpsewhich")
    if not exe:
        return None
    r = run([exe, file_name], capture=True, read_only=True)
    if not r or r.returncode != 0:
        return None
    out = (r.stdout or "").strip()
    return out or None


# ---------------------------------------------------------------------------
# 1. Pandoc (pinned 3.11)
# ---------------------------------------------------------------------------
def pandoc_version_ok(ver):
    """Accept Pandoc >= 3.11 (CI pins 3.11 on Debian/Windows/macOS, 3.14 on
    Alpine). Fresh installs still fetch the pinned 3.11 binary."""
    if not ver:
        return False
    m = re.search(r"pandoc\s+(\d+)\.(\d+)", ver)
    if not m:
        return PANDOC_VERSION in ver
    return (int(m.group(1)), int(m.group(2))) >= (3, 11)


def pandoc_status():
    exe = which("pandoc")
    ver = first_version_line([exe, "--version"]) if exe else None
    return exe, ver


def ensure_pandoc():
    exe, ver = pandoc_status()
    if exe and pandoc_version_ok(ver):
        log(f"Pandoc OK (>= {PANDOC_VERSION}): {ver} ({exe})")
        return True
    if exe:
        log(f"Pandoc present but older than {PANDOC_VERSION}: {ver} ({exe}) -- installing pinned 3.11")
    sys_name, arch = platform.system(), platform.machine().lower()
    asset = PANDOC_ASSETS.get((sys_name, arch))
    if not asset:
        log(f"no pinned Pandoc 3.11 binary for {sys_name}/{arch}; install manually from https://pandoc.org/installing.html")
        return False
    url = f"https://github.com/jgm/pandoc/releases/download/{PANDOC_VERSION}/{asset}"
    dst = USER_DATA / "downloads" / asset
    download(url, dst)
    target = USER_DATA / f"pandoc-{PANDOC_VERSION}"
    extract_archive(dst, target)
    # Archives wrap binaries in a single top-level `pandoc-3.11/` directory.
    bin_dir = next((p for p in target.rglob("pandoc.exe" if sys_name == "Windows" else "pandoc") if p.is_file()), None)
    if bin_dir:
        PATH_EXTRAS.append(str(bin_dir.parent))
    elif not DRY_RUN:
        log(f"could not locate pandoc binary under {target}")
        return False
    log(f"Pandoc {PANDOC_VERSION} installed at {bin_dir if bin_dir else target}")
    return True


# ---------------------------------------------------------------------------
# 2. TinyTeX + explicit tlmgr package list (no auto-install at runtime)
# ---------------------------------------------------------------------------
def tinytex_asset_url():
    """Ask GitHub for the latest rstudio/tinytex-releases asset for this host."""
    req = urllib.request.Request(TINYTEX_RELEASES_API,
                                 headers={"User-Agent": f"md2pdf-setup-{BRANCH}"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        release = json.load(resp)
    sys_name, arch = platform.system(), platform.machine().lower()
    assets = [a["name"] for a in release.get("assets", [])]
    if sys_name == "Windows":
        # The plain .zip (full TinyTeX) extracts uniformly with stdlib zipfile;
        # the .exe installer would need silent-install flags per NSIS/7z.
        matches = [a for a in assets if a.startswith("TinyTeX-v") and a.endswith(".zip")]
    elif sys_name == "Darwin":
        matches = [a for a in assets if a.startswith("TinyTeX-1-darwin-") and a.endswith(".tar.xz")]
    elif sys_name == "Linux":
        musl = "musl" in platform.libc_ver()[0].lower() or _is_musl()
        arch_tag = "arm64" if arch in ("aarch64", "arm64") else "x86_64"
        prefix = f"TinyTeX-1-linux{'musl-' if musl else ''}-{arch_tag}-"
        matches = [a for a in assets if a.startswith(prefix) and a.endswith(".tar.xz")]
    else:
        matches = []
    if not matches:
        raise RuntimeError(f"no TinyTeX asset found for {sys_name}/{arch}")
    name = sorted(matches)[-1]
    return next(a["browser_download_url"] for a in release["assets"] if a["name"] == name), name


def _is_musl():
    """Best-effort musl detection on Linux (Alpine)."""
    return Path("/lib/ld-musl-x86_64.so.1").exists() or Path("/lib/ld-musl-aarch64.so.1").exists()


def add_tinytex_bin(target):
    """Prepend TinyTeX/bin/<platform> to PATH for this process.

    rstudio/tinytex-releases Unix archives use a LEADING-DOT root `.TinyTeX/`
    with `bin/<platform>/xelatex` (verified on
    TinyTeX-1-linux-x86_64-v2026.12.04.tar.xz); other distributions use
    `TinyTeX/`. Probe both plus a direct `bin/` fallback.
    """
    for root in (target / ".TinyTeX", target / "TinyTeX", target):
        bin_root = root / "bin"
        if bin_root.is_dir():
            subdirs = [p for p in bin_root.iterdir() if p.is_dir()]
            if subdirs:
                PATH_EXTRAS.append(str(subdirs[0]))
                return


def ensure_tinytex():
    xelatex = which("xelatex")
    if not xelatex:
        log("XeLaTeX not found -- installing user-local TinyTeX (full prebuilt bundle).")
        url, name = tinytex_asset_url() if not DRY_RUN else ("(GitHub API: TinyTeX latest)", "TinyTeX")
        dst = USER_DATA / "downloads" / name
        download(url, dst)
        extract_archive(dst, USER_DATA)
        add_tinytex_bin(USER_DATA)
        xelatex = which("xelatex")
        if not xelatex and not DRY_RUN:
            log("XeLaTeX still not on PATH after TinyTeX extraction.")
            return False
    else:
        log(f"XeLaTeX OK: {xelatex}")

    tlmgr = which("tlmgr")
    if not tlmgr:
        log("tlmgr not found (MiKTeX or restricted TeX tree?); cannot enforce the CI package list.")
        log("  Install the missing packages via your distribution's package manager.")
        return False
    # tlmgr update --self is mandatory: a stale tlmgr refuses installs
    # (documented in Dockerfile.debian:72-76).
    run([tlmgr, "update", "--self"])
    run([tlmgr, "install", *TL_PACKAGES])
    fmtutil = which("fmtutil-sys")
    if fmtutil:
        run([fmtutil, "--all"])
    missing = [f for f in TL_GATE_FILES if not kpsewhich(f)]
    if not which("dvisvgm"):
        missing.append("dvisvgm (executable)")
    if missing and not DRY_RUN:
        log(f"MISSING TEX RESOURCE: {', '.join(missing)}")
        return False
    log("TeX package gate OK")
    return True


# ---------------------------------------------------------------------------
# 3. Python modules + matplotlib font cache warm-up
# ---------------------------------------------------------------------------
def python_exe():
    if platform.system() == "Windows":
        return which("py") or which("python") or which("python3")
    return which("python3") or which("python")


def ensure_python():
    py = python_exe()
    if not py:
        log("Python not found. Install Python 3.10+ (Windows: winget install Python.Python.3.12; "
            "macOS: brew install python@3; Linux: your distro's python3).")
        return False
    # Use `py -3` on Windows so the launcher picks the registered 3.x runtime.
    base = [py, "-3"] if Path(py).name.lower() == "py.exe" else [py]
    ver = first_version_line(base + ["--version"]) or "(version unknown)"
    log(f"Python OK: {ver} ({py})")

    # Check the three modules CI installs; importlib avoids shell quoting.
    probe = "import importlib.util; print(' '.join(m for m in ('numpy','matplotlib','scipy') if importlib.util.find_spec(m) is None))"
    r = run(base + ["-c", probe], capture=True, read_only=True)
    missing = (r.stdout or "").strip().split() if (r and r.returncode == 0) else ["numpy", "matplotlib", "scipy"]
    if missing:
        if platform.system() == "Windows":
            pip_cmd = base + ["-m", "pip", "install", *missing]
        else:
            pip_cmd = base + ["-m", "pip", "install", "--user", *missing]
        r = run(pip_cmd)
        if r and r.returncode != 0 and platform.system() != "Windows":
            # PEP 668 (externally-managed Python on modern Linux): use a venv
            # under USER_DATA instead of --break-system-packages.
            venv = USER_DATA / "venv"
            run(base + ["-m", "venv", str(venv)])
            vpy = venv / "bin" / "python"
            if vpy.is_file():
                PATH_EXTRAS.append(str(vpy.parent))
                run([vpy, "-m", "pip", "install", *missing])
                log(f"Activated local venv for this session; persist with: export PATH=\"{vpy.parent}:$PATH\"")
        r = run(base + ["-c", probe], capture=True, read_only=True)
        still = (r.stdout or "").strip().split() if (r and r.returncode == 0) else []
        if still and not DRY_RUN:
            log(f"Python modules still missing: {', '.join(still)}")
            return False
    # Warm the font cache once so the FIRST python fence cannot trip the 30s
    # watchdog while scanning system fonts (empirically seen on cold Debian).
    run(base + ["-c", "import matplotlib.font_manager"], capture=True)
    return True


# ---------------------------------------------------------------------------
# 4. Node / mermaid-cli / markmap Tree View deps
# ---------------------------------------------------------------------------
def npm_install(cmd, *, attempts=4):
    """npm treats a transitive 404 as fatal and never retries; mirror CI."""
    for i in range(1, attempts + 1):
        r = run(cmd)
        if r is None or r.returncode == 0:
            return True
        log(f"npm attempt {i}/{attempts} failed; retrying in 20s")
        if i < attempts:
            time.sleep(20)
    return False


def ensure_node():
    node, npm = which("node"), which("npm")
    if not node or not npm:
        sys_name = platform.system()
        hint = {
            "Windows": "winget install --exact --id OpenJS.NodeJS.LTS",
            "Darwin": "brew install node",
            "Linux": "install nodejs + npm via your distro (Node >=20 for current mermaid-cli)",
        }.get(sys_name, "install Node.js 22 LTS and npm")
        log(f"Node/npm not found (mmdc + Tree View need them). Install: {hint}")
        return False
    log(f"Node/npm OK: {first_version_line([node, '--version'])} / {first_version_line([npm, '--version'])}")

    # Global npm installs into the system prefix need root on GitHub's
    # ubuntu-latest (/usr/local/lib/node_modules is root-owned). Redirect -g
    # to a user-local prefix and prepend its bin dir -- no sudo required.
    npm_prefix = USER_DATA / "npm-global"
    npm_prefix.mkdir(parents=True, exist_ok=True)
    os.environ["npm_config_prefix"] = str(npm_prefix)
    # Windows npm puts .cmd shims directly in the prefix root; POSIX puts them
    # in <prefix>/bin (verified on windows-latest and ubuntu-latest).
    PATH_EXTRAS.append(str(npm_prefix if platform.system() == "Windows" else npm_prefix / "bin"))
    extend_path()

    mmdc = which("mmdc")
    if not mmdc:
        # Pass the RESOLVED npm path (npm.CMD on Windows), not bare "npm" --
        # Windows CreateProcess does not search PATHEXT for .CMD scripts.
        if not npm_install([npm, "install", "-g", "@mermaid-js/mermaid-cli"]):
            log("mermaid-cli install failed; ```mermaid fences will not render.")
            return False
        mmdc = which("mmdc")
        if not mmdc and not DRY_RUN:
            log("mmdc not on PATH after global install; reopen your terminal.")
            return False
    log(f"mermaid-cli OK: {mmdc}")

    mm_view = REPO / "config" / "markmap" / "node_modules" / "markmap-view" / "dist" / "browser" / "index.js"
    if not mm_view.is_file():
        if not npm_install([npm, "--prefix", str(REPO / "config" / "markmap"),
                            "install", "--no-audit", "--no-fund"]):
            log("markmap npm install failed; Tree View + TOC will be absent.")
            return False
    log(f"markmap Tree View deps OK: {mm_view}")
    return True


# ---------------------------------------------------------------------------
# 5. macOS CoreText fonts (user-local, no sudo)
# ---------------------------------------------------------------------------
def ensure_macos_fonts():
    if platform.system() != "Darwin":
        return True
    fonts = HOME / "Library" / "Fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    fandol = fonts / "FandolSong-Regular.otf"
    if not fandol.is_file():
        download(FANDOLSONG_URL, fandol)
        log(f"FandolSong installed: {fandol}")
    # Noto Sans is installed by tlmgr into the TeX tree, which CoreText cannot
    # see; copy the TTF into ~/Library/Fonts so \newfontfamily{Noto Sans} works
    # (test_case2.md:238; same fix as CI commit 887c7ba, without requiring sudo).
    noto = fonts / "NotoSans-Regular.ttf"
    if not noto.is_file():
        src = kpsewhich("NotoSans-Regular.ttf")
        if src and not DRY_RUN:
            shutil.copy2(src, noto)
            log(f"Noto Sans registered for CoreText: {noto}")
        elif not src:
            log("NotoSans-Regular.ttf not found in TeX tree; cannot register for CoreText.")
            return False
    return True


# ---------------------------------------------------------------------------
# Read-only status report (--check)
# ---------------------------------------------------------------------------
def check_all():
    """Print a read-only prerequisite report; return True if all required pass."""
    ok = True
    log(f"=== setup.py --check ({BRANCH}, {platform.system()}/{platform.machine()}) ===")

    exe, ver = pandoc_status()
    pandoc_ok = pandoc_version_ok(ver)
    print(f"  [{'OK' if pandoc_ok else 'MISSING'}] Pandoc >= {PANDOC_VERSION:<4} {ver or ''} {exe or ''}")
    ok &= pandoc_ok

    xelatex = which("xelatex")
    print(f"  [{'OK' if xelatex else 'MISSING'}] XeLaTeX          {first_version_line([xelatex, '--version']) if xelatex else ''}")
    ok &= bool(xelatex)
    gate = [f for f in TL_GATE_FILES if not kpsewhich(f)]
    if not which("dvisvgm"):
        gate.append("dvisvgm (executable)")
    print(f"  [{'OK' if not gate else 'MISSING'}] TeX gate files   {'all present (incl. dvisvgm)' if not gate else ', '.join(gate)}")
    ok &= not gate

    py = python_exe()
    mods = []
    if py:
        base = [py, "-3"] if Path(py).name.lower() == "py.exe" else [py]
        r = run(base + ["-c", "import numpy, matplotlib, scipy; print('ok')"], capture=True, read_only=True)
        mods = bool(r and r.returncode == 0)
    print(f"  [{'OK' if mods else 'MISSING'}] Python modules   numpy/matplotlib/scipy {py or ''}")
    ok &= mods

    node, npm, mmdc = which("node"), which("npm"), which("mmdc")
    print(f"  [{'OK' if mmdc else 'MISSING'}] mermaid-cli      {mmdc or '(node/npm: ' + str(bool(node and npm)) + ')'}")
    ok &= bool(mmdc)
    mm_view = REPO / "config" / "markmap" / "node_modules" / "markmap-view" / "dist" / "browser" / "index.js"
    print(f"  [{'OK' if mm_view.is_file() else 'MISSING'}] markmap TreeView  {mm_view}")
    ok &= mm_view.is_file()

    if platform.system() == "Darwin":
        fonts = HOME / "Library" / "Fonts"
        for name in ("FandolSong-Regular.otf", "NotoSans-Regular.ttf"):
            found = (fonts / name).is_file()
            print(f"  [{'OK' if found else 'MISSING'}] CoreText font    {name}")
            ok &= found

    print(f"=== {'READY' if ok else 'INCOMPLETE'} -- run 'py -3 setup.py' to install missing items ===")
    return ok


def main():
    global DRY_RUN
    ap = argparse.ArgumentParser(description=f"One-time prerequisite installer ({BRANCH})")
    ap.add_argument("--check", action="store_true", help="read-only status report; exit 1 if incomplete")
    ap.add_argument("--dry-run", action="store_true", help="print the exact plan without installing")
    ap.add_argument("--yes", action="store_true", help="skip the interactive confirmation prompt")
    args = ap.parse_args()
    DRY_RUN = args.dry_run

    if args.check:
        return 0 if check_all() else 1

    log(f"=== setup.py ({BRANCH}) on {platform.system()}/{platform.machine()} ===")
    log(f"User-local tools: {USER_DATA}   Repo: {REPO}")
    if not DRY_RUN and not args.yes:
        print("This installs Pandoc 3.11, TinyTeX + TeX packages, Python modules, "
              "mermaid-cli, and markmap deps. Continue? [y/N] ", end="", flush=True)
        if input().strip().lower() not in ("y", "yes"):
            log("aborted by user.")
            return 1

    steps = [ensure_pandoc, ensure_tinytex, ensure_python, ensure_node, ensure_macos_fonts]
    results = {}
    for step in steps:
        results[step.__name__] = step()
        extend_path()  # later steps see binaries installed by earlier ones

    # Re-run read-only check to give a definitive final verdict.
    extend_path()
    ok = check_all()
    if DRY_RUN:
        return 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
