# Whiteboard HTML Preview for VS Code

Side-by-side **static** preview inside VS Code for `.md`, `.markdown`, and `.txt` documents.
The preview forces `page-layout: whiteboard_html` automatically (`-M page-layout=whiteboard_html`), so plain Markdown files and case documents work without adding a ```` ```yaml ```` fence.

## Features

- **Side-by-Side Webview Preview**: Click the preview icon in the editor title bar or run **Whiteboard HTML: Open Preview to the Side** (`whiteboardHtml.openPreviewToSide`).
- **Auto-Refresh on Save**: Updates the preview automatically whenever you press `Ctrl+S` (when enabled in settings).
- **Local Webview Assets**: Serves `config/latex.css`, `config/wb-viewer.js`, and `config/markmap/vendor/` (`d3.min.js`, `markmap-view.min.js`, `katex.min.css` + fonts) directly from disk via `webview.asWebviewUri`.
- **Mermaid in Webviews**: VS Code Webviews cannot render embedded PDFs, so Mermaid diagrams are replaced with client-side Mermaid blocks (supports both the current aspect-ratio data-URI wrapper and older bare PDF embeds).
- **VS Code Save Bridge**: **Save HTML** / **Save As** buttons in the preview open VS Code's native Save dialog.

> **Interactive Matplotlib controls**: the VS Code Webview is static (GIFs only; its CSP blocks
> localhost). For real working sliders, buttons, radios, checkboxes and the speed control, run
> `py -3 compile.py --serve <file>.md` from the repo root and use the external browser page.

## Requirements

- `pandoc` on `PATH` (or configured via `whiteboardHtml.pandocPath`)
- Optional for full math/diagram/Tree View fidelity: `texlua` and `node` with `config/markmap/node_modules` installed
- An `ai-ready-markdown-to-pdf` `config/` folder in your workspace, a parent folder, or configured via `whiteboardHtml.configPath`; otherwise the extension's bundled `config/` (kept in sync with this repo) is used

## Running / Installing Locally

### Option 1: Portable Cross-Platform Installer (Recommended after cloning)

Works on **Windows, macOS and Linux** (Python 3, stdlib only — no `vsce`, `npm`, or internet):

```powershell
py -3 vscode-extension/install_vscode_extension.py
```

* Target: `<HOME>/.vscode/extensions/<publisher>.<name>-<version>` (Windows: `%USERPROFILE%\.vscode\extensions\...`),
  or honor `VSCODE_EXTENSIONS` / override with `--extensions-dir` / `--dest`.
* Bundles the repo's `config/` so the extension works offline from any folder.
* `--keep-cache` preserves an existing `md2pdf_cache`; `--dry-run` prints the plan.
* On Windows, `install-vscode-extension.bat` is a thin shim that calls this script.

### Option 2: Extension Development Host (`F5`)

1. Open the `vscode-extension` folder in VS Code.
2. Press `F5` to launch an Extension Development Host window.
3. Open a `.md` or `.txt` file and click the **Open Preview to the Side** button in the editor title bar.

### Option 3: Build and Install `.vsix`

```powershell
cd vscode-extension
npx @vscode/vsce package
code --install-extension whiteboard-html-preview-1.0.0.vsix
```
