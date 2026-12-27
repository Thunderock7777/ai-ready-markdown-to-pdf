#!/usr/bin/env python3
"""
Safe, distribution-aware LaTeX missing-file diagnoser, package resolver, and
TEXMFHOME font auto-installer.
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
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request


class MissingKind(Enum):
    PACKAGE_CANDIDATE = auto()  # .sty, .cls, .def, .fd, .cfg, .tfm, etc.
    FONT_FAMILY = auto()        # fontspec missing OpenType/TrueType font family
    PROJECT_FILE = auto()       # .tex or path-qualified local input
    LOCAL_ASSET = auto()        # images, bib, csv, etc.


@dataclass
class MiKTeXReport:
    shared: bool | None = None
    install_roots: list[Path] = field(default_factory=list)
    user_data_root: Path | None = None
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
    texmf_home: Path | None = None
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


@dataclass
class FontInstallResult:
    status: str                     # "installed", "network_error", "not_found", "io_error"
    files: list[Path] = field(default_factory=list)
    detail: str = ""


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


def run_cmd(
    cmd: list[str],
    cwd: Path | None = None,
    timeout: int = 120,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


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
    return norm in {
        os.path.normcase("/usr"),
        os.path.normcase("/usr/local"),
        os.path.normcase("/opt"),
    }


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


def query_verified_kpsewhich(
    raw_engine: Path,
    resolved_engine: Path,
    var_name: str,
) -> str | None:
    """Query kpsewhich for a TeX variable, accepting only a kpsewhich belonging to the engine."""
    sibling_dirs = [resolved_engine.parent, raw_engine.parent]
    kpse_candidates = find_in_dirs(sibling_dirs, ["kpsewhich"])
    for kpse in kpse_candidates:
        try:
            kpse_resolved = kpse.resolve()
            root_res = run_cmd([str(kpse), "-var-value=TEXMFROOT"], timeout=15)
        except (OSError, subprocess.SubprocessError):
            continue

        root_val = root_res.stdout.strip()
        same_bin_dir = same_path(kpse_resolved.parent, resolved_engine.parent)
        root_contains_engine = False
        if root_res.returncode == 0 and root_val and Path(root_val).exists():
            root_path = Path(root_val).resolve()
            root_contains_engine = (
                not is_broad_system_dir(root_path) and path_is_within(resolved_engine, root_path)
            )

        if not (same_bin_dir or root_contains_engine):
            continue

        if var_name == "TEXMFROOT":
            return root_val if (root_res.returncode == 0 and root_val) else None

        try:
            var_res = run_cmd([str(kpse), f"-var-value={var_name}"], timeout=15)
        except (OSError, subprocess.SubprocessError):
            continue
        val = var_res.stdout.strip()
        if var_res.returncode == 0 and val:
            return val
    return None


def infer_texlive_root(raw_engine: Path, resolved_engine: Path) -> Path | None:
    """Determine TEXMFROOT for the specific TeX Live engine being executed."""
    val = query_verified_kpsewhich(raw_engine, resolved_engine, "TEXMFROOT")
    if val and Path(val).exists():
        return Path(val).resolve()

    for start in (resolved_engine.parent, raw_engine.parent):
        for ancestor in (start, *start.parents):
            if (ancestor / "texmf-dist").is_dir() or (ancestor / "tlpkg").is_dir():
                return ancestor.resolve()
    return None


def infer_texlive_home(raw_engine: Path, resolved_engine: Path) -> Path:
    """Determine TEXMFHOME (user personal TeX tree) for TeX Live."""
    val = query_verified_kpsewhich(raw_engine, resolved_engine, "TEXMFHOME")
    if val:
        # Handle brace-list edge cases by picking the first entry
        first_entry = val.strip("{}").split(",")[0].strip()
        if first_entry:
            return Path(os.path.expandvars(first_entry)).expanduser()
    return Path.home() / "texmf"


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
        elif key == "UserData":
            if value:
                report.user_data_root = Path(value)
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

    for root in report.install_roots:
        if not is_broad_system_dir(root) and path_is_within(resolved_engine, root):
            return True, f"install root {root} owns engine binary"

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

    cand_cli_release: str | None = None
    try:
        ver_res = run_cmd([str(cand), "--version"], timeout=15)
        if ver_res.returncode == 0:
            cand_cli_release = parse_miktex_release(ver_res.stdout + "\n" + ver_res.stderr)
    except (OSError, subprocess.SubprocessError):
        return False, None, "failed to execute candidate"

    if engine_release and cand_cli_release and engine_release != cand_cli_release:
        return False, None, f"release={cand_cli_release} != engine release {engine_release}"

    cand_report: MiKTeXReport | None = None
    cand_initexmf_hits = find_in_dirs([cand_resolved.parent, cand.parent], ["initexmf"])
    for init_bin in cand_initexmf_hits:
        init_resolved = init_bin.resolve()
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
        return False, cand_report, detail

    if engine_report is not None:
        for root in engine_report.install_roots:
            if not is_broad_system_dir(root) and path_is_within(cand_resolved, root):
                return True, engine_report, f"candidate binary is within engine install root {root}"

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
) -> tuple[Path | None, MiKTeXReport | None, list[str]]:
    notes: list[str] = []
    engine_release = parse_miktex_release(engine_banner)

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
        return explicit_manager, final_report, notes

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
            return cand, final_report, notes
        notes.append(f"Skipped mismatched {label} miktex candidate at {cand} ({detail}).")

    return None, engine_report, notes


def detect_environment(engine: str, explicit_manager: Path | None = None) -> TeXEnvironment:
    """Resolve the exact compiler binary and bind it to its own distribution and manager."""
    raw_engine, engine_path = resolve_engine_paths(engine)

    if explicit_manager is not None:
        resolved_mgr = explicit_manager.resolve()
        if not resolved_mgr.is_file():
            raise FileNotFoundError(f"Explicit --manager path does not exist: {explicit_manager}")
        explicit_manager = resolved_mgr

    ver = run_cmd([str(engine_path), "--version"], timeout=15)
    banner = (ver.stdout + "\n" + ver.stderr).strip()
    first_line = banner.splitlines()[0] if banner else ""

    if "MiKTeX" in banner:
        mgr, report, notes = discover_miktex_manager(
            raw_engine, engine_path, banner, explicit_manager
        )
        shared = report.shared if report else None
        roots = report.install_roots if report else []
        user_texmf = report.user_data_root if (report and report.user_data_root) else None
        if user_texmf is None:
            kpse_home = query_verified_kpsewhich(raw_engine, engine_path, "TEXMFHOME")
            if kpse_home:
                user_texmf = Path(os.path.expandvars(kpse_home.strip("{}").split(",")[0])).expanduser()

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
            texmf_home=user_texmf,
            miktex_roots=roots,
            version_banner=first_line,
            manager_notes=notes,
        )

    if "TeX Live" in banner:
        texmf_root = infer_texlive_root(raw_engine, engine_path)
        texmf_home = infer_texlive_home(raw_engine, engine_path)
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
            texmf_home=texmf_home,
            version_banner=first_line,
            manager_notes=notes,
        )

    return TeXEnvironment(
        engine_path=engine_path,
        raw_engine_path=raw_engine,
        distro="unknown",
        manager_path=explicit_manager,
        texmf_home=Path.home() / "texmf",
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
) -> tuple[int, str]:
    """Run the real compiler in the document directory without triggering silent installs."""
    cmd = [
        str(env.engine_path),
        "-interaction=nonstopmode",
        "-file-line-error",
    ]
    if env.distro == "miktex":
        cmd.append("--disable-installer")

    cmd.extend(extra_args)
    cmd.append(tex_file.name)

    res = run_cmd(cmd, cwd=tex_file.parent, timeout=180)
    log_path = tex_file.with_suffix(".log")
    if log_path.is_file():
        log_text = log_path.read_text(encoding="utf-8", errors="replace")
    else:
        log_text = res.stdout + "\n" + res.stderr
    return res.returncode, log_text


def unwrap_tex_log(log_text: str) -> str:
    """Rejoin TeX log lines wrapped at the standard 79-character column boundary."""
    lines = log_text.splitlines()
    out: list[str] = []
    buf = ""
    for line in lines:
        if buf:
            buf += line
            if len(line) < 79:
                out.append(buf)
                buf = ""
        elif len(line) == 79:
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

    if ext == ".tex" or ext == "":
        return MissingKind.PROJECT_FILE

    if ext in INSTALLABLE_EXTENSIONS:
        return MissingKind.PACKAGE_CANDIDATE

    return MissingKind.PROJECT_FILE


def parse_missing_resource(log_text: str) -> MissingResource | None:
    """Extract and classify the first fatal missing-file or missing-font error."""
    for text in (unwrap_tex_log(log_text), log_text):
        # 1. fontspec missing font family (XeLaTeX / LuaLaTeX)
        m = re.search(
            r'Package fontspec Error:\s*(?:\n\(fontspec\)\s*)?The font\s+"([^"]+)"\s*(?:\n\(fontspec\)\s*)?cannot be found',
            text,
        )
        if m:
            return MissingResource(m.group(1).strip(), MissingKind.FONT_FAMILY, m.group(0))

        # 2. TeX font metric (.tfm) -> resolvable via TeX distribution packages
        m = re.search(
            r"Font\s+[^\n]+=\s*([^\s\"']+)\s+.*?not loadable:\s*Metric \(TFM\) file not found",
            text,
        )
        if m:
            raw_font = m.group(1).strip()
            tfm_name = raw_font if raw_font.lower().endswith(".tfm") else f"{raw_font}.tfm"
            return MissingResource(tfm_name, MissingKind.PACKAGE_CANDIDATE, m.group(0))

        # 3. Standard LaTeX missing file error
        m = re.search(r"(!\s*LaTeX Error:\s*File\s+[`']([^`'\r\n]+)'\s+not found\.)", text)
        if m:
            start = max(0, m.start() - 300)
            context = text[start:m.end() + 200]
            fname = m.group(2).strip()
            return MissingResource(fname, classify_missing_file(fname, context), m.group(1))

        # 4. Plain TeX \input / \include missing file
        m = re.search(r"(!\s*I can't find file\s+[`']([^`'\r\n]+)'\.)", text)
        if m:
            fname = m.group(2).strip()
            return MissingResource(fname, classify_missing_file(fname, m.group(0)), m.group(1))

    return None


def classify_manager_error(stderr: str, stdout: str = "") -> str:
    combined = (stderr + "\n" + stdout).lower()
    if any(k in combined for k in (
        "permission denied", "not writable", "access is denied",
        "administrator", "cannot create", "cannot write", "elevated",
        "requires admin", "shared setup",
    )):
        return "permission"
    if any(k in combined for k in (
        "older than remote repository", "cross release", "tlpdb version",
    )):
        return "version"
    if any(k in combined for k in (
        "cannot contact", "could not resolve", "temporary failure in name resolution",
        "connection refused", "timed out", "network is unreachable", "proxy",
        "repository seems to be offline", "cannot setup tlpdb", "failed to download",
        "not a local package repository", "cannot open", "curl", "wget", "http",
        "ssl", "dns", "no internet", "host not found",
    )):
        return "network"
    return "other"


def get_texmf_font_dir(env: TeXEnvironment) -> Path:
    base = env.texmf_home if env.texmf_home is not None else (Path.home() / "texmf")
    return base / "fonts" / "truetype" / "auto-fonts"


def refresh_font_cache(env: TeXEnvironment, use_admin: bool = False) -> list[str]:
    """Refresh TeX Live / MiKTeX fontconfig and file name databases after adding fonts to TEXMFHOME."""
    actions: list[str] = []
    sibling_dirs = [env.engine_path.parent, env.raw_engine_path.parent]

    if env.distro == "miktex" and env.manager_path:
        fndb_cmd = [str(env.manager_path)]
        if use_admin:
            fndb_cmd.append("--admin")
        fndb_cmd.extend(["fndb", "refresh"])
        try:
            res = run_cmd(fndb_cmd, timeout=60)
            if res.returncode == 0:
                actions.append("Refreshed MiKTeX file name database (`miktex fndb refresh`).")
        except (OSError, subprocess.SubprocessError):
            pass

    fc_hits = find_in_dirs(sibling_dirs, ["fc-cache"])
    if fc_hits:
        try:
            res = run_cmd([str(fc_hits[0]), "-f"], timeout=90)
            if res.returncode == 0:
                actions.append(f"Refreshed fontconfig cache (`{fc_hits[0].name} -f`).")
            else:
                detail = (res.stderr or res.stdout).strip()
                actions.append(f"WARNING: `{fc_hits[0].name} -f` returned non-zero: {detail}")
        except (OSError, subprocess.SubprocessError) as exc:
            actions.append(f"WARNING: Could not execute `{fc_hits[0].name}`: {exc}")
    else:
        actions.append("Note: `fc-cache` not found beside engine; XeLaTeX may still load fonts directly.")

    return actions


def download_google_font_to_texmf(
    font_family: str,
    dest_dir: Path,
    timeout: int = 20,
) -> FontInstallResult:
    """
    Fetch static .ttf/.otf files for a font family from Google Fonts and stage them
    atomically into dest_dir (inside TEXMFHOME) without touching Windows system fonts.
    """
    # Strip optional fontspec style/feature suffixes like ":mode=node" or "/B"
    clean_family = re.split(r"[:/]", font_family, maxsplit=1)[0].strip()
    if not clean_family:
        return FontInstallResult(status="not_found", detail="Empty font family name.")

    query = urllib.parse.quote_plus(clean_family)
    candidate_urls = [
        f"https://fonts.googleapis.com/css2?family={query}:wght@400;700",
        f"https://fonts.googleapis.com/css2?family={query}",
    ]
    # Non-browser User-Agent instructs Google Fonts CSS API to serve direct .ttf/.otf links
    headers = {"User-Agent": "Python-urllib/3.12"}

    css_text: str | None = None
    last_http_error: urllib.error.HTTPError | None = None

    for url in candidate_urls:
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                css_text = resp.read().decode("utf-8", errors="replace")
                break
        except urllib.error.HTTPError as exc:
            last_http_error = exc
            # HTTP 400 commonly means the font lacks one of the requested weights (e.g. 700 Bold);
            # retry with the weightless URL.
            if exc.code == 400:
                continue
            if exc.code == 404:
                return FontInstallResult(
                    status="not_found",
                    detail=f"Google Fonts returned HTTP 404 for '{clean_family}'.",
                )
            return FontInstallResult(
                status="network_error",
                detail=f"Google Fonts HTTP {exc.code}: {exc.reason}",
            )
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            reason = getattr(exc, "reason", exc)
            return FontInstallResult(
                status="network_error",
                detail=f"Network request to fonts.googleapis.com failed: {reason}",
            )

    if css_text is None:
        code = last_http_error.code if last_http_error else "unknown"
        return FontInstallResult(
            status="not_found",
            detail=f"'{clean_family}' is not available on Google Fonts (HTTP {code}).",
        )

    font_urls = re.findall(
        r"url\((https://fonts\.gstatic\.com/[^)\s\"']+\.(?:ttf|otf))\)",
        css_text,
        flags=re.IGNORECASE,
    )
    unique_urls = list(dict.fromkeys(font_urls))
    if not unique_urls:
        return FontInstallResult(
            status="not_found",
            detail=f"Google Fonts returned CSS for '{clean_family}', but no static .ttf/.otf URLs were found.",
        )

    safe_base = re.sub(r"[^A-Za-z0-9_-]+", "", clean_family) or "AutoFont"

    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
        saved_files: list[Path] = []
        with tempfile.TemporaryDirectory(dir=str(dest_dir)) as tmp_dir:
            tmp_path = Path(tmp_dir)
            staged: list[tuple[Path, Path]] = []

            for idx, font_url in enumerate(unique_urls, 1):
                ext = PurePosixPath(urllib.parse.urlparse(font_url).path).suffix.lower() or ".ttf"
                target_name = f"{safe_base}-{idx}{ext}"
                stage_file = tmp_path / target_name
                final_file = dest_dir / target_name

                req = urllib.request.Request(font_url, headers=headers)
                with urllib.request.urlopen(req, timeout=timeout) as resp, open(stage_file, "wb") as out_fp:
                    shutil.copyfileobj(resp, out_fp)

                if stage_file.stat().st_size == 0:
                    return FontInstallResult(
                        status="network_error",
                        detail=f"Downloaded 0-byte font file from {font_url}.",
                    )
                staged.append((stage_file, final_file))

            for stage_file, final_file in staged:
                os.replace(stage_file, final_file)
                saved_files.append(final_file)

        return FontInstallResult(status="installed", files=saved_files)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        if isinstance(exc, urllib.error.URLError):
            return FontInstallResult(
                status="network_error",
                detail=f"Font download interrupted: {exc.reason}",
            )
        return FontInstallResult(
            status="io_error",
            detail=f"Failed writing font files into {dest_dir}: {exc}",
        )


def prompt_font_download(
    font_family: str,
    dest_dir: Path,
    auto_yes: bool,
) -> bool:
    """Confirm with the user before querying Google Fonts and writing into TEXMFHOME."""
    print(f"[*] Missing font family '{font_family}' is not supplied by TeX packages.")
    print(f"    Target TEXMFHOME folder: {dest_dir}")
    if auto_yes:
        return True
    if not sys.stdin.isatty():
        print("[!] Non-interactive terminal and --yes not set. Skipping font download.")
        return False
    reply = input(
        f"    Download '{font_family}' from Google Fonts into TEXMFHOME (without modifying Windows Fonts)? [y/N]: "
    ).strip().lower()
    return reply in {"y", "yes"}


def suggest_os_fallback_font(font_family: str) -> str:
    """Suggest a built-in OS font for \\IfFontExistsTF fallback guidance."""
    lower = font_family.lower()
    if "cherokee" in lower:
        return "Gadugi"
    if any(s in lower for s in (
        "bengali", "devanagari", "tamil", "telugu", "kannada",
        "malayalam", "gujarati", "gurmukhi", "oriya", "sinhala",
    )):
        return "Nirmala UI"
    if any(s in lower for s in ("arabic", "hebrew", "syriac")):
        return "Segoe UI"
    if any(s in lower for s in ("jp", "japanese", "cjk jp")):
        return "Yu Gothic"
    if any(s in lower for s in ("sc", "tc", "chinese", "cjk sc", "cjk tc")):
        return "Microsoft YaHei"
    if any(s in lower for s in ("kr", "korean", "cjk kr")):
        return "Malgun Gothic"
    if any(s in lower for s in ("symbol", "emoji", "math")):
        return "Segoe UI Symbol"
    if "mono" in lower:
        return "Consolas"
    if "serif" in lower:
        return "Times New Roman"
    return "Segoe UI"


def print_font_fallback_advice(
    env: TeXEnvironment,
    font_family: str,
    status: str,
    detail: str,
) -> None:
    font_dir = get_texmf_font_dir(env)
    fallback_font = suggest_os_fallback_font(font_family)

    if status == "network_error":
        print(f"\n[!] Could not download '{font_family}' (offline or network blocked).")
    elif status == "not_found":
        print(f"\n[!] '{font_family}' could not be downloaded from Google Fonts.")
    elif status == "io_error":
        print(f"\n[!] Could not save '{font_family}' into TEXMFHOME.")
    else:
        print(f"\n[!] Missing font family: '{font_family}'")

    if detail:
        print(f"    Details: {detail}")

    print("\nOptions to resolve this:")
    if status == "network_error":
        print("  1. Enable your internet connection and re-run to auto-cache the font in TEXMFHOME")
        print("     (once cached there, future offline builds work without internet).")
    print(f"  2. Copy static .ttf/.otf file(s) for '{font_family}' into:")
    print(f"       {font_dir}")
    print("     (or install them at the OS level) and refresh `fc-cache -f`.")
    print(f"  3. Guard the font in your .tex preamble so offline/clean machines fall back to '{fallback_font}':")
    print(f"       \\IfFontExistsTF{{{font_family}}}{{\\setmainfont{{{font_family}}}}}{{\\setmainfont{{{fallback_font}}}}}")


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

    res = run_cmd(cmd, timeout=60)
    if res.returncode != 0:
        err_kind = classify_manager_error(res.stderr, res.stdout)
        return LookupResult([], [], err_kind, (res.stderr or res.stdout).strip())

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

    print(f"[*] Running: {' '.join(cmd)}")
    res = run_cmd(cmd, timeout=180)
    if res.returncode == 0:
        return True, None, ""
    detail = (res.stderr or res.stdout).strip()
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
        print(f"    Command needed: {' '.join(preview)}")
        if allow_skip:
            print("    Non-interactive terminal without --sync-db/--yes; skipping database refresh.")
            return "skipped", None, ""
        print("    Pass --sync-db (or --yes) to allow refreshing the MiKTeX package database from --repo.")
        return "cancelled", None, ""

    print(f"[*] {reason}")
    print(f"    Command: {' '.join(preview)}")
    if allow_skip:
        reply = input("    Refresh MiKTeX package database now? [y/N]: ").strip().lower()
        if reply not in {"y", "yes"}:
            return "skipped", None, ""
    else:
        reply = input("    Sync MiKTeX package database from --repo now? [y/N/skip]: ").strip().lower()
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
        return LookupResult([], [], err_kind, (res.stderr or res.stdout).strip())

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
) -> list[str]:
    assert env.manager_path is not None
    if env.distro == "texlive":
        cmd = [str(env.manager_path)]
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


def prompt_user_selection(
    env: TeXEnvironment,
    missing_file: str,
    candidates: list[str],
    repo: str | None,
    usermode: bool,
    admin: bool,
    auto_yes: bool,
) -> str | None:
    """Confirm with the user before mutating their TeX environment."""
    if len(candidates) == 1:
        pkg = candidates[0]
        cmd = build_install_command(env, pkg, repo, usermode, admin)
        print(f"[*] Matched '{missing_file}' -> package '{pkg}' ({env.distro}).")
        print(f"    Command: {' '.join(cmd)}")
        if auto_yes:
            return pkg
        if not sys.stdin.isatty():
            print("[!] Non-interactive terminal and --yes not set. Skipping installation.")
            return None
        reply = input(f"    Install '{pkg}'? [y/N]: ").strip().lower()
        return pkg if reply in {"y", "yes"} else None

    print(f"[*] Multiple packages provide '{missing_file}':")
    for idx, pkg in enumerate(candidates, 1):
        print(f"    [{idx}] {pkg}")
    if auto_yes or not sys.stdin.isatty():
        print("[!] Ambiguous package match; please install the desired package manually.")
        return None
    choice = input(f"    Choose package [1-{len(candidates)}] or press Enter to cancel: ").strip()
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
    else:
        print(f"\n[!] Package manager operation failed:\n{detail}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Diagnose missing LaTeX files and optionally install packages/fonts via the build's TeX setup."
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
    parser.add_argument(
        "--no-font-download",
        action="store_true",
        help="Disable automatic Google Fonts download into TEXMFHOME on fontspec errors",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Confirm DB syncs, font downloads, and unambiguous package installs without prompting",
    )
    parser.add_argument("--max-retries", type=int, default=10, help="Maximum compile/install iterations")
    parser.add_argument(
        "--engine-arg",
        action="append",
        default=[],
        help="Extra argument passed to the TeX engine (repeatable)",
    )
    args = parser.parse_args()

    tex_file = args.tex_file.resolve()
    if not tex_file.is_file():
        print(f"[!] File not found: {tex_file}")
        sys.exit(1)

    try:
        env = detect_environment(args.engine, args.manager)
    except FileNotFoundError as exc:
        print(f"[!] {exc}")
        sys.exit(1)

    print(f"[*] Engine:       {env.engine_path}")
    print(f"[*] Distribution: {env.distro} ({env.version_banner})")
    print(f"[*] Manager:      {env.manager_path or 'not found'}")
    if env.texmf_home:
        print(f"[*] TEXMFHOME:    {env.texmf_home}")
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
            sys.exit(1)
        if mode_msg:
            print(f"[*] {mode_msg}")

    attempted_files: set[str] = set()
    attempted_fonts: set[str] = set()
    miktex_db_synced = False

    for attempt in range(1, args.max_retries + 1):
        print(f"\n--- Compilation Attempt {attempt} ---")
        code, log_text, log_path = compile_document(env, tex_file, args.engine_arg)

        if code == 0:
            print("[+] Compilation succeeded.")
            sys.exit(0)

        missing = parse_missing_resource(log_text)
        if not missing:
            print("[!] Compilation failed, and no missing-file error was detected.")
            print(f"    Inspect the log file: {tex_file.with_suffix('.log')}")
            sys.exit(1)

        print(f"[!] Detected error: {missing.raw_message}")

        # --- Branch A: Missing OpenType/TrueType font family (fontspec) ---
        if missing.kind == MissingKind.FONT_FAMILY:
            if missing.name in attempted_fonts:
                print(f"[!] Font '{missing.name}' is still not found after installing to TEXMFHOME. Stopping.")
                print_font_fallback_advice(
                    env,
                    missing.name,
                    status="not_found",
                    detail="Downloaded font family name may not match the requested fontspec name.",
                )
                sys.exit(1)
            attempted_fonts.add(missing.name)

            if args.no_font_download:
                print_font_fallback_advice(
                    env,
                    missing.name,
                    status="disabled",
                    detail="Automatic font download disabled via --no-font-download.",
                )
                sys.exit(1)

            font_dir = get_texmf_font_dir(env)
            if not prompt_font_download(missing.name, font_dir, args.yes):
                print("[*] Cancelled by user.")
                print_font_fallback_advice(env, missing.name, status="cancelled", detail="")
                sys.exit(1)

            print(f"[*] Searching Google Fonts for '{missing.name}'...")
            font_res = download_google_font_to_texmf(missing.name, font_dir)
            if font_res.status != "installed":
                print_font_fallback_advice(env, missing.name, font_res.status, font_res.detail)
                sys.exit(1)

            for saved in font_res.files:
                print(f"[+] Saved: {saved}")
            for cache_note in refresh_font_cache(env, use_admin=use_admin):
                print(f"[*] {cache_note}")
            print(f"[+] Cached '{missing.name}' in TEXMFHOME. Retrying compilation...")
            continue

        # --- Branch B: Non-package project files / assets ---
        if missing.kind != MissingKind.PACKAGE_CANDIDATE:
            print_unresolvable_advice(env, missing, miktex_db_synced)
            sys.exit(1)

        # --- Branch C: TeX package lookup & install ---
        if missing.name in attempted_files:
            print(f"[!] '{missing.name}' is still missing after an installation attempt. Stopping.")
            sys.exit(2)
        attempted_files.add(missing.name)

        if env.distro == "texlive":
            lookup = lookup_texlive(env, missing.name, args.repo, args.usermode)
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

        chosen_pkg = prompt_user_selection(
            env, missing.name, lookup.packages, args.repo, args.usermode, use_admin, args.yes
        )
        if not chosen_pkg:
            print("[*] Cancelled by user.")
            sys.exit(2)

        install_cmd = build_install_command(env, chosen_pkg, args.repo, args.usermode, use_admin)
        print(f"[*] Running: {' '.join(install_cmd)}")
        inst_res = run_cmd(install_cmd, timeout=300)

        if inst_res.returncode != 0:
            err_kind = classify_manager_error(inst_res.stderr, inst_res.stdout)
            detail = (inst_res.stderr or inst_res.stdout).strip()
            handle_manager_error(env, missing.name, err_kind, detail)
            sys.exit(2)

        print(f"[+] Installed '{chosen_pkg}'. Retrying compilation...")

    print("[!] Reached maximum retry limit without a clean build.")
    sys.exit(2)


if __name__ == "__main__":
    main()