#!/usr/bin/env python3
"""
Safe, distribution-aware LaTeX missing-file diagnoser and package resolver.
Supports upstream TeX Live (tlmgr) and MiKTeX (miktex CLI) on Windows, Linux, and macOS.
"""

from __future__ import annotations

import argparse
import ctypes
from dataclasses import dataclass, field
from enum import Enum, auto
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
from typing import Any


class MissingKind(Enum):
    PACKAGE_CANDIDATE = auto()  # .sty, .cls, .def, .fd, .cfg, etc.
    PROJECT_FILE = auto()       # .tex or path-qualified local input
    LOCAL_ASSET = auto()        # images, bib, csv, etc.
    FONT = auto()               # fontspec / tfm missing font


@dataclass
class MiKTeXReport:
    shared: bool | None = None
    install_roots: list[Path] = field(default_factory=list)
    link_dirs: list[Path] = field(default_factory=list)
    release: str | None = None


@dataclass
class TeXEnvironment:
    engine_path: Path
    raw_engine_path: Path
    distro: str                         # "texlive", "miktex", or "unknown"
    manager_path: Path | None
    os_managed: bool = False
    is_shared_miktex: bool | None = None
    texmf_root: Path | None = None
    miktex_roots: list[Path] = field(default_factory=list)
    version_banner: str = ""
    manager_notes: list[str] = field(default_factory=list)


@dataclass
class MissingResource:
    name: str
    kind: MissingKind
    raw_message: str


@dataclass
class LookupResult:
    packages: list[str]
    already_installed: list[str]
    error_kind: str | None = None   # "network", "permission", "version", "os_managed", "other"
    error_detail: str = ""


# Extensions plausibly supplied by CTAN/TeX distribution packages
INSTALLABLE_EXTENSIONS = {
    ".sty", ".cls", ".def", ".fd", ".cfg", ".clo", ".lco",
    ".bbx", ".cbx", ".dbx", ".lbx", ".bst", ".ldf",
    ".enc", ".map", ".tfm", ".vf", ".mf", ".pfb", ".otf", ".ttf",
}

# Extensions that are almost always project-local assets
ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".pdf", ".eps", ".svg", ".bmp",
    ".tif", ".tiff", ".gif", ".csv", ".dat", ".tsv", ".txt", ".bib",
}

OS_DISTRO_MARKERS = (
    "Debian", "Ubuntu", "Fedora", "Red Hat", "SUSE", "Arch Linux",
    "Gentoo", "Alpine", "FreeBSD", "NetBSD", "OpenBSD", "Cygwin",
)

FALLBACK_CTAN_REPOS: tuple[str, ...] = (
    "https://ftp.jaist.ac.jp/pub/CTAN/systems/texlive/tlnet",
    "https://mirrors.rit.edu/CTAN/systems/texlive/tlnet",
    "https://mirror.ctan.org/systems/texlive/tlnet",
)
FALLBACK_CTAN_REPO = FALLBACK_CTAN_REPOS[0]

_STREAM_LOCK = threading.Lock()


def kill_process_tree(proc: subprocess.Popen[str]) -> None:
    """Terminate a process and all descendants (Windows .bat launchers spawn child processes)."""
    if os.name == "nt":
        try:
            subprocess.run(
                ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
                capture_output=True,
                text=True,
                timeout=15,
            )
        except (OSError, subprocess.SubprocessError):
            pass
    if proc.poll() is None:
        try:
            proc.kill()
        except OSError:
            pass


def run_cmd(
    cmd: list[str],
    cwd: Path | None = None,
    timeout: int = 120,
    env: dict[str, str] | None = None,
    stream_prefix: str | None = None,
) -> subprocess.CompletedProcess[str]:
    proc: subprocess.Popen[str] | None = None
    out_chunks: list[str] = []
    err_chunks: list[str] = []
    t_out: threading.Thread | None = None
    t_err: threading.Thread | None = None

    def _drain(pipe: Any, sink: list[str]) -> None:
        try:
            for line in iter(pipe.readline, ""):
                sink.append(line)
                if stream_prefix is not None:
                    with _STREAM_LOCK:
                        sys.stdout.write(f"{stream_prefix}{line}")
                        sys.stdout.flush()
        except OSError:
            pass
        finally:
            try:
                pipe.close()
            except OSError:
                pass

    try:
        proc = subprocess.Popen(
            cmd,
            cwd=str(cwd) if cwd else None,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
        t_out = threading.Thread(target=_drain, args=(proc.stdout, out_chunks), daemon=True)
        t_err = threading.Thread(target=_drain, args=(proc.stderr, err_chunks), daemon=True)
        t_out.start()
        t_err.start()

        rc = proc.wait(timeout=timeout)
        t_out.join(timeout=5)
        t_err.join(timeout=5)
        return subprocess.CompletedProcess(
            args=cmd,
            returncode=rc,
            stdout="".join(out_chunks),
            stderr="".join(err_chunks),
        )
    except subprocess.TimeoutExpired:
        if proc is not None:
            kill_process_tree(proc)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
        if t_out is not None:
            t_out.join(timeout=5)
        if t_err is not None:
            t_err.join(timeout=5)
        partial_out = "".join(out_chunks)
        partial_err = "".join(err_chunks)
        timeout_msg = f"Command timed out after {timeout}s."
        full_err = f"{partial_err.rstrip()}\n{timeout_msg}".strip() if partial_err.strip() else timeout_msg
        return subprocess.CompletedProcess(
            args=cmd,
            returncode=1,
            stdout=partial_out,
            stderr=full_err,
        )
    except OSError as exc:
        return subprocess.CompletedProcess(
            args=cmd,
            returncode=1,
            stdout="",
            stderr=f"OS error executing command: {exc}",
        )


def format_cmd(cmd: list[str]) -> str:
    """Render a command list for display, using platform-appropriate quoting."""
    if os.name == "nt":
        return subprocess.list2cmdline(cmd)
    return shlex.join(cmd)


def normalize_path(path: Path) -> str:
    try:
        resolved = path.resolve()
    except OSError:
        resolved = path
    return os.path.normcase(os.path.normpath(str(resolved)))


def same_path(a: Path, b: Path) -> bool:
    return normalize_path(a) == normalize_path(b)


def path_is_within(child: Path, parent: Path) -> bool:
    child_norm = normalize_path(child)
    parent_norm = normalize_path(parent)
    try:
        return os.path.commonpath([child_norm, parent_norm]) == parent_norm
    except ValueError:
        return False


def is_broad_system_dir(path: Path) -> bool:
    """Reject overly generic roots like /, /usr, /usr/local, or C:\\ for containment checks."""
    try:
        resolved = path.resolve()
    except OSError:
        resolved = path
    if resolved == resolved.parent:
        return True
    norm = os.path.normcase(os.path.normpath(str(resolved)))
    broad = {
        os.path.normcase("/usr"),
        os.path.normcase("/usr/local"),
        os.path.normcase("/opt"),
        os.path.normcase("c:\\program files"),
        os.path.normcase("c:\\program files (x86)"),
        os.path.normcase("c:\\windows"),
        os.path.normcase("c:\\"),
    }
    # Cover non-C: Windows installs via environment variables.
    for env_var in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432", "SystemRoot"):
        val = os.environ.get(env_var)
        if val:
            broad.add(os.path.normcase(os.path.normpath(val)))
    return norm in broad


def is_process_elevated() -> bool:
    if os.name == "nt":
        try:
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except Exception:
            return False
    return hasattr(os, "geteuid") and os.geteuid() == 0


def executable_names(base_names: list[str]) -> list[str]:
    if os.name != "nt":
        return list(base_names)
    pathext = [
        ext.lower() for ext in os.environ.get("PATHEXT", ".EXE;.BAT;.CMD").split(os.pathsep) if ext
    ]
    out: list[str] = []
    for name in base_names:
        for ext in pathext:
            out.append(f"{name}{ext}")
        out.append(name)
    return out


def find_in_dirs(dirs: list[Path], base_names: list[str]) -> list[Path]:
    """Find matching executables inside an ordered list of directories without duplicates."""
    names = executable_names(base_names)
    found: list[Path] = []
    seen: set[str] = set()

    for directory in dirs:
        if not directory.is_dir():
            continue
        for name in names:
            candidate = directory / name
            if candidate.is_file() and (os.name == "nt" or os.access(candidate, os.X_OK)):
                key = normalize_path(candidate)
                if key not in seen:
                    seen.add(key)
                    found.append(candidate)
    return found


def find_all_on_path(base_names: list[str]) -> list[Path]:
    """Return every matching executable across all PATH entries (not just the first)."""
    path_dirs = [Path(p) for p in os.get_exec_path() if p]
    return find_in_dirs(path_dirs, base_names)


def dedupe_paths(paths: list[Path]) -> list[Path]:
    unique: list[Path] = []
    seen: set[str] = set()
    for p in paths:
        key = normalize_path(p)
        if key not in seen:
            seen.add(key)
            unique.append(p)
    return unique


def resolve_engine_paths(engine: str) -> tuple[Path, Path]:
    direct = Path(engine)
    if direct.is_file():
        return direct, direct.resolve()

    resolved = shutil.which(engine)
    if not resolved:
        raise FileNotFoundError(f"TeX engine '{engine}' was not found on PATH.")
    raw_path = Path(resolved)
    return raw_path, raw_path.resolve()


def infer_texlive_root(raw_engine: Path, resolved_engine: Path) -> Path | None:
    """Determine TEXMFROOT for the specific TeX Live engine being executed."""
    # Prefer the resolved binary's directory before any symlink directory (e.g., /usr/local/bin)
    sibling_dirs = [resolved_engine.parent, raw_engine.parent]
    kpse_candidates = find_in_dirs(sibling_dirs, ["kpsewhich"])
    for kpse in kpse_candidates:
        try:
            kpse_resolved = kpse.resolve()
            res = run_cmd([str(kpse), "-var-value=TEXMFROOT"], timeout=15)
        except (OSError, subprocess.SubprocessError):
            continue
        val = res.stdout.strip()
        if res.returncode != 0 or not val or not Path(val).exists():
            continue

        root = Path(val).resolve()
        # Accept kpsewhich only if it lives in the same resolved bin dir as the engine
        # or its reported TEXMFROOT directly contains the resolved engine binary.
        same_bin_dir = same_path(kpse_resolved.parent, resolved_engine.parent)
        root_contains_engine = (
            not is_broad_system_dir(root) and path_is_within(resolved_engine, root)
        )
        if same_bin_dir or root_contains_engine:
            return root

    # Fallback: walk up from the resolved binary path looking for texmf-dist or tlpkg
    for start in (resolved_engine.parent, raw_engine.parent):
        for ancestor in (start, *start.parents):
            if (ancestor / "texmf-dist").is_dir() or (ancestor / "tlpkg").is_dir():
                return ancestor.resolve()
    return None


def inspect_tlmgr(tlmgr_path: Path) -> tuple[Path | None, str | None]:
    """Read `tlmgr --version` to extract its installation root and TeX Live year."""
    try:
        res = run_cmd([str(tlmgr_path), "--version"], timeout=15)
    except (OSError, subprocess.SubprocessError):
        return None, None
    output = res.stdout + "\n" + res.stderr

    root: Path | None = None
    m_root = re.search(r"tlmgr using installation:\s*(.+)", output)
    if m_root:
        candidate_root = Path(m_root.group(1).strip())
        if candidate_root.exists():
            root = candidate_root.resolve()

    m_year = re.search(r"TeX Live\s*\([^)]*\)\s*version\s*(\d{4})", output)
    year = m_year.group(1) if m_year else None
    return root, year


def verify_texlive_candidate(
    cand: Path,
    raw_engine: Path,
    resolved_engine: Path,
    texmf_root: Path | None,
    engine_year: str | None,
) -> tuple[bool, str]:
    """Verify that a tlmgr candidate manages the same TeX Live installation as the compiler."""
    tlmgr_root, tlmgr_year = inspect_tlmgr(cand)
    if tlmgr_root is None:
        return False, "could not read `tlmgr --version` installation root"

    if engine_year and tlmgr_year and engine_year != tlmgr_year:
        return False, f"installation={tlmgr_root}, year={tlmgr_year} != engine year {engine_year}"

    if texmf_root and same_path(tlmgr_root, texmf_root):
        return True, f"matches TEXMFROOT {texmf_root}"

    if not is_broad_system_dir(tlmgr_root) and path_is_within(resolved_engine, tlmgr_root):
        return True, f"installation {tlmgr_root} owns engine binary"

    if (
        same_path(raw_engine, resolved_engine)
        and not is_broad_system_dir(tlmgr_root)
        and path_is_within(raw_engine, tlmgr_root)
    ):
        return True, f"installation {tlmgr_root} owns engine path"

    detail = f"installation={tlmgr_root}"
    if tlmgr_year:
        detail += f", year={tlmgr_year}"
    if texmf_root:
        detail += f" != TEXMFROOT {texmf_root}"
    return False, detail


def discover_texlive_manager(
    raw_engine: Path,
    resolved_engine: Path,
    texmf_root: Path | None,
    engine_banner: str,
    explicit_manager: Path | None,
) -> tuple[Path | None, list[str]]:
    notes: list[str] = []
    engine_year_match = re.search(r"TeX Live\s+(\d{4})", engine_banner)
    engine_year = engine_year_match.group(1) if engine_year_match else None

    if explicit_manager:
        ok, detail = verify_texlive_candidate(
            explicit_manager, raw_engine, resolved_engine, texmf_root, engine_year
        )
        if ok:
            notes.append(f"Verified explicit --manager tlmgr at {explicit_manager} ({detail}).")
        else:
            notes.append(
                f"WARNING: Explicit --manager tlmgr at {explicit_manager} could not be verified "
                f"against engine ({detail}); using it anyway as requested."
            )
        return explicit_manager, notes

    # Collect all candidates in priority order; every candidate (including siblings) must pass verification.
    sibling_hits = find_in_dirs([resolved_engine.parent, raw_engine.parent], ["tlmgr"])
    extra_dirs: list[Path] = []
    if texmf_root and (texmf_root / "bin").is_dir():
        extra_dirs.extend(p for p in (texmf_root / "bin").iterdir() if p.is_dir())

    candidates = dedupe_paths(
        sibling_hits + find_in_dirs(extra_dirs, ["tlmgr"]) + find_all_on_path(["tlmgr"])
    )
    sibling_keys = {normalize_path(p) for p in sibling_hits}

    for cand in candidates:
        ok, detail = verify_texlive_candidate(
            cand, raw_engine, resolved_engine, texmf_root, engine_year
        )
        label = "sibling" if normalize_path(cand) in sibling_keys else "non-sibling"
        if ok:
            notes.append(f"Verified {label} tlmgr at {cand} ({detail}).")
            return cand, notes
        notes.append(f"Skipped mismatched {label} tlmgr candidate at {cand} ({detail}).")

    return None, notes


def parse_initexmf_report(initexmf_path: Path) -> MiKTeXReport | None:
    """Run `initexmf --disable-installer --report` to read SharedSetup, install roots, link dirs, and release."""
    try:
        res = run_cmd([str(initexmf_path), "--disable-installer", "--report"], timeout=15)
    except (OSError, subprocess.SubprocessError):
        return None
    if res.returncode != 0:
        return None

    report = MiKTeXReport()
    install_keys = {"CommonInstall", "UserInstall"}

    for line in res.stdout.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if key == "SharedSetup":
            if value.lower() in {"yes", "true", "1"}:
                report.shared = True
            elif value.lower() in {"no", "false", "0"}:
                report.shared = False
        elif key == "MiKTeX":
            report.release = value
        elif key == "LinkTargetDirectory":
            if value and Path(value).exists():
                report.link_dirs.append(Path(value).resolve())
        elif key in install_keys or re.fullmatch(r"Root\d+", key):
            if value and Path(value).exists():
                report.install_roots.append(Path(value).resolve())

    report.install_roots = dedupe_paths(report.install_roots)
    report.link_dirs = dedupe_paths(report.link_dirs)
    return report


def parse_miktex_release(version_text: str) -> str | None:
    m = re.search(r"MiKTeX\s+([0-9]+(?:\.[0-9]+)*)", version_text)
    return m.group(1) if m else None


def miktex_report_owns_engine(
    report: MiKTeXReport,
    raw_engine: Path,
    resolved_engine: Path,
    engine_release: str | None,
    tool_resolved_dir: Path | None = None,
) -> tuple[bool, str]:
    """Check whether an initexmf report genuinely belongs to the compiler installation."""
    if engine_release and report.release and engine_release != report.release:
        return False, f"release={report.release} != engine release {engine_release}"

    # Strongest proof: the resolved compiler binary lives inside one of the reported install roots.
    for root in report.install_roots:
        if not is_broad_system_dir(root) and path_is_within(resolved_engine, root):
            return True, f"install root {root} owns engine binary"

    # Linux system-package MiKTeX: real binaries live in e.g. /usr/bin (outside /usr/share/miktex-texmf)
    # while LinkTargetDirectory holds command symlinks (e.g., /usr/local/bin/xelatex -> /usr/bin/miktex-xetex).
    if tool_resolved_dir is not None and same_path(tool_resolved_dir, resolved_engine.parent):
        in_link_dir = any(
            path_is_within(raw_engine, d) or path_is_within(resolved_engine, d)
            for d in report.link_dirs
        )
        if in_link_dir:
            return True, f"same resolved bin dir {tool_resolved_dir} and matching LinkTargetDirectory"
        if report.release and engine_release and report.release == engine_release:
            return True, f"same resolved bin dir {tool_resolved_dir} and matching MiKTeX {report.release}"

    return False, f"engine {resolved_engine} not owned by reported roots"


def verify_miktex_candidate(
    cand: Path,
    raw_engine: Path,
    resolved_engine: Path,
    engine_release: str | None,
    engine_report: MiKTeXReport | None,
) -> tuple[bool, MiKTeXReport | None, str]:
    """Verify that a miktex CLI candidate manages the same MiKTeX installation as the compiler."""
    cand_resolved = cand.resolve()

    # Check miktex --version first so mismatched releases fail fast even without initexmf.
    cand_cli_release: str | None = None
    try:
        ver_res = run_cmd([str(cand), "--version"], timeout=15)
        if ver_res.returncode == 0:
            cand_cli_release = parse_miktex_release(ver_res.stdout + "\n" + ver_res.stderr)
    except (OSError, subprocess.SubprocessError):
        return False, None, "failed to execute candidate"

    if engine_release and cand_cli_release and engine_release != cand_cli_release:
        return False, None, f"release={cand_cli_release} != engine release {engine_release}"

    # Prefer initexmf from the candidate's resolved directory (not a shared symlink directory).
    cand_report: MiKTeXReport | None = None
    cand_initexmf_hits = find_in_dirs([cand_resolved.parent, cand.parent], ["initexmf"])
    for init_bin in cand_initexmf_hits:
        init_resolved = init_bin.resolve()
        # Only trust an initexmf that shares the candidate's resolved bin directory or install tree.
        if same_path(init_resolved.parent, cand_resolved.parent):
            cand_report = parse_initexmf_report(init_bin)
            if cand_report is not None:
                break

    if cand_report is not None:
        owns, detail = miktex_report_owns_engine(
            cand_report,
            raw_engine,
            resolved_engine,
            engine_release,
            tool_resolved_dir=cand_resolved.parent,
        )
        if owns:
            return True, cand_report, detail
        # Candidate's own initexmf actively disproves ownership -> reject.
        return False, cand_report, detail

    # If the candidate had no sibling initexmf, check against the engine's verified report if available.
    if engine_report is not None:
        for root in engine_report.install_roots:
            if not is_broad_system_dir(root) and path_is_within(cand_resolved, root):
                return True, engine_report, f"candidate binary is within engine install root {root}"

    # Last fallback when initexmf is unavailable everywhere: require identical resolved bin dir
    # AND a positively matched release string.
    if (
        same_path(cand_resolved.parent, resolved_engine.parent)
        and engine_release
        and cand_cli_release
        and engine_release == cand_cli_release
    ):
        return (
            True,
            engine_report,
            f"same resolved bin dir {cand_resolved.parent} and matching MiKTeX {cand_cli_release} (initexmf unavailable)",
        )

    return False, None, f"could not verify ownership (release={cand_cli_release or 'unknown'})"


def discover_miktex_manager(
    raw_engine: Path,
    resolved_engine: Path,
    engine_banner: str,
    explicit_manager: Path | None,
) -> tuple[Path | None, bool | None, list[Path], list[str]]:
    notes: list[str] = []
    engine_release = parse_miktex_release(engine_banner)

    # Probe initexmf in resolved_engine.parent first, then raw_engine.parent, accepting ONLY if it owns the engine.
    engine_report: MiKTeXReport | None = None
    for init_bin in find_in_dirs([resolved_engine.parent, raw_engine.parent], ["initexmf"]):
        rep = parse_initexmf_report(init_bin)
        if rep is None:
            continue
        owns, _ = miktex_report_owns_engine(
            rep, raw_engine, resolved_engine, engine_release, tool_resolved_dir=init_bin.resolve().parent
        )
        if owns:
            engine_report = rep
            break

    if explicit_manager:
        ok, rep, detail = verify_miktex_candidate(
            explicit_manager, raw_engine, resolved_engine, engine_release, engine_report
        )
        final_report = rep or engine_report
        if ok:
            notes.append(f"Verified explicit --manager miktex CLI at {explicit_manager} ({detail}).")
        else:
            notes.append(
                f"WARNING: Explicit --manager miktex CLI at {explicit_manager} could not be verified "
                f"against engine ({detail}); using it anyway as requested."
            )
        return (
            explicit_manager,
            final_report.shared if final_report else None,
            final_report.install_roots if final_report else [],
            notes,
        )

    # Collect all candidates in priority order; every candidate (including siblings) must pass verification.
    sibling_hits = find_in_dirs([resolved_engine.parent, raw_engine.parent], ["miktex"])
    root_search_dirs: list[Path] = []
    if engine_report:
        for root in engine_report.install_roots:
            for rel in (Path("miktex/bin/x64"), Path("miktex/bin"), Path("bin")):
                p = root / rel
                if p.is_dir():
                    root_search_dirs.append(p)
        root_search_dirs.extend(engine_report.link_dirs)

    candidates = dedupe_paths(
        sibling_hits + find_in_dirs(root_search_dirs, ["miktex"]) + find_all_on_path(["miktex"])
    )
    sibling_keys = {normalize_path(p) for p in sibling_hits}

    for cand in candidates:
        ok, rep, detail = verify_miktex_candidate(
            cand, raw_engine, resolved_engine, engine_release, engine_report
        )
        label = "sibling" if normalize_path(cand) in sibling_keys else "non-sibling"
        if ok:
            final_report = rep or engine_report
            notes.append(f"Verified {label} miktex CLI at {cand} ({detail}).")
            return (
                cand,
                final_report.shared if final_report else None,
                final_report.install_roots if final_report else [],
                notes,
            )
        notes.append(f"Skipped mismatched {label} miktex candidate at {cand} ({detail}).")

    return (
        None,
        engine_report.shared if engine_report else None,
        engine_report.install_roots if engine_report else [],
        notes,
    )


def detect_environment(engine: str, explicit_manager: Path | None = None) -> TeXEnvironment:
    """Resolve the exact compiler binary and bind it to its own distribution and manager."""
    raw_engine, engine_path = resolve_engine_paths(engine)

    if explicit_manager is not None:
        resolved_mgr = explicit_manager.resolve()
        if not resolved_mgr.is_file():
            raise FileNotFoundError(f"Explicit --manager path does not exist: {explicit_manager}")
        explicit_manager = resolved_mgr

    ver = run_cmd([str(raw_engine), "--version"], timeout=15)
    if ver.returncode != 0:
        raise RuntimeError(
            f"Failed to run '{raw_engine} --version': {(ver.stderr or ver.stdout).strip()}"
        )
    banner = (ver.stdout + "\n" + ver.stderr).strip()
    first_line = banner.splitlines()[0] if banner else ""

    if "MiKTeX" in banner:
        mgr, shared, roots, notes = discover_miktex_manager(
            raw_engine, engine_path, banner, explicit_manager
        )
        if shared is None:
            lower_path = str(engine_path).lower()
            if any(m in lower_path for m in ("program files", "/usr/", "/opt/", "/library/")):
                shared = True
                notes.append("Inferred shared MiKTeX from installation path (initexmf --report unavailable).")
            else:
                shared = False

        return TeXEnvironment(
            engine_path=engine_path,
            raw_engine_path=raw_engine,
            distro="miktex",
            manager_path=mgr,
            is_shared_miktex=shared,
            miktex_roots=roots,
            version_banner=first_line,
            manager_notes=notes,
        )

    if "TeX Live" in banner:
        texmf_root = infer_texlive_root(raw_engine, engine_path)
        os_managed = any(m in banner for m in OS_DISTRO_MARKERS)
        if texmf_root and str(texmf_root).startswith("/usr/share/"):
            os_managed = True

        mgr, notes = discover_texlive_manager(
            raw_engine, engine_path, texmf_root, banner, explicit_manager
        )
        return TeXEnvironment(
            engine_path=engine_path,
            raw_engine_path=raw_engine,
            distro="texlive",
            manager_path=mgr,
            os_managed=os_managed,
            texmf_root=texmf_root,
            version_banner=first_line,
            manager_notes=notes,
        )

    return TeXEnvironment(
        engine_path=engine_path,
        raw_engine_path=raw_engine,
        distro="unknown",
        manager_path=explicit_manager,
        version_banner=first_line,
    )


def resolve_miktex_admin_mode(
    env: TeXEnvironment,
    force_admin: bool,
    force_user: bool,
) -> tuple[bool, str | None]:
    """Determine MiKTeX admin vs. user mode cleanly with elevation awareness."""
    elevated = is_process_elevated()

    if force_user:
        return False, "MiKTeX mode: user (explicit --user)."

    if force_admin:
        if env.is_shared_miktex is False:
            raise RuntimeError(
                "--admin was requested, but this MiKTeX installation is a private (per-user) setup. "
                "Re-run without --admin."
            )
        if not elevated:
            raise RuntimeError(
                "--admin requires administrator/root privileges. "
                "Re-run from an elevated terminal, or omit --admin to install in user mode."
            )
        return True, "MiKTeX mode: administrator (explicit --admin, elevated shell)."

    if env.is_shared_miktex:
        if elevated:
            return True, "MiKTeX mode: administrator (auto-selected: shared installation + elevated shell)."
        return False, (
            "MiKTeX mode: user (shared installation detected, but shell is not elevated; "
            "re-run elevated with --admin for system-wide changes)."
        )

    return False, "MiKTeX mode: user (private installation)."


def compile_document(
    env: TeXEnvironment,
    tex_file: Path,
    extra_args: list[str],
    timeout: int = 300,
) -> tuple[int, str, Path]:
    """Run the real compiler in the document directory without triggering silent installs.

    Returns (returncode, log_text, log_path) where log_path is the resolved location
    of the .log file (honoring -output-directory / -jobname / -aux-directory).
    """
    cmd = [
        str(env.raw_engine_path),
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-file-line-error",
    ]
    if env.distro == "miktex":
        cmd.append("--disable-installer")

    # Resolve -output-directory / -aux-directory and -jobname from extra_args so we find the real .log.
    output_dir = tex_file.parent
    aux_dir = None
    jobname = tex_file.stem
    i = 0
    while i < len(extra_args):
        arg = extra_args[i]
        # Normalize leading -- to - for flag matching.
        flag = arg[2:] if arg.startswith("--") and not arg.startswith("---") else arg
        flag = flag[1:] if flag.startswith("-") else flag
        if flag.startswith("output-directory="):
            output_dir = Path(flag.split("=", 1)[1])
            i += 1
        elif flag == "output-directory" and i + 1 < len(extra_args):
            output_dir = Path(extra_args[i + 1])
            i += 2
        elif flag.startswith("aux-directory="):
            aux_dir = Path(flag.split("=", 1)[1])
            i += 1
        elif flag == "aux-directory" and i + 1 < len(extra_args):
            aux_dir = Path(extra_args[i + 1])
            i += 2
        elif flag.startswith("jobname=") or flag.startswith("job-name="):
            jobname = flag.split("=", 1)[1]
            i += 1
        elif flag in ("jobname", "job-name") and i + 1 < len(extra_args):
            jobname = extra_args[i + 1]
            i += 2
        else:
            i += 1

    # On MiKTeX, -aux-directory always wins for .log placement regardless of flag order.
    log_dir = output_dir
    if env.distro == "miktex" and aux_dir is not None:
        log_dir = aux_dir
    # Resolve relative output directories against the compiler's cwd (tex_file.parent).
    if not log_dir.is_absolute():
        log_dir = tex_file.parent / log_dir

    log_path = log_dir / f"{jobname}.log"

    # Remove any stale log so we never read a previous run's error output.
    try:
        if log_path.is_file():
            log_path.unlink()
    except OSError:
        pass

    cmd.extend(extra_args)
    cmd.append(tex_file.name)

    res = run_cmd(cmd, cwd=tex_file.parent, timeout=timeout)
    log_text = res.stdout + "\n" + res.stderr
    if log_path.is_file():
        try:
            log_text = log_path.read_text(encoding="utf-8", errors="replace") + "\n" + log_text
        except OSError:
            pass
    return res.returncode, log_text, log_path


_NEW_MSG_RE = re.compile(r"^(?:!\s|l\.\d+\s|\*\s|\S+:\d+:\s)")


def unwrap_tex_log(log_text: str) -> str:
    """Rejoin TeX log lines wrapped at the standard 79-byte column boundary.

    Uses byte length (not character length) so multi-byte UTF-8 lines that wrap
    early are still rejoined. Only breaks buffering on actual TeX message prefixes
    so wrapped continuation lines (e.g. " found.") are rejoined, and unrelated
    banner/rule lines are not glued onto the line below.
    """
    lines = log_text.splitlines()
    out: list[str] = []
    buf = ""
    for line in lines:
        is_full = len(line.encode("utf-8")) == 79
        if buf:
            if _NEW_MSG_RE.match(line):
                out.append(buf)
                buf = line if is_full else ""
                if not is_full:
                    out.append(line)
            else:
                buf += line
                if not is_full:
                    out.append(buf)
                    buf = ""
        elif is_full:
            buf = line
        else:
            out.append(line)
    if buf:
        out.append(buf)
    return "\n".join(out)


def classify_missing_file(filename: str, context: str) -> MissingKind:
    clean = filename.strip()
    ext = Path(clean).suffix.lower()

    if "/" in clean or "\\" in clean or ".." in clean:
        return MissingKind.LOCAL_ASSET if ext in ASSET_EXTENSIONS else MissingKind.PROJECT_FILE

    if ext in ASSET_EXTENSIONS or "Package graphics" in context or "Package graphicx" in context:
        return MissingKind.LOCAL_ASSET

    # .tex with no path qualifier could be a CTAN-supplied .code.tex (TikZ libs,
    # babel .ini, .dfu, .lua, .dict package files) -- treat as installable unless
    # it explicitly looks like a project input file.
    if ext == "":
        return MissingKind.PROJECT_FILE

    if clean.lower().endswith((".code.tex", ".ini", ".dfu", ".lua", ".dict")):
        return MissingKind.PACKAGE_CANDIDATE

    if ext == ".tfm":
        return MissingKind.PACKAGE_CANDIDATE

    if ext in INSTALLABLE_EXTENSIONS:
        return MissingKind.PACKAGE_CANDIDATE

    return MissingKind.PROJECT_FILE


# Matches either a classic TeX "! " error or a "-file-line-error"  "<file>:<line>: " prefix.
_FILE_LINE_PREFIX = r"(?:!\s*|\S+:\d+:\s*)"


def parse_missing_resource(log_text: str) -> MissingResource | None:
    """Extract and classify the earliest fatal missing-file or missing-font error.

    Scans both the unwrapped and raw log text, collects every candidate match, and
    returns the one with the smallest offset so a cascading late error cannot mask
    the real missing package early in the document.
    """
    candidates: list[tuple[int, MissingResource]] = []
    patterns = [
        # fontspec: missing font
        (
            re.compile(
                r'Package fontspec Error:\s*(?:\n\(fontspec\)\s*)?The font\s+"([^"]+)"\s*(?:\n\(fontspec\)\s*)?cannot be found'
            ),
            MissingKind.FONT,
        ),
        # TFM not loadable -> now a package candidate (see classify_missing_file)
        (
            re.compile(
                r"Font\s+[^\n]+=\s*([^\s]+)\s+.*?not loadable:\s*Metric \(TFM\) file not found"
            ),
            MissingKind.PACKAGE_CANDIDATE,
        ),
        # LaTeX Error: File 'foo.sty' not found.
        (
            re.compile(
                _FILE_LINE_PREFIX
                + r"LaTeX Error:\s*File\s+[`']([^`'\r\n]+)'\s+not found\."
            ),
            None,
        ),
        # I can't find file 'foo.sty'.
        (
            re.compile(
                _FILE_LINE_PREFIX + r"I can't find file\s+[`']([^`'\r\n]+)'\."
            ),
            None,
        ),
    ]

    for text in (unwrap_tex_log(log_text), log_text):
        for regex, kind in patterns:
            for m in regex.finditer(text):
                if kind is not None:
                    fname = m.group(1).strip()
                    if kind == MissingKind.PACKAGE_CANDIDATE and not fname.lower().endswith(".tfm"):
                        fname = f"{fname}.tfm"
                    candidate = MissingResource(fname, kind, m.group(0))
                else:
                    fname = m.group(1).strip()
                    context_start = max(0, m.start() - 300)
                    context = text[context_start:m.end() + 200]
                    candidate = MissingResource(
                        fname,
                        classify_missing_file(fname, context),
                        m.group(0),
                    )
                candidates.append((m.start(), candidate))

    if not candidates:
        return None
    candidates.sort(key=lambda pair: pair[0])
    return candidates[0][1]


def combine_output(res: subprocess.CompletedProcess[str]) -> str:
    """Keep both stdout and stderr so benign stderr warnings never hide stdout errors."""
    parts = [p.strip() for p in (res.stdout, res.stderr) if p and p.strip()]
    return "\n".join(parts)


def classify_manager_error(stderr: str, stdout: str = "") -> str:
    combined = (stderr + "\n" + stdout).lower()
    # Local runner failures synthesized by run_cmd() are not package-manager/network errors.
    if combined.strip().startswith("os error executing command"):
        return "other"
    if "command timed out after" in combined:
        return "timeout"
    if any(k in combined for k in (
        "tlmgr itself needs to be updated",
        "tlmgr update --self",
        "update tlmgr itself",
        "critical updates for tlmgr",
    )):
        return "self_update"
    if any(k in combined for k in (
        "permission denied", "not writable", "access is denied",
        "administrator", "cannot create", "cannot write", "elevated",
        "requires admin", "shared setup", "read-only",
    )):
        return "permission"
    if any(k in combined for k in (
        "older than remote repository", "cross release", "tlpdb version",
    )):
        return "version"
    if any(k in combined for k in (
        "cryptographic signature verification failed",
        "verification of checksum",
        "verify-repo=all",
        "signature does not match",
        "failed to verify",
    )):
        return "verification"
    if any(k in combined for k in (
        "cannot contact", "could not resolve", "temporary failure in name resolution",
        "connection refused", "timed out", "network is unreachable", "proxy",
        "repository seems to be offline", "failed to download",
        "not a local package repository", "cannot setup tlpdb", "curl", "wget",
        "ssl", "dns", "no internet", "host not found",
    )):
        return "network"
    return "other"


def texlive_subprocess_env() -> dict[str, str]:
    """Force TeX Live on Windows to use its own bundled curl/xzdec/tar instead of PATH tools."""
    env = os.environ.copy()
    env["TEXLIVE_PREFER_OWN"] = "1"
    return env


def tlmgr_supports_prefetch(env: TeXEnvironment) -> bool:
    if env.distro != "texlive" or not env.manager_path:
        return False
    res = run_cmd([str(env.manager_path), "--help"], timeout=15, env=texlive_subprocess_env())
    return "--prefetch" in (res.stdout + "\n" + res.stderr)


def lookup_texlive(
    env: TeXEnvironment,
    filename: str,
    repo: str | None,
    usermode: bool,
) -> LookupResult:
    if env.os_managed and not usermode:
        return LookupResult(
            packages=[],
            already_installed=[],
            error_kind="os_managed",
            error_detail=(
                "This TeX Live installation is managed by your operating system package manager. "
                "Do not run tlmgr against system trees; install the OS package instead "
                "(e.g., `apt-file search <file>` / `dnf provides '*/<file>'`)."
            ),
        )

    if not env.manager_path:
        return LookupResult(
            packages=[],
            already_installed=[],
            error_kind="other",
            error_detail=(
                f"No verified tlmgr matched {env.engine_path}. "
                "Pass --manager <path-to-tlmgr> if it resides in a non-standard location."
            ),
        )

    pattern = f"/{re.escape(filename)}$"
    cmd = [str(env.manager_path)]
    if usermode:
        cmd.append("--usermode")
    if repo:
        cmd.extend(["--repository", repo])
    cmd.extend(["search", "--global", "--file", pattern])

    res = run_cmd(cmd, timeout=60, env=texlive_subprocess_env())
    if res.returncode != 0:
        err_kind = classify_manager_error(res.stderr, res.stdout)
        return LookupResult([], [], err_kind, combine_output(res))

    matched_pkgs: list[str] = []
    current_pkg: str | None = None
    pkg_header_re = re.compile(r"^([A-Za-z0-9._-]+):$")

    for line in res.stdout.splitlines():
        if not line.strip():
            continue
        if not line[0].isspace():
            header_match = pkg_header_re.match(line)
            if header_match and header_match.group(1).lower() not in {"tlmgr", "warning", "error"}:
                current_pkg = header_match.group(1)
            else:
                current_pkg = None
        elif current_pkg:
            rel_path = line.strip()
            if PurePosixPath(rel_path).name == filename:
                if current_pkg not in matched_pkgs:
                    matched_pkgs.append(current_pkg)

    return LookupResult(packages=matched_pkgs, already_installed=[])


def sync_miktex_database(
    env: TeXEnvironment,
    admin: bool,
    repo: str | None,
) -> tuple[bool, str | None, str]:
    """Run `miktex [--admin] --disable-installer packages update-package-database [--repository ...]`."""
    assert env.manager_path is not None
    cmd = [str(env.manager_path)]
    if admin:
        cmd.append("--admin")
    cmd.extend(["--disable-installer", "packages", "update-package-database"])
    if repo:
        cmd.extend(["--repository", repo])

    print(f"[*] Running: {format_cmd(cmd)}", flush=True)
    res = run_cmd(cmd, timeout=180)
    if res.returncode == 0:
        return True, None, ""
    detail = combine_output(res)
    return False, classify_manager_error(res.stderr, res.stdout), detail


def maybe_sync_miktex_db(
    env: TeXEnvironment,
    admin: bool,
    repo: str | None,
    reason: str,
    allow_auto: bool,
    allow_skip: bool,
) -> tuple[str, str | None, str]:
    """
    Ask before mutating MiKTeX's local package database (unless allow_auto is True).
    Returns (status, error_kind, error_detail) where status is "synced", "skipped", "cancelled", or "error".
    """
    assert env.manager_path is not None
    preview = [str(env.manager_path)]
    if admin:
        preview.append("--admin")
    preview.extend(["--disable-installer", "packages", "update-package-database"])
    if repo:
        preview.extend(["--repository", repo])

    if allow_auto:
        ok, err_kind, detail = sync_miktex_database(env, admin, repo)
        return ("synced", None, "") if ok else ("error", err_kind, detail)

    if not sys.stdin.isatty():
        print(f"[!] {reason}")
        print(f"    Command needed: {format_cmd(preview)}")
        if allow_skip:
            print("    Non-interactive terminal without --sync-db/--yes; skipping database refresh.")
            return "skipped", None, ""
        print("    Pass --sync-db (or --yes) to allow refreshing the MiKTeX package database from --repo.")
        return "cancelled", None, ""

    print(f"[*] {reason}")
    print(f"    Command: {format_cmd(preview)}")
    if allow_skip:
        try:
            reply = input("    Refresh MiKTeX package database now? [y/N]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return "cancelled", None, ""
        if reply not in {"y", "yes"}:
            return "skipped", None, ""
    else:
        try:
            reply = input("    Sync MiKTeX package database from --repo now? [y/N/skip]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return "cancelled", None, ""
        if reply in {"s", "skip"}:
            print("[!] Continuing with existing local MiKTeX package database (does NOT reflect --repo).")
            return "skipped", None, ""
        if reply not in {"y", "yes"}:
            return "cancelled", None, ""

    ok, err_kind, detail = sync_miktex_database(env, admin, repo)
    return ("synced", None, "") if ok else ("error", err_kind, detail)


def lookup_miktex_local_db(
    env: TeXEnvironment,
    filename: str,
    admin: bool,
) -> LookupResult:
    if not env.manager_path:
        return LookupResult(
            packages=[],
            already_installed=[],
            error_kind="other",
            error_detail=(
                f"No verified miktex CLI matched {env.engine_path}. "
                "Pass --manager <path-to-miktex> if it resides in a non-standard location."
            ),
        )

    marker = "__MIKTEX_REC__"
    cmd = [str(env.manager_path)]
    if admin:
        cmd.append("--admin")
    cmd.extend([
        "--disable-installer",
        "packages", "list",
        "--template", f"{marker}\t{{id}}\t{{isInstalled}}\t{{runFiles}}\n",
    ])

    res = run_cmd(cmd, timeout=60)
    if res.returncode != 0:
        err_kind = classify_manager_error(res.stderr, res.stdout)
        return LookupResult([], [], err_kind, combine_output(res))

    matches: list[str] = []
    already_installed: list[str] = []
    target_lower = filename.lower()

    for record in res.stdout.split(marker + "\t")[1:]:
        parts = record.split("\t", 2)
        if len(parts) < 3:
            continue
        pkg_id, is_installed_str, run_files_blob = parts
        pkg_id = pkg_id.strip()
        is_installed = is_installed_str.strip().lower() == "true"

        entries = re.split(r"[\r\n,;]+", run_files_blob)
        found_exact = False
        for entry in entries:
            cleaned = entry.strip().strip('"').strip("'").replace("\\", "/")
            if cleaned and PurePosixPath(cleaned).name.lower() == target_lower:
                found_exact = True
                break

        if found_exact:
            if is_installed:
                already_installed.append(pkg_id)
            else:
                matches.append(pkg_id)

    return LookupResult(packages=matches, already_installed=already_installed)


def build_install_command(
    env: TeXEnvironment,
    pkg: str,
    repo: str | None,
    usermode: bool,
    admin: bool,
    no_persistent: bool = False,
    disable_prefetch: bool = False,
    verbose: bool = False,
) -> list[str]:
    assert env.manager_path is not None
    if env.distro == "texlive":
        cmd = [str(env.manager_path)]
        if verbose:
            cmd.append("-v")
        if no_persistent:
            cmd.append("--no-persistent-downloads")
        if disable_prefetch:
            cmd.extend(["--prefetch", "0"])
        if usermode:
            cmd.append("--usermode")
        if repo:
            cmd.extend(["--repository", repo])
        cmd.extend(["install", pkg])
        return cmd

    cmd = [str(env.manager_path)]
    if admin:
        cmd.append("--admin")
    cmd.extend(["packages", "install"])
    if repo:
        cmd.extend(["--repository", repo])
    cmd.append(pkg)
    return cmd


def is_texlive_writable(texmf_root: Path | None) -> bool:
    """Test real write access to TeX Live's tlpkg and texmf-dist directories."""
    if texmf_root is None or not texmf_root.is_dir():
        return False
    targets = [d for d in (texmf_root / "tlpkg", texmf_root / "texmf-dist") if d.is_dir()]
    if not targets:
        targets = [texmf_root]
    for target in targets:
        try:
            fd, tmp_name = tempfile.mkstemp(prefix=".resolve_tex_probe_", dir=str(target))
            os.close(fd)
            os.unlink(tmp_name)
        except OSError:
            return False
    return True


def build_texlive_self_update_cmd(
    env: TeXEnvironment,
    repo: str | None,
    no_persistent: bool = False,
    disable_prefetch: bool = False,
    verbose: bool = False,
) -> list[str]:
    assert env.manager_path is not None
    cmd = [str(env.manager_path)]
    if verbose:
        cmd.append("-v")
    if no_persistent:
        cmd.append("--no-persistent-downloads")
    if disable_prefetch:
        cmd.extend(["--prefetch", "0"])
    if repo:
        cmd.extend(["--repository", repo])
    cmd.extend(["update", "--self"])
    return cmd


def find_mktexlsr(env: TeXEnvironment) -> Path | None:
    hits = find_in_dirs([env.engine_path.parent, env.raw_engine_path.parent], ["mktexlsr", "texhash"])
    return hits[0] if hits else None


def run_cmds_sequential(
    cmds: list[list[str]],
    timeout: int = 300,
    env: dict[str, str] | None = None,
    stream: bool = True,
) -> subprocess.CompletedProcess[str]:
    """Run commands in order, stopping at the first failure and accumulating output."""
    out_chunks: list[str] = []
    err_chunks: list[str] = []
    last_cmd: list[str] = cmds[-1] if cmds else []
    for cmd in cmds:
        last_cmd = cmd
        print(f"[*] Running: {format_cmd(cmd)}", flush=True)
        res = run_cmd(
            cmd,
            timeout=timeout,
            env=env,
            stream_prefix="    | " if stream else None,
        )
        if res.stdout.strip():
            out_chunks.append(res.stdout.strip())
        if res.stderr.strip():
            err_chunks.append(res.stderr.strip())
        if res.returncode != 0:
            return subprocess.CompletedProcess(
                args=cmd,
                returncode=res.returncode,
                stdout="\n".join(out_chunks),
                stderr="\n".join(err_chunks),
            )
    return subprocess.CompletedProcess(
        args=last_cmd,
        returncode=0,
        stdout="\n".join(out_chunks),
        stderr="\n".join(err_chunks),
    )


def run_cmds_elevated_windows(
    cmds: list[list[str]],
    timeout: int = 300,
) -> subprocess.CompletedProcess[str]:
    """Run commands sequentially in a single elevated Windows prompt and capture output + exit code."""
    if os.name != "nt":
        return subprocess.CompletedProcess(
            args=cmds[-1] if cmds else [],
            returncode=1,
            stdout="",
            stderr="Automatic UAC elevation is only supported on Windows.",
        )

    for cmd in cmds:
        print(f"[*] Running (elevated): {format_cmd(cmd)}", flush=True)

    with tempfile.TemporaryDirectory(prefix="resolve_tex_elev_", ignore_cleanup_errors=True) as tmp_dir:
        tmp_path = Path(tmp_dir)
        script_path = tmp_path / "run_elevated.cmd"
        out_path = tmp_path / "output.log"
        rc_path = tmp_path / "exitcode.txt"

        lines = ["@echo off", "chcp 65001 >nul", "set RC=0", "set TEXLIVE_PREFER_OWN=1"]
        for cmd in cmds:
            cmdline = subprocess.list2cmdline(cmd).replace("%", "%%")
            lines.append(f'call {cmdline} >> "{out_path}" 2>&1')
            lines.append("set RC=%ERRORLEVEL%")
            lines.append('if not "%RC%"=="0" goto :done')
        lines.append(":done")
        lines.append(f'>"{rc_path}" echo %RC%')
        lines.append("exit /b %RC%")
        script_path.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")

        ps_script = str(script_path).replace("'", "''")
        ps_cmd = [
            "powershell.exe",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            f"Start-Process -FilePath '{ps_script}' -Verb RunAs -Wait",
        ]
        launch = run_cmd(ps_cmd, timeout=timeout)

        output = out_path.read_text(encoding="utf-8", errors="replace") if out_path.is_file() else ""
        if not rc_path.is_file():
            err = combine_output(launch) or "Elevated process did not complete (UAC prompt may have been cancelled)."
            return subprocess.CompletedProcess(
                args=cmds[-1] if cmds else ps_cmd,
                returncode=1,
                stdout=output,
                stderr=err,
            )

        try:
            rc = int(rc_path.read_text(encoding="utf-8", errors="replace").strip())
        except ValueError:
            rc = 1

        return subprocess.CompletedProcess(
            args=cmds[-1] if cmds else ps_cmd,
            returncode=rc,
            stdout=output,
            stderr="",
        )


def verify_file_installed(env: TeXEnvironment, filename: str) -> tuple[bool | None, str]:
    """Verify via the engine's sibling kpsewhich that filename actually resolves on disk."""
    kpse_hits = find_in_dirs([env.engine_path.parent, env.raw_engine_path.parent], ["kpsewhich"])
    if not kpse_hits:
        return None, ""

    kpse = str(kpse_hits[0])
    progname = env.raw_engine_path.stem.lower()
    for cmd in ([kpse, f"-progname={progname}", filename], [kpse, filename]):
        res = run_cmd(cmd, timeout=15)
        lines = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
        if res.returncode == 0 and lines and Path(lines[0]).exists():
            return True, lines[0]
    return False, ""


def refresh_filename_db(env: TeXEnvironment, admin: bool, elevate_windows: bool = False) -> bool:
    """Refresh TeX Live ls-R (mktexlsr) or MiKTeX FNDB."""
    if env.distro == "texlive":
        mktexlsr = find_mktexlsr(env)
        if not mktexlsr:
            return False
        cmd = [str(mktexlsr)]
        if elevate_windows and os.name == "nt" and not is_process_elevated():
            return run_cmds_elevated_windows([cmd], timeout=120).returncode == 0
        print(f"[*] Running: {format_cmd(cmd)}", flush=True)
        return run_cmd(cmd, timeout=120, env=texlive_subprocess_env()).returncode == 0

    if env.distro == "miktex" and env.manager_path:
        cmd = [str(env.manager_path)]
        if admin:
            cmd.append("--admin")
        cmd.extend(["--disable-installer", "fndb", "refresh"])
        print(f"[*] Running: {format_cmd(cmd)}", flush=True)
        return run_cmd(cmd, timeout=120).returncode == 0

    return False


def prompt_user_selection(
    env: TeXEnvironment,
    missing_file: str,
    candidates: list[str],
    repo: str | None,
    usermode: bool,
    admin: bool,
    auto_yes: bool,
    disable_prefetch: bool = False,
) -> str | None:
    """Confirm with the user before mutating their TeX environment."""
    if len(candidates) == 1:
        pkg = candidates[0]
        cmd = build_install_command(
            env, pkg, repo, usermode, admin, disable_prefetch=disable_prefetch
        )
        print(f"[*] Matched '{missing_file}' -> package '{pkg}' ({env.distro}).")
        print(f"    Command: {format_cmd(cmd)}")
        if auto_yes:
            return pkg
        if not sys.stdin.isatty():
            print("[!] Non-interactive terminal and --yes not set. Skipping installation.")
            return None
        try:
            reply = input(f"    Install '{pkg}'? [y/N]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        return pkg if reply in {"y", "yes"} else None

    print(f"[*] Multiple packages provide '{missing_file}':")
    for idx, pkg in enumerate(candidates, 1):
        print(f"    [{idx}] {pkg}")
    if auto_yes or not sys.stdin.isatty():
        print("[!] Ambiguous package match; please install the desired package manually.")
        return None
    try:
        choice = input(f"    Choose package [1-{len(candidates)}] or press Enter to cancel: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None
    if choice.isdigit():
        num = int(choice)
        if 1 <= num <= len(candidates):
            return candidates[num - 1]
    return None


def print_offline_or_repo_advice(env: TeXEnvironment, missing_file: str, detail: str) -> None:
    print(f"\n[!] Could not reach or read the configured {env.distro} package repository.")
    if detail:
        print(f"    Details: {detail}")
    print("\nOptions to resolve this:")
    print(f"  1. Check your network, proxy, or repository settings, then install just the package supplying '{missing_file}'.")
    print("  2. Pass a valid local repository mirror or mounted ISO with `--repo <path>`.")
    print(f"  3. If '{missing_file}' is a standalone style/class file, place it in the project folder or your local TEXMFHOME.")
    print("  4. If you frequently compile offline with unknown dependencies, consider installing a larger TeX collection or full distribution.")


def print_unresolvable_advice(env: TeXEnvironment, missing: MissingResource, db_was_synced: bool) -> None:
    if missing.kind == MissingKind.LOCAL_ASSET:
        print(f"\n[!] Missing local asset: '{missing.name}'")
        print("    This is a project file (image, bibliography, or data file), not a TeX package.")
        print("    Verify the file path, filename case, and working directory.")
    elif missing.kind == MissingKind.PROJECT_FILE:
        print(f"\n[!] Missing project/input file: '{missing.name}'")
        print("    Check for a typo in \\input / \\include / \\documentclass, or copy the local file into the project directory.")
    elif missing.kind == MissingKind.FONT:
        print(f"\n[!] Missing font: '{missing.name}'")
        print("    For XeLaTeX/LuaLaTeX fontspec errors, install the font at the OS level or verify its exact system name.")
        print("    For TeX font metrics (.tfm), install the corresponding font package in your TeX distribution.")
    else:
        print(f"\n[!] '{missing.name}' was not found in the {env.distro} package catalog.")
        print("    Possible causes:")
        print("      - A typo in \\usepackage{...} or \\documentclass{...}.")
        print("      - A private, journal, or university template file (place it next to the .tex file or in TEXMFHOME).")
        if env.distro == "miktex" and not db_was_synced:
            print("      - An outdated local MiKTeX package database (re-run with `--sync-db` or run `miktex packages update-package-database`).")
        print("      - A package not distributed by this TeX distribution.")


def handle_manager_error(
    env: TeXEnvironment,
    missing_file: str,
    err_kind: str,
    detail: str,
) -> None:
    if err_kind == "network":
        print_offline_or_repo_advice(env, missing_file, detail)
    elif err_kind == "os_managed":
        print(f"\n[!] {detail}")
    elif err_kind == "permission":
        print(f"\n[!] Permission error in {env.distro}: {detail}")
        if env.distro == "miktex":
            print("    For a shared MiKTeX setup, re-run elevated with `--admin`, or use `--user` for per-user installs.")
        else:
            print("    Re-run with elevated privileges or use `--usermode` if configured.")
    elif err_kind == "version":
        print(f"\n[!] TeX Live release mismatch with repository: {detail}")
        print("    Point --repo to a historic archive matching your TeX Live year, or upgrade TeX Live.")
    elif err_kind == "self_update":
        print(f"\n[!] TeX Live requires updating tlmgr itself before installing packages:\n{detail}")
    elif err_kind == "verification":
        print(f"\n[!] Repository signature/checksum verification failed:\n{detail}")
        print(f"    The configured mirror may be out of sync or missing keys. Try passing `--repo {FALLBACK_CTAN_REPO}`.")
    elif err_kind == "timeout":
        print(f"\n[!] Package manager timed out (stalled mirror or blocked UAC/downloader):\n{detail}")
        print(f"    Retry with `--repo {FALLBACK_CTAN_REPO}` or check if a Windows UAC prompt was waiting.")
    else:
        print(f"\n[!] Package manager operation failed:\n{detail}")


def main() -> None:
    if sys.version_info < (3, 10):
        print("[!] resolve_tex.py requires Python 3.10 or newer.")
        sys.exit(2)

    parser = argparse.ArgumentParser(
        description="Diagnose missing LaTeX files and optionally install packages via the build's own TeX distribution."
    )
    parser.add_argument("tex_file", type=Path, help="Path to the .tex file")
    parser.add_argument("--engine", default="xelatex", help="TeX engine name or full executable path")
    parser.add_argument("--manager", type=Path, default=None, help="Explicit path to tlmgr or miktex executable")
    parser.add_argument("--repo", default=None, help="Explicit package repository URL or local directory")
    parser.add_argument("--usermode", action="store_true", help="Use TeX Live usermode (`tlmgr --usermode`)")

    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument("--admin", action="store_true", help="Force MiKTeX administrator mode (`miktex --admin`)")
    mode_group.add_argument("--user", action="store_true", help="Force MiKTeX user mode even on a shared install")

    parser.add_argument(
        "--sync-db",
        action="store_true",
        help="Refresh MiKTeX package database (from --repo if given) before lookup",
    )
    parser.add_argument("--yes", action="store_true", help="Confirm DB syncs and unambiguous installs without prompting")
    parser.add_argument("--max-retries", type=int, default=10, help="Maximum compile/install iterations")
    parser.add_argument(
        "--timeout",
        type=int,
        default=300,
        help="Per-compilation timeout in seconds (default 300)",
    )
    parser.add_argument(
        "--engine-arg",
        action="append",
        default=[],
        help="Extra argument passed to the TeX engine (repeatable)",
    )
    args = parser.parse_args()

    if args.max_retries < 1:
        print(f"[!] --max-retries must be >= 1, got {args.max_retries}.")
        sys.exit(2)
    if args.timeout < 1:
        print(f"[!] --timeout must be >= 1, got {args.timeout}.")
        sys.exit(2)

    tex_file = args.tex_file.resolve()
    if not tex_file.is_file():
        print(f"[!] File not found: {tex_file}")
        sys.exit(2)

    try:
        env = detect_environment(args.engine, args.manager)
    except FileNotFoundError as exc:
        print(f"[!] {exc}")
        sys.exit(2)
    except RuntimeError as exc:
        print(f"[!] {exc}")
        sys.exit(2)

    print(f"[*] Engine:       {env.engine_path}")
    print(f"[*] Distribution: {env.distro} ({env.version_banner})")
    print(f"[*] Manager:      {env.manager_path or 'not found'}")
    if env.os_managed:
        print("[*] Mode:         OS-managed TeX Live detected")
    for note in env.manager_notes:
        print(f"[*] Note:         {note}")

    use_admin = False
    if env.distro == "miktex":
        try:
            use_admin, mode_msg = resolve_miktex_admin_mode(env, args.admin, args.user)
        except RuntimeError as exc:
            print(f"[!] {exc}")
            sys.exit(2)
        if mode_msg:
            print(f"[*] {mode_msg}")

    attempted_files: set[str] = set()
    miktex_db_synced = False
    tlmgr_prefetch_supported: bool | None = None

    for attempt in range(1, args.max_retries + 1):
        print(f"\n--- Compilation Attempt {attempt} ---")
        code, log_text, log_path = compile_document(env, tex_file, args.engine_arg, timeout=args.timeout)

        if code == 0:
            print("[+] Compilation succeeded.")
            sys.exit(0)

        missing = parse_missing_resource(log_text)
        if not missing:
            # Surface timeout / OS errors hidden in stderr before the generic message.
            runner_errors = [line for line in log_text.splitlines()
                             if "Command timed out" in line or "OS error executing command" in line]
            if runner_errors:
                print("[!] Compilation failed before producing a usable log:")
                for line in runner_errors:
                    print(f"    {line}")
                sys.exit(2)
            print("[!] Compilation failed, and no missing-file error was detected.")
            if log_path.is_file():
                print(f"    Inspect the log file: {log_path}")
            else:
                print("    No .log file was produced.")
            sys.exit(1)

        print(f"[!] Detected error: {missing.raw_message}")

        if missing.kind != MissingKind.PACKAGE_CANDIDATE:
            print_unresolvable_advice(env, missing, miktex_db_synced)
            sys.exit(1)

        if missing.name in attempted_files:
            print(f"[!] '{missing.name}' is still missing after an installation attempt. Stopping.")
            sys.exit(2)
        attempted_files.add(missing.name)

        if not re.fullmatch(r"[A-Za-z0-9._+-]+", missing.name):
            print(f"\n[!] '{missing.name}' is not a valid installable package name; "
                  "refusing to pass it to the package manager.")
            print_unresolvable_advice(env, missing, miktex_db_synced)
            sys.exit(2)

        effective_repo = args.repo
        lookup_fallbacks = list(FALLBACK_CTAN_REPOS) if effective_repo is None else []
        if env.distro == "texlive":
            lookup = lookup_texlive(env, missing.name, effective_repo, args.usermode)
            while lookup.error_kind in {"network", "verification", "timeout"} and lookup_fallbacks:
                next_repo = lookup_fallbacks.pop(0)
                print(
                    f"[*] TeX Live mirror failed ({lookup.error_kind}); "
                    f"retrying lookup via {next_repo}...",
                    flush=True,
                )
                effective_repo = next_repo
                lookup = lookup_texlive(env, missing.name, effective_repo, args.usermode)
        elif env.distro == "miktex":
            if not env.manager_path:
                lookup = LookupResult(
                    [], [], "other",
                    f"No verified miktex CLI matched {env.engine_path}. Pass --manager <path-to-miktex> to specify it.",
                )
            else:
                if not miktex_db_synced and (args.repo or args.sync_db):
                    reason = (
                        f"MiKTeX `packages list` only reads the local package database; "
                        f"syncing from `--repo {args.repo}` is required to query that repository."
                        if args.repo
                        else "Refreshing MiKTeX package database before lookup (--sync-db)."
                    )
                    status, err_kind, detail = maybe_sync_miktex_db(
                        env,
                        admin=use_admin,
                        repo=args.repo,
                        reason=reason,
                        allow_auto=(args.sync_db or args.yes),
                        allow_skip=(args.repo is None),
                    )
                    if status == "synced":
                        miktex_db_synced = True
                    elif status == "error":
                        handle_manager_error(env, missing.name, err_kind or "other", detail)
                        sys.exit(2)
                    elif status == "cancelled":
                        print("[*] Cancelled by user.")
                        sys.exit(2)

                lookup = lookup_miktex_local_db(env, missing.name, use_admin)

                if (
                    not lookup.error_kind
                    and not lookup.packages
                    and not lookup.already_installed
                    and not miktex_db_synced
                ):
                    status, err_kind, detail = maybe_sync_miktex_db(
                        env,
                        admin=use_admin,
                        repo=args.repo,
                        reason=(
                            f"'{missing.name}' was not found in MiKTeX's local package database. "
                            "The database may be outdated."
                        ),
                        allow_auto=args.yes,
                        allow_skip=True,
                    )
                    if status == "synced":
                        miktex_db_synced = True
                        lookup = lookup_miktex_local_db(env, missing.name, use_admin)
                    elif status == "error":
                        handle_manager_error(env, missing.name, err_kind or "other", detail)
                        sys.exit(2)
                    elif status == "cancelled":
                        print("[*] Cancelled by user.")
                        sys.exit(2)
        else:
            print("[!] Unsupported or unrecognized TeX distribution; cannot map packages automatically.")
            sys.exit(2)

        if lookup.error_kind:
            handle_manager_error(env, missing.name, lookup.error_kind, lookup.error_detail)
            sys.exit(2)

        if lookup.already_installed and not lookup.packages:
            print(
                f"\n[!] MiKTeX reports '{missing.name}' belongs to already-installed package(s): "
                f"{', '.join(lookup.already_installed)}."
            )
            fndb_cmd = "miktex --admin fndb refresh" if use_admin else "miktex fndb refresh"
            print(f"    Try refreshing the file name database (`{fndb_cmd}`) or verify --admin vs. --user mode.")
            sys.exit(2)

        if not lookup.packages:
            print_unresolvable_advice(env, missing, miktex_db_synced)
            sys.exit(2)

        if env.distro == "texlive" and tlmgr_prefetch_supported is None:
            tlmgr_prefetch_supported = tlmgr_supports_prefetch(env)
        disable_prefetch = bool(tlmgr_prefetch_supported)

        chosen_pkg = prompt_user_selection(
            env,
            missing.name,
            lookup.packages,
            effective_repo,
            args.usermode,
            use_admin,
            args.yes,
            disable_prefetch=disable_prefetch,
        )
        if not chosen_pkg:
            print("[*] Cancelled by user.")
            sys.exit(2)

        use_elevation = (
            env.distro == "texlive"
            and not args.usermode
            and os.name == "nt"
            and not is_process_elevated()
            and not is_texlive_writable(env.texmf_root)
        )
        need_self_update = False
        self_update_attempts = 0
        fallback_queue = list(lookup_fallbacks)
        did_fndb_refresh = False
        no_persistent = False
        verbose_tlmgr = False
        tl_env = texlive_subprocess_env() if env.distro == "texlive" else None
        installed_ok = False
        resolved_path = ""
        inst_res = subprocess.CompletedProcess(args=[], returncode=1, stdout="", stderr="")
        inst_detail = ""
        inst_err_kind = "other"

        for _ in range(len(FALLBACK_CTAN_REPOS) + 3):
            install_cmd = build_install_command(
                env,
                chosen_pkg,
                effective_repo,
                args.usermode,
                use_admin,
                no_persistent=no_persistent,
                disable_prefetch=disable_prefetch,
                verbose=verbose_tlmgr,
            )
            batch: list[list[str]] = []
            if env.distro == "texlive" and need_self_update:
                batch.append(
                    build_texlive_self_update_cmd(
                        env,
                        effective_repo,
                        no_persistent=no_persistent,
                        disable_prefetch=disable_prefetch,
                        verbose=verbose_tlmgr,
                    )
                )
                self_update_attempts += 1
            batch.append(install_cmd)
            if env.distro == "texlive":
                mktexlsr = find_mktexlsr(env)
                if mktexlsr and (use_elevation or need_self_update):
                    batch.append([str(mktexlsr)])

            install_timeout = 240 if need_self_update else 120
            if use_elevation:
                print(
                    "[*] TeX Live tree requires administrator rights; requesting Windows elevation (UAC)...",
                    flush=True,
                )
                inst_res = run_cmds_elevated_windows(batch, timeout=install_timeout)
            else:
                inst_res = run_cmds_sequential(batch, timeout=install_timeout, env=tl_env, stream=True)

            inst_detail = combine_output(inst_res)
            inst_err_kind = classify_manager_error(inst_res.stderr, inst_res.stdout)

            # Ground-truth check: never trust exit code 0 without verifying via kpsewhich
            found, resolved_path = verify_file_installed(env, missing.name)
            if inst_res.returncode == 0 and found is True:
                installed_ok = True
                break

            if inst_res.returncode == 0 and found is None and inst_err_kind == "other":
                installed_ok = True
                break

            if inst_res.returncode == 0 and found is False and inst_err_kind == "other" and not did_fndb_refresh:
                did_fndb_refresh = True
                if refresh_filename_db(env, use_admin, elevate_windows=use_elevation):
                    found, resolved_path = verify_file_installed(env, missing.name)
                    if found is True:
                        installed_ok = True
                        break

            # Automated recovery 1: tlmgr requires `update --self` (once; a second
            # self_update means the configured mirror is stale -> fall back to CTAN)
            if env.distro == "texlive" and inst_err_kind == "self_update" and self_update_attempts < 1:
                if args.usermode:
                    break
                print(
                    "[*] tlmgr requires a self-update before installing packages; "
                    "running `tlmgr update --self` automatically...",
                    flush=True,
                )
                need_self_update = True
                continue

            # Automated recovery 2: Windows permission error -> retry via UAC elevation
            if (
                env.distro == "texlive"
                and inst_err_kind == "permission"
                and os.name == "nt"
                and not use_elevation
                and not is_process_elevated()
                and not args.usermode
            ):
                print("[*] Permission error detected; retrying with Windows elevation (UAC)...", flush=True)
                use_elevation = True
                continue

            # Automated recovery 3: mirror / network / timeout / persistent self_update -> next direct mirror
            if (
                env.distro == "texlive"
                and inst_err_kind in {"network", "verification", "self_update", "timeout"}
                and (fallback_queue or not no_persistent)
            ):
                if fallback_queue:
                    effective_repo = fallback_queue.pop(0)
                no_persistent = True
                verbose_tlmgr = True
                print(
                    f"[!] Previous install attempt failed ({inst_err_kind}, exit={inst_res.returncode}); "
                    f"retrying via {effective_repo or 'configured mirror'} with --no-persistent-downloads -v...",
                    flush=True,
                )
                continue

            break

        if not installed_ok:
            if inst_res.returncode == 0:
                print(f"\n[!] '{chosen_pkg}' install exited 0, but '{missing.name}' is still missing from kpsewhich.")
            if inst_err_kind != "other":
                handle_manager_error(env, missing.name, inst_err_kind, inst_detail)
            elif inst_detail:
                print(f"    Package manager output:\n{inst_detail}")
            sys.exit(2)

        if resolved_path:
            print(f"[+] Installed '{chosen_pkg}' (verified: {resolved_path}). Retrying compilation...")
        else:
            print(f"[+] Installed '{chosen_pkg}'. Retrying compilation...")

    print("[!] Reached maximum retry limit without a clean build.")
    sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[*] Interrupted.")
        sys.exit(2)
