# Contributing

Thanks for helping improve ai-ready-markdown-to-pdf.

## Read first

- [documentation/contributing-and-versioning.md](documentation/contributing-and-versioning.md) — authoritative change ledger, versioning rules, mandatory focused testing after touching Lua filters / `custom.tex` / `resolve_tex.py` / `compile.bat`, and release readiness checklist.
- [documentation/workflow-architecture.md](documentation/workflow-architecture.md) — pipeline, filter order, marker protocol, and cache model.
- [AGENTS.md](AGENTS.md) — repository stack rules, hard-ignore paths, and verification loop.
- [SECURITY.md](SECURITY.md) — threat model and reporting vulnerabilities.

## Workflow

1. Open an issue for the bug or feature before large changes.
2. Branch from `main`, make a surgical change, and add or update a focused test fixture under `Agent\test_scripts*\` corresponding to the layout (A4 PDF, whiteboard PDF, whiteboard HTML, VS Code extension, or resolver).
3. Run the smallest matching regression first, then the portable suite:

   ```powershell
   py -m unittest discover -s tests -v
   py tests\agent_suites\run_suites.py --mode fast
   ```

4. Open a Pull Request with the change summary, exact files modified, and test results. CI runs the fast checks on every push and PR; the full toolchain suite can be triggered manually via **Actions → Python Tests → Run workflow**.

## Conventions

- `compile.bat` and `setup.bat` must stay strictly `cmd`-compatible (CRLF, quoted paths, no PowerShell-only syntax outside explicit calls).
- Never commit generated PDFs, `.aux`/`.log`/`.out` files, caches, or `_scratch` directories.
- Keep Lua filters self-contained; LaTeX preamble changes belong in `config\custom.tex`.
