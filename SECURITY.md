# Security Policy

## Supported versions

Security fixes are applied to the latest `v1.8.x` release on `main`. Older patch releases receive fixes only when a vulnerability affects them directly.

## Threat model

This tool converts Markdown to PDF/HTML by running a Windows pipeline (`compile.bat` → Pandoc with Lua filters → XeLaTeX, and optional TeX package resolution). Two features execute code or modify the environment with your user privileges:

1. **Executable code fences** (`python`, `c`, `cpp`, `java`, `mermaid`) — `config/code-fence-runner.lua` compiles and runs fenced code on your machine with the permissions of the user who launched `compile.bat`. Code may read/write local files, access the network, and invoke subprocesses.
2. **TeX package resolution** — on a missing TeX file, `compile.bat` calls `config/resolve_tex.py`, which can invoke `tlmgr` or `mpm` to install packages (and may prompt for UAC elevation on Windows).
3. **VS Code live preview** — `vscode-extension/extension.js` runs `compile.bat` in `whiteboard_html` mode with `MD2PDF_CONFIRM_EXEC=0` (preview mode suppresses interactive confirmation prompts); only preview documents you trust.

Only compile documents you trust. Treat AI-generated Markdown, copied chat responses, and third-party `.md` files as untrusted input until you have reviewed every executable fence.

## Safe usage guidance

- Review code fences before compiling. On a normal uncached run, the build asks for approval and displays the code; enter `Y` only for code you understand.
- `trusted=true` skips that confirmation — use it only in documents you authored or fully reviewed.
- `run=new` and `cache=false` always prompt for approval, even with `trusted=true`.
- `run=false` renders a fence as a code listing without executing it; use it for untrusted documents.
- Do not pass untrusted `PYTHON`, `C_COMPILER`, `CPP_COMPILER`, `JAVA_RUNNER`, `JAVAC_COMPILER`, `MERMAID_CLI`, or `MD2PDF_WORKING_DIR` values in the environment.
- Do not disable the confirmation prompts or run `compile.bat` from a privileged account when processing untrusted input.

## Reporting a vulnerability

Please report suspected vulnerabilities privately via GitHub's **Security → Report a vulnerability** form on this repository rather than opening a public issue. Include:

- affected version and OS/toolchain,
- a minimal reproducing Markdown fixture,
- observed impact and any relevant log excerpts.

Reports are acknowledged and triaged on a best-effort basis by the sole maintainer; please allow reasonable time for a fix before public disclosure.
