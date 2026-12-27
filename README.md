# Markdown to PDF

[![Python Tests](https://github.com/Thunderock7777/ai-ready-markdown-to-pdf/actions/workflows/python-tests.yml/badge.svg)](https://github.com/Thunderock7777/ai-ready-markdown-to-pdf/actions/workflows/python-tests.yml)

A Windows workflow for turning Markdown or plain-text notes into a PDF with
Pandoc, XeLaTeX, and two Pandoc Lua filters (markdown-normalizer then
code-fence-runner; other Lua scripts handle error recovery and HTML branches).
Executable code fences in Python, C, C++,
Java, and Mermaid can run during the build with universal caching and approval controls,
while LaTeX fences render source snippets without executing them.

**Current project version: v1.8.10.7**.

## v1.8.10.7 (December 2026)

### Upgrade from v1.8.10.6

Version 1.8.10.7 fixes two critical bugs: error recovery for undefined LaTeX commands (no more "TEX PACKAGE RESOLUTION FAILED") and resolver test mock compatibility.

### Bug Fixes

- **`resolve_tex.py` — 4 bug fixes** (Dec 2026):
  1. `run_cmd()` TypeError on timeout: reads from exception objects (`exc.stdout`/`exc.stderr`) instead of process objects (`proc.stdout`/`proc.stderr`); adds `stdin=subprocess.DEVNULL`; preserves partial output on timeout.
  2. Windows UAC cleanup crash: added `ignore_cleanup_errors=True` to `tempfile.TemporaryDirectory()` to prevent `WinError 32` when `tlmgr` holds `output.log` open on timeout.
  3. Three timeout/fallback gaps fixed:
     - Added `"timeout"` to CTAN fallback check in `lookup_texlive()` so stalls trigger redirector.
     - Changed install timeout from 300s to `120s` (normal) / `240s` (self-update) for fail-fast behavior.
     - Allowed `--no-persistent-downloads` retry even if repo already fell back: `(not did_repo_fallback or not no_persistent)`.
  4. `--no-persistent-downloads` flag: added `no_persistent` parameter to `build_install_command()` and `build_texlive_self_update_cmd()`; adds `--no-persistent-downloads` for TeX Live only (not MiKTeX); flag placed before `"install"`/`"update"` alongside `--usermode` and `--repository`.

- **`markdown-normalizer.lua` — escaped prose placeholders** (Dec 2026):
  - Restores literal placeholders such as `\[EXAM_NAME\]` and `\[Section Number & Name\]` to bracketed prose when Pandoc parses them as display math.
  - Keeps mathematical expressions such as `\[E_0\]` as math.
  - Avoids automatic `\mathbf` wrapping for accent commands such as `\overrightarrow` and `\mathring`.

- **`documentation/SKILL.md`** (Dec 2026):
  - Updated Mandatory Response Format: Doubt/Direct Answer/Why-Proof now without `\text{}` wrapping (content is plain inside `\[...\]`).
  - Added Python Graph Caption Lock rule: every `python show=false trusted=true` fence must be followed by an italic Markdown caption beneath its closing fence explaining the physical takeaway.
  - Added PYQ Spoiler-Free Rule for MODE 5 & MODE 6.
  - Added Preservation & Pairing Lock for `python show=false trusted=true` blocks across MODEs 4, 6, 7 and Pass 2+ audits.

- **`config/resolve_tex.py` — exit code fix** (Dec 2026):
  - Changed `sys.exit(2)` → `sys.exit(1)` for generic "Compilation failed, no missing-file error detected" — lets `compile.bat` continue to `error-annotator.lua` instead of aborting with `TEX PACKAGE RESOLUTION FAILED`.
  - Changed `sys.exit(2)` → `sys.exit(1)` for `missing.kind != PACKAGE_CANDIDATE` — non-package errors no longer abort resolution.

### What Changed from v1.8.10.5

| Area | v1.8.10.5 | v1.8.10.6 | v1.8.10.7 |
|---|---|---|---|
| `resolve_tex.py` | 6 showstopper bugs from code review | 4 additional bug fixes (TypeError, UAC, timeout/fallback, `--no-persistent-downloads`) | Exit code fix: `sys.exit(2)` → `sys.exit(1)` for non-package errors |
| `markdown-normalizer.lua` | Baseline | Restores bracketed prose placeholders while preserving bracketed math | Baseline (no change) |
| `documentation/SKILL.md` | Baseline | Response format updates, Python graph caption rules | Baseline (no change) |
| `README.md` | v1.8.10.5 | v1.8.10.6 with release notes | v1.8.10.7 with release notes |
| `contributing-and-versioning.md` | v1.8.10.5 | v1.8.10.6 PATCH entry added | v1.8.10.7 PATCH entry added |

### Migration Notes

- Users upgrading from v1.8.10.5 should replace their `config/resolve_tex.py` and `config/markdown-normalizer.lua` files
- The `compile.bat` interactive prompt is preserved (no `--yes` flag added)
- Escaped prose placeholders such as `\[EXAM_NAME\]` render as bracketed text; expressions such as `\[E_0\]` remain math.

### Known Issues

- `test_no-math_fix.md` may require user interaction at `Install 'kleinbottle'? [y/N]:` prompt
- On slow mirrors, `kleinbottle` package download may timeout at 120s; use `--no-persistent-downloads` or install manually

### Supported Platforms

- Windows 11 with XeLaTeX (TeX Live or MiKTeX)
- Python 3.10+ for missing-package recovery
- Pandoc with Lua-filter support

### Features

- **Direct AI Chat Compilation**: Compile copied responses from ChatGPT, Gemini, or NotebookLM with zero manual editing for supported content.
- **Automated Environment Setup**: One-click `setup.bat` script automatically verifies or installs Pandoc, MiKTeX/XeLaTeX, enables automatic package installation, and checks optional runtimes.
- **Multilingual Typesetting**: Full native support for Bengali, Hindi, CJK, and Latin scripts via XeLaTeX and Babel.
- **Dual-Box Ecosystem (Pure TeX ```marginbox``` & Classic ```vbox``` / ```tcolorbox```)**: Side-by-side support for two box architectures with generational color engine.
- **Multi-File Concatenation**: Compile one or several `.md`, `.markdown`, or `.txt` files in a specified order into a single unified PDF.
- **Universal Executable Code Fences**: Python, C, C++, and Java blocks execute with persistent SHA-1 caching, interactive confirmation prompts (`trusted=true` bypass), output capture, and compiler/runtime error reporting.
- **Uniform Fence Syntax**: Standard fenced code blocks across all languages; raw delimiters like `---` are reserved for horizontal rules.
- **Block Boundary Spacing & Clean Tables**: Automatic padding for horizontal rules, code fences, callout divs, and LaTeX environments.
- **Code Fence Isolation & Stray TeX Protection**: Standard LaTeX fences locally scoped, rejecting universal preamble commands.
- **Universal Preamble Hoisting (`latex_unv`)**: Use `latex_unv` or `tex_unv` for document-wide LaTeX preamble content with template-provided import stripping.
- **Missing TeX Package Recovery**: If XeLaTeX reports a missing package file, the build diagnoses it and can offer installation through the matching TeX Live or MiKTeX package manager.
- **Bare Math Environment Wrapping & Dynamic Theorems**: Automatically wraps bare AMS math environments in display math (`$$...$$`) and dynamically registers custom `\newtheorem` environments.
- **Comprehensive Unicode & Script Normalization**: Full Unicode math and prose coverage for all subscripts and Greek subscripts in both math mode and text mode.
- **AST Protection for HTML Leftovers & Ties**: Preserves `<sub>...</sub>`, `<sup>...</sup>`, `<br>`, LaTeX cross-references, and ties at the AST level.
- **CommonMark Code Span Parsing**: Inline code span matching strictly follows CommonMark.
- **Robust Environment & Math Normalization**: Theorem-like environments support arbitrary re-entrant nesting; display math unwraps `\begin{align}`.
- **Localized XeLaTeX Error Recovery**: Neutralizes localized LaTeX document errors with red `[!!!]` badges in the PDF and yellow console diagnostics.
- **Whiteboard HTML LaTeX Fence Rendering**: Visible content from `latex` fences and full-document `latex_unv` fences is converted to cached SVG.
- **Page Layout & Title Controls**: Switch between A4, 16:9 presentation, continuous whiteboard, or whiteboard_html output.
- **Non-Destructive Processing**: Source files are never modified; generated PDFs are saved beside the primary input file.
- **VS Code Live Preview Extension**: Side-by-side whiteboard_html preview with source-map scroll sync, TOC drawer, Markmap Tree View, and interactive jump buttons.

### Folder layout

Keep the compiler and its configuration files together:

```text
your-tool-folder/
├ compile.bat
├ setup.bat
├ README.md
├ documentation/
│   ├── rendering-rules.md
│   ├── installation-and-usage.md
│   ├── workflow-architecture.md
│   ├── markdown-normalizer-architecture.md
│   ├── code-fence-runner-architecture.md
│   ├── contributing-and-versioning.md
│   ├── tex-package-resolution.md
│   ├── workflow-assessment.md
│   ├── filter-feature-regression.md
│   ├── filter-feature-regression-part-2.md
│   └── compiled-fence-test.md
└ config/
    ├── custom.tex
    ├── markdown-normalizer.lua
    ├── code-fence-runner.lua
    ├── resolve_tex.py
    ├── error-annotator.lua
    ├── html-collapsible-boxes.lua
    ├── tex-to-html-preprocessor.lua
    ├── graph-markdown-extractor.lua
    ├── latex.css
    ├── wb-viewer.js
    └── markmap/
    ├── package.json
    ├── build-graph.js
    └── vendor/
└── vscode-extension/
    ├── extension.js
    ├── package.json
    └── README.md
```

The compiler creates `md2pdf_cache/` beside `compile.bat`. It is safe to remove that folder when no build is running; cached results will be regenerated.

## Requirements

- **Pandoc** with Lua-filter support: [installation instructions](https://pandoc.org/installing.html)
- **XeLaTeX**, included with a LaTeX distribution:
  - [MiKTeX for Windows](https://miktex.org/download) or
  - [TeX Live for Windows](https://tug.org/texlive/windows.html)
- **Python 3.10 or newer** for missing-TeX-package recovery (`config\resolve_tex.py` exits 2 on older versions). Python fences use the Windows Python launcher, `py`: [Python downloads](https://www.python.org/downloads/windows/)
- **Python packages are not installed by this workflow.** Install third-party packages imported by your Python blocks into the interpreter used by `py` before compiling. For example, Matplotlib is needed only for code that imports it: `py -m pip install matplotlib`.

For LaTeX packages, use MiKTeX with automatic package installation enabled or a full TeX Live installation. When XeLaTeX reports a missing package file, the workflow can offer installation through the distribution's package manager. See [tex-package-resolution.md](documentation/tex-package-resolution.md) for details and limits, and [installation-and-usage.md](documentation/installation-and-usage.md) for setup and troubleshooting.

### Verified toolchain versions

The CI workflow validates the following versions on `windows-latest`:

| Component | Minimum | Verified in CI |
|---|---|---|
| Windows | Windows 11 | `windows-latest` |
| Python | 3.10+ | 3.12 |
| Pandoc | Lua-filter support | 3.11 (Lua 5.4) |
| XeLaTeX | MiKTeX or TeX Live | TeX Live (CI-installed) |
| Node.js | LTS (optional, for `whiteboard_html` graph/Tree View) | 24 |
| Mermaid CLI (`mmdc`) | optional, for `mermaid` fences | 12.2.0 |
| GCC / G++ / JDK | optional, for C/C++/Java fences | MinGW-w64 GCC / Temurin JDK 21 |

## Automated Setup (Recommended)

Run `setup.bat` once to configure your environment automatically:

```bat
setup.bat
```

The script will:
1. Verify or install **Pandoc** (via `winget` if missing).
2. Verify or install **XeLaTeX** (MiKTeX via `winget` if missing).
3. Verify or install **Node.js & npm** (via `winget` or official LTS installer if missing).
4. Pre-install and configure all required **LaTeX packages** with automatic on-the-fly downloads enabled.
5. Check (and **never install**) optional runtimes: Python (with NumPy/Matplotlib), GCC (C), G++ (C++), Java, and Mermaid CLI (`mmdc`).

## Quick start

Drag an input file onto `compile.bat`, or run it from Command Prompt:

```bat
"C:\path\to\your-tool-folder\compile.bat" "C:\path\to\notes.md"
```

In PowerShell, if your current directory is the tool folder, use `.\compile.bat`. These two cases show how to specify the input:

```powershell
# Input file is in the same folder as compile.bat
.\compile.bat ".\notes.txt"

# Input file is in a different folder (absolute path shown)
.\compile.bat "C:\Users\you\Documents\notes.txt"
```

You can also pass a relative path from the tool folder, for example `.\compile.bat ".\documentation\filter-feature-regression.md"`. The PDF is saved beside the first input file, not necessarily beside `compile.bat`.

Combine files by passing their quoted paths in the desired order:

```bat
"C:\path\to\your-tool-folder\compile.bat" "C:\notes\part-1.txt" "C:\notes\part-2.txt"
```

The output is named after the first input (`part-1.pdf` in this example) and saved beside that input. Relative image and data paths are resolved from the first input's directory, including paths mentioned by later inputs.

### Compile an AI response without editing it

1. Copy a complete response from ChatGPT, Gemini chat, NotebookLM, or another assistant.
2. Paste it as-is into a `.txt` or `.md` file and save it (do not wrap the whole document in a single code fence).
3. Compile that file with `compile.bat`.

Supported Markdown formatting, math, citations, and fenced code blocks will render and run automatically. Code blocks must use standard Markdown fences (```` ```python ```, ```c```, etc.) to be recognized and executed.

## Writing rules

Use ordinary Markdown or plain text for prose, headings, lists, tables, and formulas. Headings use standard `#`, `##`, `###` syntax. Standalone `---` produces a horizontal divider rule (`\hrulefill`). Tables use standard Markdown pipe syntax (`| col | col |`). Do not fence normal Markdown:

```markdown
# Results

The answer is **42**, and inline math works: $a^2 + b^2 = c^2$.

| Name | Value |
|---|---:|
| x | 10 |
```

The PDF uses A4 by default. Supported `page-layout` presets in the YAML metadata block are:

```yaml
page-layout: presentation   # 16:9 widescreen landscape (13.33in x 7.5in)
# or:
page-layout: whiteboard     # dynamic height (up to 100in) & auto-expanded width (11in–100in)
# or:
page-layout: whiteboard_html # HTML-only interactive browser whiteboard (skips PDF)
```

Other `page-layout` values are unsupported; they produce a warning and use A4.

The horizontal rule below the title appears by default. To hide it, add the boolean option to the YAML front matter:

```yaml
title-rule: false
```

Omit this option or set it to `true` to keep the rule.

Document metadata (such as `title`, `author`, `date`, `page-layout`, and `title-rule`) must be authored inside fenced ```yaml ... ``` blocks (or ```{.yaml} ... ```). Traditional `--- ... ---` blocks are NOT recognized as metadata and are treated as standard Markdown content (horizontal rules or body text). If you want to show a verbatim YAML code listing in the PDF without applying it as metadata, add `run=false` (e.g. `````````yaml run=false ```````).

Use a `latex` fence for LaTeX snippets that should be rendered, not executed:

````markdown
```{.latex}
\[
\int_0^1 x^2\,dx = \frac{1}{3}.
\]
```
````

Use `latex_unv` (or `tex_unv`) for universal preamble content and `latex` (or `tex`) for rendered snippets. In both fence types, package imports and declarations already provided by `custom.tex` are detected from the template and stripped to avoid duplicate-definition and option-clash errors. Template-owned title and table-of-contents scaffolding is stripped as well. Other preamble commands in `latex_unv` pass through; standard `latex` accepts package/library imports before `\begin{document}` but demotes other remaining preamble commands to a code listing (`run=false`). The declaration scan recognizes common direct TeX definition forms; it is not a complete TeX parser.

Executable code fences (`python`, `c`, `cpp` / `c++`, `java`) execute by default.

On the first run of a block without a valid cached result, the build asks whether you trust the code and displays it for review. Enter `Y` to run it; any other response leaves it as a code listing. A valid cached result is reused without asking. `trusted=true` skips the confirmation for a normal first run:

````markdown
```{.python}
print("This block runs after you approve it.")
```
````

For C, C++, and Java, both full standalone programs (with `main`) and bare snippets (statements without `main`) are supported. Snippets are automatically wrapped in standard includes and a `main` entry point for compilation.

Supported executable-language names:
- **Python**: `python`, `py`, `python3`, `py3` (configurable via `PYTHON`, default `py`)
- **C**: `c` (configurable via `C_COMPILER`, default `gcc`)
- **C++**: `cpp`, `c++`, `cxx`, `cc` (configurable via `CPP_COMPILER`, default `g++`)
- **Java**: `java` (configurable via `JAVA_RUNNER`, default `java`; `JAVAC_COMPILER`, default `javac`)
- **LaTeX local rendering**: `latex`, `tex` (rendered into the PDF, pure local scope)
- **LaTeX universal preambles**: `latex_unv`, `tex_unv` (adds universal preamble content after filtering template-provided imports and declarations)

### Code fence options

Options are written as Pandoc fence attributes (e.g. ```````{.python run=new show=false} ```````` or ```````python run=new show=false ````````:

| Attribute | Effect |
|---|---|
| `trusted=true` | Skip confirmation for a normal first run across any executable language. Forced fresh runs still ask. |
| Omitted `run` or `run=true` | Execute by default; ask before the first uncached run and reuse a valid cached result. |
| `run=new` | Ask and force execution for this build; refresh the cache on success. |
| `cache=false` | Also ask and force a fresh execution. |
| `run=false` | Do not execute; render as a syntax-highlighted code listing. |
| `show=false` | Hide the source listing. |
| `output=false` | Hide captured standard output in the PDF. |
| `error=false` | Hide the rendered error; the error is still reported in the console. |
| `maxlines=N` | Limit the number of displayed output lines. |
| `img="file.png"` | Use a local image as the block figure when the run produces no figures; the path resolves relative to the document folder. |
| `width="..."` | Set the width attribute on rendered figure images. |
| `caption="..."` | Add a Pandoc Figure caption to rendered images. |
| `deps="a.csv,b.npy"` | Include these files in the block's cache key. |
| `figures=false` | Python only: do not embed captured figures in the PDF. |
| `timeout=N` | Execution limit in seconds (default 30, configurable with `MD2PDF_TIMEOUT`); `0` disables it. |

The regression guide compares default cached Python, `run=new` fresh execution, and `run=false` source-only rendering. Compile `documentation\compiled-fence-test.md` to exercise the language examples included in the fixture, compilation, execution, and error handling.

Optional Python graphs require `py -m pip install numpy matplotlib`.

Use `run=new` or `cache=false` for blocks whose results depend on changing external state, such as network responses or environment variables. Cache tracking cannot account for every external dependency.

**Only compile documents you trust:** Executable code fences run with your user permissions and can access local files and system resources.

## Validation and documentation

To run the bundled end-to-end regression document, compile it by itself:

```powershell
.\compile.bat ".\documentation\filter-feature-regression.md"
```

Run this command from the tool root. The fixture PDF is written beside the input, in `documentation\`. The fixture intentionally contains expected warnings and Python failures to exercise error handling; read its opening section for expected results.

The companion fixture also tests combining two inputs in order:

```powershell
.\compile.bat ".\documentation\filter-feature-regression.md" ".\documentation\filter-feature-regression-part-2.md"
```

The expected markers and verification steps are documented in the regression fixture.

### Automated test suites

Run the portable tests locally from the repo root:

```powershell
py -m unittest discover -s tests -v
py tests\agent_suites\run_suites.py --mode fast
```

`--mode fast` runs the filter-only and pure-Python suites (~40 s). The full Agent-derived PDF/HTML suites are available with `py tests\agent_suites\run_suites.py --mode full`, or in CI via **Actions → Python Tests → Run workflow**. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

To test all supported code fences (Python, C, C++, Java, LaTeX, YAML, etc.), compile the test suite:

```powershell
.\compile.bat ".\documentation\compiled-fence-test.md"
```

- [rendering-rules.md](documentation/rendering-rules.md) — complete language-by-language rendering rules, execution pipeline, and attribute reference.
- [installation-and-usage.md](documentation/installation-and-usage.md) — installation and usage guide.
- [tex-package-resolution.md](documentation/tex-package-resolution.md) — missing-file diagnosis, distribution-aware package installation, and recovery limits.
- [workflow-architecture.md](documentation/workflow-architecture.md) — detailed pipeline, filter-order, cache, and maintenance documentation.
- [markdown-normalizer-architecture.md](documentation/markdown-normalizer-architecture.md) — normalizer function reference, stages, state, and change/test guide.
- [code-fence-runner-architecture.md](documentation/code-fence-runner-architecture.md) — runner function reference, Python wrapper/cache flow, and change/test guide.
- [contributing-and-versioning.md](documentation/contributing-and-versioning.md) — project change, documentation, mandatory focused testing, and version-tracking rules.
- [workflow-assessment.md](documentation/workflow-assessment.md) — candid scorecard, limitations, and documentation audit.
- [filter-feature-regression.md](documentation/filter-feature-regression.md) — broad feature and failure-path validation input.
- [filter-feature-regression-part-2.md](documentation/filter-feature-regression-part-2.md) — companion input for the multi-file regression check.
- [compiled-fence-test.md](documentation/compiled-fence-test.md) — master test fixture validating code fences across all supported languages, execution attributes, and error modes.

## Known limitations

- This is a Windows `.bat` workflow and requires XeLaTeX.
- Bibliographies use Pandoc citeproc conventions; raw natbib/biblatex workflows are not supported.
- Python dependencies must be installed separately, and cache tracking cannot capture every external input or side effect.
- Optional LaTeX packages and fonts may need to be installed; missing glyphs or unsupported commands can result in warnings or incomplete output.

For exact supported behavior and caveats, consult the architecture guide and the feature regression document.

## License

This project is distributed under the [MIT License](LICENSE).