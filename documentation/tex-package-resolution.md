# Missing TeX Package Resolution

The PDF workflow starts with an ordinary XeLaTeX build. `config\resolve_tex.py`
is invoked only when that build fails and its log contains a recognizable
missing-file error. A successful PDF build does not depend on Python for package
resolution.

## What happens after a missing-file error

1. The resolver reads the XeLaTeX log and classifies the missing file. Files
   that look like TeX package components (for example `.sty`, `.cls`, `.def`,
   `.fd`, or `.cfg`) are candidates for package lookup. Missing project inputs,
   images, bibliography/data files, and fonts are diagnosed separately.
2. It identifies the TeX distribution associated with the engine and verifies
   that the package manager belongs to that installation.
3. It queries the manager's package catalog. For a uniquely matched package,
   the workflow asks before installation. If multiple packages match, it asks
   the user to choose. It then retries XeLaTeX after an installation, up to the
   configured retry limit.
4. If the file cannot be mapped to a catalog package, the manager is
   unavailable, or the repository cannot be reached, the resolver reports the
   specific diagnosis and exits with guidance. It does not fetch arbitrary
   files from the internet.

The manager is selected from the active TeX distribution: upstream TeX Live
uses `tlmgr`; MiKTeX uses its `miktex` command-line package manager. The
resolver verifies manager ownership where possible. It will not run `tlmgr`
against a TeX Live tree managed by an operating-system package manager; install
those packages through the operating system's package manager instead. Fonts
and project assets are not installed as TeX packages by this workflow.

## Runtime requirement

The resolver requires Python 3.10 or newer. `compile.bat` looks for an available
runtime in this order: `py -3`, `python`, then `python3`. This requirement is
conditional: Python is needed for this recovery path only when XeLaTeX fails
with a supported missing-file error. Python code fences have their own runtime
requirement and do not use this resolver.

## Standalone use

The script accepts the `.tex` file produced for the failed build. A basic
diagnostic invocation is:

```powershell
py -3 config\resolve_tex.py "path\to\document.tex" --engine xelatex
```

Useful options include:

| Option | Purpose |
|---|---|
| `--manager PATH` | Select an explicit `tlmgr` or `miktex` executable; ownership is still checked. |
| `--repo URL_OR_PATH` | Select a package repository. |
| `--usermode` | Use TeX Live user mode. |
| `--admin` / `--user` | Force MiKTeX administrator or user mode. |
| `--sync-db` | Permit refreshing MiKTeX's package database before lookup. |
| `--yes` | Skip prompts for unambiguous installs and permitted database syncs. Use deliberately. |
| `--max-retries N` | Set the maximum install/compile iterations (default 10). |
| `--engine-arg ARG` | Forward an argument to the TeX engine invocation. |

The normal `compile.bat` flow does not pass `--yes`; it leaves installation and
database synchronization under interactive confirmation. If a resolver run
fails, review both its diagnosis and the XeLaTeX log path printed by the batch
workflow. A project-local missing file should be supplied beside the source or
through the appropriate TeX input path, rather than installed from a package
catalog.
