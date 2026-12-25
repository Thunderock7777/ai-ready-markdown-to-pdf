#!/usr/bin/env python3
"""
Live end-to-end verifier for the resolve_tex.py UAC elevation + `tlmgr update --self` caveat.
Run from a NORMAL (non-elevated) terminal inside D:\\latex_editor.
"""

from __future__ import annotations

import argparse
import ctypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


# Packages confirmed absent in your local TeX Live tree (first missing one is chosen)
CANDIDATE_PACKAGES: list[tuple[str, str]] = [
    ("kleinbottle", r"Live UAC verification using Klein bottle: \klein."),
    ("tikzpizza", r"Live UAC verification using TikZ pizza: \pizzapic[scale=0.15, slices=4, eaten=1]."),
    ("statusstamp", r"Live UAC verification: \texttt{statusstamp} loaded cleanly."),
    ("footnotenosplit", r"Live UAC verification: \texttt{footnotenosplit} loaded cleanly."),
    ("gradbars", r"Live UAC verification: \texttt{gradbars} loaded cleanly."),
]


def is_elevated() -> bool:
    if os.name == "nt":
        try:
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except Exception:
            return False
    return hasattr(os, "geteuid") and os.geteuid() == 0


def run_tool(tool: str, args: list[str], timeout: int = 30) -> subprocess.CompletedProcess[str]:
    exe = shutil.which(tool)
    if not exe:
        return subprocess.CompletedProcess([tool, *args], 127, "", f"{tool} not found on PATH")
    return subprocess.run(
        [exe, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def kpsewhich_find(filename: str, progname: str = "xelatex") -> str:
    res = run_tool("kpsewhich", [f"-progname={progname}", filename])
    lines = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
    if res.returncode == 0 and lines and Path(lines[0]).exists():
        return lines[0]
    return ""


def get_tlmgr_revision() -> int | None:
    res = run_tool("tlmgr", ["--version"])
    out = res.stdout + "\n" + res.stderr
    m = re.search(r"tlmgr revision\s+(\d+)", out)
    return int(m.group(1)) if m else None


def get_texmf_root() -> Path | None:
    res = run_tool("kpsewhich", ["-var-value=TEXMFROOT"])
    val = res.stdout.strip()
    return Path(val).resolve() if res.returncode == 0 and val and Path(val).exists() else None


def probe_writable(texmf_root: Path | None) -> bool:
    if texmf_root is None:
        return False
    targets = [d for d in (texmf_root / "tlpkg", texmf_root / "texmf-dist") if d.is_dir()] or [texmf_root]
    for target in targets:
        try:
            fd, tmp = tempfile.mkstemp(prefix=".uac_probe_", dir=str(target))
            os.close(fd)
            os.unlink(tmp)
        except OSError:
            return False
    return True


def pick_missing_package(forced: str | None) -> tuple[str, str]:
    if forced:
        if kpsewhich_find(f"{forced}.sty"):
            raise RuntimeError(f"'{forced}.sty' is already installed; pick a missing package or uninstall it first.")
        return forced, rf"Live UAC verification: \texttt{{{forced}}} loaded cleanly."

    for pkg, body in CANDIDATE_PACKAGES:
        if not kpsewhich_find(f"{pkg}.sty"):
            return pkg, body
    raise RuntimeError("All candidate test packages are already installed. Pass --pkg <missing-pkg>.")


def stream_cmd(cmd: list[str], cwd: Path) -> tuple[int, str]:
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    proc = subprocess.Popen(
        cmd,
        cwd=str(cwd),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
        env=env,
    )
    lines: list[str] = []
    assert proc.stdout is not None
    for line in proc.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        lines.append(line)
    rc = proc.wait()
    return rc, "".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Live test for UAC elevation and tlmgr self-update in resolve_tex.py.")
    parser.add_argument("--pkg", default=None, help="Specific missing LaTeX package name (without .sty)")
    parser.add_argument("--resolver", type=Path, default=Path("config/resolve_tex.py"), help="Path to resolve_tex.py")
    parser.add_argument("--via-compile-bat", action="store_true", help="Run .\\compile.bat on a .md test instead of resolve_tex.py directly")
    args = parser.parse_args()

    print("=== 1. Pre-Flight State ===")
    elevated = is_elevated()
    texmf_root = get_texmf_root()
    writable = probe_writable(texmf_root)
    rev_before = get_tlmgr_revision()

    print(f"  Shell elevated:        {elevated}")
    print(f"  TEXMFROOT:             {texmf_root}")
    print(f"  TEXMFROOT writable:    {writable}")
    print(f"  tlmgr revision before: {rev_before}")

    if elevated:
        print("\n[!] ABORT: This terminal is already running as Administrator.")
        print("    Close it and re-run from a NORMAL (non-elevated) terminal so UAC is actually tested.")
        sys.exit(2)

    if writable:
        print("  [NOTE] TEXMFROOT is already writable without elevation; UAC may not be required on this tree.")
    else:
        print("  [OK]   TEXMFROOT is protected; a live install should trigger ONE Windows UAC prompt.")

    try:
        pkg, body = pick_missing_package(args.pkg)
    except RuntimeError as exc:
        print(f"\n[!] {exc}")
        sys.exit(2)

    sty_name = f"{pkg}.sty"
    print(f"  Target test package:   {pkg} ({sty_name} confirmed MISSING)")

    work_dir = Path(tempfile.mkdtemp(prefix="uac_caveat_test_"))
    tex_source = (
        "\\documentclass[12pt]{article}\n"
        f"\\usepackage{{{pkg}}}\n"
        "\\begin{document}\n"
        f"{body}\n"
        "\\end{document}\n"
    )

    if args.via_compile_bat:
        md_file = work_dir / "uac_test.md"
        md_file.write_text(f"```latex_unv\n{tex_source}```\n", encoding="utf-8")
        compile_bat = Path("compile.bat").resolve()
        if not compile_bat.is_file():
            print(f"[!] compile.bat not found at {compile_bat}")
            sys.exit(2)
        cmd = ["cmd.exe", "/c", str(compile_bat), str(md_file)]
        expected_pdf = md_file.with_suffix(".pdf")
    else:
        resolver = args.resolver.resolve()
        if not resolver.is_file():
            print(f"[!] resolve_tex.py not found at {resolver}")
            sys.exit(2)
        tex_file = work_dir / "uac_test.tex"
        tex_file.write_text(tex_source, encoding="utf-8")
        cmd = [sys.executable, str(resolver), str(tex_file), "--engine", "xelatex", "--yes"]
        expected_pdf = tex_file.with_suffix(".pdf")

    print("\n=== 2. Running Live Test ===")
    print(f"  Command: {' '.join(cmd)}")
    print("  Watch for the Windows UAC dialog: you should get AT MOST ONE prompt. Click 'Yes'.\n")

    rc, output = stream_cmd(cmd, cwd=Path.cwd())

    print("\n=== 3. Post-Run Verification ===")
    rev_after = get_tlmgr_revision()
    resolved_sty = kpsewhich_find(sty_name)
    pdf_ok = expected_pdf.is_file() and expected_pdf.stat().st_size > 0
    no_false_loop = "is still missing after an installation attempt" not in output
    saw_elevation = any(tok in output.lower() for tok in ("elevated", "uac", "runas"))
    saw_self_update = "running `tlmgr update --self` automatically" in output
    self_update_ok = (
        rev_after is not None
        and (rev_after > rev_before if saw_self_update and rev_before is not None else rev_after >= rev_before)
    )

    checks = [
        ("Exit code == 0", rc == 0, f"exit={rc}"),
        (f"kpsewhich finds {sty_name}", bool(resolved_sty), resolved_sty or "NOT FOUND"),
        ("PDF produced and non-empty", pdf_ok, str(expected_pdf) if pdf_ok else "MISSING"),
        ("No false-success retry abort", no_false_loop, "clean" if no_false_loop else "FALSE-SUCCESS DETECTED"),
        (
            "tlmgr self-update check",
            self_update_ok,
            f"{rev_before} -> {rev_after}"
            + (" (UPDATED)" if rev_before and rev_after and rev_after > rev_before else " (unchanged/already current)")
            + (" [self-update requested]" if saw_self_update else ""),
        ),
    ]

    all_passed = True
    for label, passed, detail in checks:
        tag = "PASS" if passed else "FAIL"
        if not passed:
            all_passed = False
        print(f"  [{tag}] {label}: {detail}")

    print(f"  [INFO] Elevation logged in output: {saw_elevation}")
    print(f"  [INFO] Test artifacts kept in:     {work_dir}")
    print("\n" + ("RESULT: CAVEAT VERIFIED LIVE." if all_passed else "RESULT: LIVE CHECK FAILED — inspect output above."))
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
