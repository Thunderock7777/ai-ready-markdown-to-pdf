"""Cross-platform installer for the Whiteboard HTML Preview VS Code extension.

Replaces the Windows-only install-vscode-extension.bat (now a thin shim): copies
the extension directly into the VS Code extensions directory without needing
vsce / .vsix / internet, on Windows, macOS and Linux.

Bundles the repo's config/ (Lua filters, custom.tex, latex.css, wb-viewer.js,
markmap build-graph.js + vendor assets) so the extension works offline from any
VS Code workspace.
"""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

FALLBACK_ID = ("thunderock7777", "whiteboard-html-preview", "1.0.0")
CONFIG_ROOT_FILES = ("custom.tex", "latex.css", "wb-viewer.js")


def extensions_dir() -> Path:
    """Resolve the VS Code user-extensions directory on any OS."""
    for key in ("VSCODE_EXTENSIONS", "VSCODE_EXTENSIONS_DIR", "CODE_EXTENSIONS_DIR"):
        val = os.environ.get(key)
        if val:
            return Path(val).expanduser()
    if sys.platform == "win32":
        base = os.environ.get("USERPROFILE") or os.environ.get("HOME") or ""
        return Path(base) / ".vscode" / "extensions"
    return Path.home() / ".vscode" / "extensions"


def dest_folder_name(src: Path) -> str:
    """Derived from package.json; VS Code lowercases publisher/name in paths."""
    try:
        pkg = json.loads((src / "package.json").read_text(encoding="utf-8"))
        publisher = str(pkg.get("publisher") or FALLBACK_ID[0])
        name = str(pkg.get("name") or FALLBACK_ID[1])
        version = str(pkg.get("version") or FALLBACK_ID[2])
    except Exception:
        publisher, name, version = FALLBACK_ID
    return f"{publisher}.{name}-{version}".lower()


def _copy(src: Path, dst: Path, dry_run: bool, stats: dict):
    if not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    stats["files"] += 1
    stats["bytes"] += src.stat().st_size


def bundle_config(config_src: Path, config_dst: Path, dry_run: bool, stats: dict):
    """Mirror the .bat: *.lua, custom.tex, latex.css, wb-viewer.js,
    markmap/build-graph.js and all of markmap/vendor recursively."""
    if not config_src.is_dir():
        return
    for p in sorted(config_src.glob("*.lua")):
        _copy(p, config_dst / p.name, dry_run, stats)
    for name in CONFIG_ROOT_FILES:
        p = config_src / name
        if p.is_file():
            _copy(p, config_dst / name, dry_run, stats)
    build_js = config_src / "markmap" / "build-graph.js"
    if build_js.is_file():
        _copy(build_js, config_dst / "markmap" / "build-graph.js", dry_run, stats)
    vendor = config_src / "markmap" / "vendor"
    if vendor.is_dir():
        for p in sorted(vendor.rglob("*")):
            if p.is_file():
                _copy(p, config_dst / "markmap" / "vendor" / p.relative_to(vendor),
                      dry_run, stats)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Install Whiteboard HTML Preview into the VS Code extensions directory (Windows/macOS/Linux).")
    ap.add_argument("--extensions-dir", default=None,
                    help="VS Code extensions directory (default: <HOME>/.vscode/extensions; "
                         "honors VSCODE_EXTENSIONS / VSCODE_EXTENSIONS_DIR)")
    ap.add_argument("--dest", default=None,
                    help="exact install folder (overrides --extensions-dir + derived name)")
    ap.add_argument("--keep-cache", action="store_true",
                    help="preserve an existing md2pdf_cache in the destination")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the install plan without modifying anything")
    args = ap.parse_args()

    src = Path(__file__).resolve().parent
    repo_root = src.parent
    for required in ("extension.js", "package.json"):
        if not (src / required).is_file():
            print(f"ERROR: {required} not found in {src}", file=sys.stderr)
            return 1

    if args.dest:
        dest = Path(args.dest).expanduser().resolve()
    else:
        ext_dir = Path(args.extensions_dir).expanduser().resolve() if args.extensions_dir else extensions_dir()
        dest = ext_dir / dest_folder_name(src)
    config_src = repo_root / "config"
    if not (config_src / "markdown-normalizer.lua").is_file() and (src / "config" / "markdown-normalizer.lua").is_file():
        config_src = src / "config"

    print("==========================================")
    print("  Installing Whiteboard HTML Preview")
    print("==========================================")
    print(f"Source : {src}")
    print(f"Config : {config_src}")
    print(f"Target : {dest}")
    if args.dry_run:
        print("(dry run -- no files written)")
        return 0

    try:
        cache = dest / "md2pdf_cache"
        if dest.exists():
            if args.keep_cache and cache.is_dir():
                for child in list(dest.iterdir()):
                    if child == cache:
                        continue
                    if child.is_dir():
                        shutil.rmtree(child)
                    else:
                        child.unlink()
            else:
                shutil.rmtree(dest)
        dest.mkdir(parents=True, exist_ok=True)

        stats = {"files": 0, "bytes": 0}
        for name in ("package.json", "extension.js", "README.md"):
            p = src / name
            if p.is_file():
                _copy(p, dest / name, False, stats)
        bundle_config(config_src, dest / "config", False, stats)
    except OSError as exc:
        print(f"ERROR: could not install to {dest}: {exc}", file=sys.stderr)
        return 1

    print(f"\nInstalled {stats['files']} files ({stats['bytes'] // 1024} KB) to:\n  {dest}")
    print('\nNext step: in VS Code open the Command Palette and run '
          '"Developer: Reload Window" (or restart VS Code).')
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        sys.exit(130)