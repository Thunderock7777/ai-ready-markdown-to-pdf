WORKFLOW ARCHITECTURE
=====================

Purpose
-------
compile.bat turns one or more Markdown or plain-text notes into a PDF using
Pandoc, two ordered Lua filters in config\, and XeLaTeX. Normalization does not
modify Markdown/TXT inputs; user-authored Python code can write files it
explicitly opens. The first input controls the output directory, PDF basename,
and working directory; later inputs contribute content in the order supplied.

Recommended folder layout
-------------------------
    tool-root\
        compile.bat
        README.md
        config\
            custom.tex
            markdown-normalizer.lua
            code-fence-runner.lua
            error-annotator.lua
            html-collapsible-boxes.lua
            tex-to-html-preprocessor.lua
            latex.css
        documentation\
            rendering-rules.md
            installation-and-usage.md
            workflow-architecture.md
            markdown-normalizer-architecture.md
            code-fence-runner-architecture.md
            workflow-assessment.md
            contributing-and-versioning.md
            filter-feature-regression.md
            filter-feature-regression-part-2.md
            compiled-fence-test.md
        md2pdf_cache\                    (created as needed; disposable)
        your own input .md/.txt files and PDFs (wherever convenient)

Keep compile.bat at the root and the configuration files under config\.
The documentation\ folder is only for workflow documentation and its regression
fixture; user input files may live anywhere. The output PDF stays beside the
first input, not in config\. The cache is rooted beside compile.bat so generated
cache files do not mix with source notes.

Requirements
------------
- Pandoc with Lua-filter support.
- XeLaTeX (XeTeX/fontspec is required by the template).
- Python for Python fences. compile.bat sets PYTHON=py for the Python launcher;
  config\code-fence-runner.lua also accepts a PYTHON environment override when used directly.
- C, C++, and Java toolchains for compiled executable fences: C_COMPILER (default gcc),
  CPP_COMPILER (default g++), JAVA_RUNNER (default java), and JAVAC_COMPILER (default javac).
  Snippets without an explicit main() entry point are automatically wrapped in boilerplate.
- Python packages are not installed by this workflow. Install every non-standard-
  library package imported by a Python fence into the exact interpreter selected
  by PYTHON before compiling (for example, `py -m pip install matplotlib`).
  Python fences run with the interpreter and packages already available; an
  unavailable import is a Python execution error, not an automatic installation.
- The packages, fonts, and optional extras described in config\custom.tex.

Running the compiler
--------------------
Pass one or more quoted input paths to compile.bat. Every path is validated
before the build starts. The output is <first-input-basename>.pdf beside the
first input. Temporary .tex, PDF, log, and auxiliary files are created in a
unique directory under %TEMP%; that directory is removed after success or
failure. The existing destination PDF is preserved until the new PDF has been
built and copied successfully.

compile.bat changes the current directory to the first input's directory and
passes that directory to the runner for cache-key scoping. Consequently,
relative image/dependency paths are resolved from there, including paths
mentioned by later input files. Supply absolute paths or keep referenced files
beside the first input when combining notes from different folders.

Pipeline and ordering
---------------------
1. compile.bat validates inputs and companion files, then invokes Pandoc with
   markdown-yaml_metadata_block-simple_tables-raw_tex and the custom template.
2. config\markdown-normalizer.lua is the first Lua filter. For an all-Markdown/TXT input set,
   it reads each original file, cleans and reparses it, joins the parsed blocks
   in argument order, merges cleaned YAML metadata, and overlays Pandoc's
   aggregate metadata (including command-line metadata). If any input is not
   cleanable, is stdin, or cannot be reopened, it retains Pandoc's original
   parse and applies AST repairs only. It never writes to the source files.
3. config\markdown-normalizer.lua runs its ordered text-cleaning passes, AST passes, and
   finalization. Among other things, it normalizes supported pasted LaTeX,
   repairs selected math and Unicode cases, ensures boundary padding for rules and fences,
   handles images/tables, and reports notable changes on stderr. Citeproc is executed directly
   inside config\markdown-normalizer.lua via pandoc.utils.citeproc after reparsing and metadata
   extraction when bibliography or references metadata is present.
4. config\code-fence-runner.lua walks the normalized combined AST once. Recognized executable
   code blocks therefore run in source order across all input files. LaTeX/TeX
   fences are rendered with universal code fence isolation ({\begingroup ... \par\endgroup}),
   preventing definitions, styles, and colors from leaking to outer text or across blocks.
   Preambles in full LaTeX code blocks are scope-isolated: package imports (\usepackage),
   TikZ/PGF libraries, and preamble declarations (\DeclareMathOperator, \newunicodechar,
   \DeclarePairedDelimiter, \DeclarePairedDelimiterX, \DeclarePairedDelimiterXPP, \newtheorem,
   \theoremstyle, \hypersetup, \mathtoolsset) are hoisted to the document preamble (header-includes), with
   \DeclareMathOperator and all \DeclarePairedDelimiter variants guarded with \let\cmd\relax against template/kernel collisions. User-defined
   macros, low-level TeX primitives (\def, \gdef, \edef, \let), font-family commands (\newfontfamily, \newfontface, etc.),
   and custom environments stay strictly local to the block's {\begingroup ... \par\endgroup} sandbox. Cross-fence collisions—defining or redefining
   global commands (\DeclareMathOperator, \DeclarePairedDelimiter, \newunicodechar, \newtheorem) or importing
   packages with conflicting options across blocks—automatically demotes the offending block to a
   syntax-highlighted code listing (run=false) with a console warning. Bare AMS math environments (\begin{align}, etc.) in prose are
   automatically wrapped in $$...$$ to prevent -raw_tex backslash escaping, and custom \newtheorem definitions are dynamically
   registered for native Markdown Div parsing. Redefinitions of template scaffolding macros or preamble
   commands (\usepackage, \documentclass) in fences lacking \begin{document} also trigger automatic demotion
   to syntax-highlighted code listings (run=false).
5. Pandoc writes temporary LaTeX. XeLaTeX runs in the temporary build folder
   with -cnf-line=max_print_line=1000 and -file-line-error, repeating up to
   three times when its log requests another reference pass. If XeLaTeX encounters
   localized document-body errors, config\error-annotator.lua unwraps the log,
   locates offending body lines between \begin{document} and \end{document},
   balances braces/percent signs, and wraps the offending lines in red bold
   [!!!] badges and \detokenize{...} before triggering a recovery compilation.
   The console switches to yellow (color 0E) on error recovery or diagnostics.
   The completed PDF is copied beside the first input.
6. When `page-layout: whiteboard_html` is active (detected via `% WHITEBOARD_HTML_LAYOUT`
   in the generated `.tex`), `compile.bat` skips full-document XeLaTeX PDF creation
   and jumps straight to HTML generation: it runs `config\tex-to-html-preprocessor.lua`
   (converting unsupported TikZ/diagram/chemfig/\begin{htmlsvg} environments to cached
   base64 SVGs via XeLaTeX + `dvisvgm`), optionally extracts normalized standard Markdown via `config\graph-markdown-extractor.lua` and builds gzipped Markmap JSON (`#wbGraphData` `v:2`) plus an offline gzipped vendor bundle (`#wbVendorGz` `v:1`, containing `d3.min.js`, `markmap-view.min.js`, and 7 core KaTeX `.woff2` fonts) via `config\markmap\build-graph.js` when Node.js + `config\markmap\node_modules` are present. In default `html-assets: offline` mode, Pandoc runs with `--embed-resources --standalone --css=config\latex.css` and `config\html-collapsible-boxes.lua` embeds `config\wb-viewer.js` and `#wbVendorGz` (lazy-decompressed in browser via `DecompressionStream`). In `html-assets: cdn` mode, Pandoc omits `--embed-resources --css`, and `html-collapsible-boxes.lua` embeds local content images inline while linking `config/latex.css`, `config/wb-viewer.js`, and `config/markmap/vendor/` via jsDelivr CDN (customizable with `html-cdn-base:`). Both modes inherit `% WHITEBOARD_WIDTH:` as `--whiteboard-width` / `--document-width` and include interactive **Tree View** and **TOC** controls.
   Before Pandoc reparses the generated LaTeX as HTML, the preprocessor removes
   Pandoc's default `\labelenumi` formatting override. That lets the LaTeX
   reader honor `\setcounter{enumi}{N}` and emit the correct HTML `<ol start>`
   for a separated ordered list, without changing the PDF build or box content.
   Temporary build files are then removed. The Python/SVG cache is separate and
   persists in md2pdf_cache beside compile.bat.

The order of the two Lua filters is intentional: config\code-fence-runner.lua
must see the combined, normalized AST produced by config\markdown-normalizer.lua.
Keep config\markdown-normalizer.lua first.

Inputs, metadata, and citations
-------------------------------
The documented/common inputs are .md, .markdown, and .txt. For these types,
the custom reader enables YAML metadata, raw TeX, dollar and single-backslash
math, fenced Divs, pipe tables, and bare-URL autolinking while disabling
Markdown subscript/superscript and non-standard simple_tables parsing. Document metadata (including title, author, date, page-layout, and title-rule)
is authored exclusively using fenced code blocks (```yaml ... ``` or ```{.yaml} ... ```).
Traditional `--- ... ---` blocks are deliberately NOT recognized as metadata,
ensuring hyphens and horizontal rules never cause metadata collisions. Fenced
YAML metadata is extracted in Stage A unless marked with `run=false` for verbatim
code listings. Standard Markdown lists
and Pandoc task lists are recognized: `- item` is a bullet, and `- [ ] item` / `- [x] item`
are task-list entries. A bare `[ ] item` without the list marker is paragraph
text, not a list. This distinction is covered in documentation\installation-and-usage.md and
documentation\filter-feature-regression.md. Multiple files retain command-line content
order. The first cleaned YAML value is retained and later YAML maps fill
missing keys; Pandoc's aggregate metadata is overlaid afterward, so conflicting
values follow Pandoc's multi-input precedence and command-line overrides.
title, author, and date extracted from a pasted full LaTeX document are
fallback values only and do not replace existing metadata.

The compiler enables Pandoc citeproc. Bibliography and CSL metadata should use
Pandoc's citeproc conventions. The template supplies CSL bibliography
definitions. Its \cite command is customized for figure labels and bracketed
keys, so raw natbib/biblatex citation workflows are not supported. Citation
cleanup in markdown-normalizer.lua targets known AI-generated artifacts; it is not a
general citation parser.

Text normalization and LaTeX
----------------------------
config\markdown-normalizer.lua's text passes act before reparsing and protect fenced code,
indented code, code spans, and selected verbatim environments from prose-only
rewrites. They clean selected invisible/space characters, AI citation markers,
tracking parameters, and HTML leftovers; repair selected math delimiters;
normalize pipe tables; collect selected preamble commands; and convert
supported theorem/proof-like environments into Markdown-parsed Divs before
restoring their LaTeX wrappers.

Selected preamble commands are moved to header-includes. Packages already
provided or conditionally managed by config\custom.tex are skipped to avoid
option clashes. A full-document LaTeX fence also recovers supported command
definitions and settings from the source preamble: command definitions,
document commands, math operators/paired delimiters, new theorem/environment
definitions, Unicode declarations, TikZ/PGF library and style settings, and
theorem style. Commented commands are ignored; unrecognized preamble content
is discarded. See config\code-fence-runner.lua's USER GUIDE for the exact command list.
The template at config\custom.tex is XeLaTeX-specific and defines page layout,
fonts, math and Unicode mappings, tables, code, figures, links, citations, and
optional packages. See its opening FEATURES and LIMITATIONS comments for exact
package, font, and symbol caveats. Missing optional packages may leave their
commands undefined; missing glyphs may be blank and reported in the XeLaTeX log.
Page size defaults to A4. Supported `page-layout` YAML values are `presentation`
(13 1/3-by-7.5-inch 16:9 landscape), `whiteboard` (continuous single/100in-capped
canvas whose width scales from `11.00in` up to `100.00in` based on tables,
nested box depth, and wide code blocks), and `whiteboard_html` (HTML-only interactive browser output with MathJax, collapsible boxes,
and matching dynamic canvas width, skipping PDF creation); unrecognized values warn and fall back to A4.
The title rule is enabled by default; YAML boolean `title-rule: false` disables
the template rule while retaining its surrounding vertical spacing.
The master test suite `documentation\compiled-fence-test.md` exercises both
the enabled and disabled title-rule cases through the normal compile workflow.

Fenced-code attributes and language uniformity
-----------------------------------------------
Rule of thumb: Except Markdown itself, any other language (such as LaTeX, Python,
YAML, C, C++, Java, or any future addition) MUST use standard fenced code syntax
(```<lang> ... ``` or ```{.<lang>} ... ```) for execution, configuration, metadata,
or rendering. Custom non-fenced delimiters (e.g. traditional YAML `--- ... ---`)
are excluded by design so that hyphens, dashes, and other Markdown syntax never
cause ambiguity or delimiter clashes.

Recognized executable languages are Python (python, py, python3, py3),
C (c), C++ (cpp, c++, cxx, cc), Java (java), and Mermaid (mermaid, mmd).
LaTeX/TeX fences are rendered locally and are not executed as programs.
Fresh executions have a 30-second default timeout. Set `MD2PDF_TIMEOUT` to change
the default or use the `timeout=N` fence attribute; `timeout=0` disables it.
Attributes use Pandoc fenced-code syntax, for example:

    ```{.python run=new show=false maxlines=20}
    print("fresh execution")
    ```

Executable fence attributes:
- run=false leaves a recognized block as an ordinary code listing (e.g.,
  ```` ```latex run=false ```` displays LaTeX code without rendering). In Markdown
  rules, 4 backticks on the outside prevent the 3 backticks on the inside from
  closing the block, so the entire code fence prints visibly as plain text in the PDF.
- An omitted run attribute and run=true both execute normally when needed and
  use the cache when the entry is valid. On a Python cache miss, compile.bat
  shows the source and asks for confirmation; only Y approves execution.
  A valid cache hit is reused without prompting.
- trusted=true skips confirmation for an ordinary uncached Python run.
- run=new forces a fresh execution and asks for confirmation every time, then
  replaces/refreshes the cache entry on success. cache=false behaves the same.
  Forced runs still ask even with trusted=true. Failed runs are not cached.
- show=false hides source; output=false hides captured stdout; error=false hides
  the rendered error while the error is still written to the console.
- maxlines=N limits displayed stdout. figures=false suppresses embedding Python
  figures but does not suppress files explicitly saved by the user's code.
- deps="a.csv,b.npy" adds files whose content hashes participate in the cache
  key. img="figure.png" is a legacy Python fallback when no captured figure is
  available.

Python execution, figures, and cache
------------------------------------
Before a fresh Python execution, the runner prompts through compile.bat and
displays the block source for approval, except when trusted=true is set for a
normal uncached run. Cache hits do not prompt. run=new and cache=false always
prompt because they request a fresh execution. Declining leaves the block as
source and reports a warning; the prompt does not sandbox approved code.

Python code is run as a script in the first input's directory. The code file
and generated wrapper live in the cache directory, while __file__ is presented
as <working-directory>/__md2pdf_block__.py and the working directory is added
to sys.path. The Python process's stdin is redirected from the null device to
prevent interactive reads from hanging the build; the earlier consent prompt
is read by the Pandoc filter. stdout is displayed in the document; stderr is
also sent to the console. A failed execution produces a traceback/error block
and does not stop Pandoc from rendering the rest of the document.

Matplotlib figures are automatically collected for the PDF. Figures explicitly
saved by the code remain at their requested paths; a PDF-compatible copy is
also captured when enabled. Unsaved figures are captured on show/exit. Figure
files are stored in the cache and embedded in the generated PDF. Non-Python
languages can be added in config\code-fence-runner.lua's language registry using its template
contract; automatic dependency tracking is currently Python-only.

Cache keys include code, language, executable, runtime/package fingerprint,
runner-template fingerprint, figure options, explicit dependency contents,
the first input's working directory, and the cache schema. Successful Python
runs record eligible files read and workspace-local side effects written. A
valid cache hit restores missing side-effect outputs and reuses captured
output/figures. If a side-effect target's parent directory is missing, its
cache entry is treated as stale and the block runs again rather than failing
during restoration. The cache uses a 200-entry LRU index; deleting md2pdf_cache
is safe and only causes reruns.

The automatic Python audit hook is best-effort: it tracks file-open activity,
not arbitrary environment variables, network results, or every possible
external data source. Use deps= for dependencies that cannot be discovered
reliably. Cache hits cannot reflect untracked inputs. Runtime fingerprinting
failure disables cache reuse for that execution.

Failures, limits, and troubleshooting
-------------------------------------
- A missing input or companion filter/template fails before conversion.
- Pandoc failures and XeLaTeX failures are reported in the console. XeLaTeX
  output that exists despite logged errors may still be delivered with warnings.
- If replacing the destination PDF fails, close it in any PDF viewer and check
  directory permissions; the prior PDF is not deleted before the copy attempt.
- The compiler pauses before returning, so it is designed for interactive use.
- Relative assets for all inputs resolve from the first input's directory.
- Only supported local image types (PNG, JPG/JPEG, PDF) are embedded by the
  filter. Remote, missing, or unsupported images are dropped with a warning.
- Python input, environment variables, network calls, and external state are
  not universally cache-tracked. Use run=new/cache=false for a deliberate rerun.
- Python dependencies are not bootstrapped or installed during a build. Install
  required third-party modules into the selected Python interpreter beforehand;
  for example, use `py -m pip install <package>` when PYTHON is `py`.
- Pandoc, Python, TeX packages, and fonts vary by machine; consult the messages
  emitted by [markdown-normalizer], [code-fence-runner], Pandoc, and XeLaTeX before diagnosing
  a blank glyph or incomplete PDF.

Testing and maintenance
-----------------------
The checked-in broad regression input exercises the normal end-to-end path:

       .\compile.bat "documentation\filter-feature-regression.md"

Run that command from the tool root. The generated PDF is beside the fixture in
documentation\. It intentionally includes a controlled Python failure and expected
cleanup warnings; those are not Pandoc/XeLaTeX build failures. Its companion
beginner setup guide is documentation\installation-and-usage.md. The fixture is compiled by
itself with compile.bat and covers Markdown/task-list syntax, LaTeX preamble
recovery, Python execution/cache/failure behavior, citations, and figure
embedding. It also contrasts default cached Python, run=new fresh execution,
and run=false source-only rendering with an optional NumPy/Matplotlib
coin-flip running-average probability graph.

The separate multi-input check uses both regression inputs in one invocation:

       .\compile.bat "documentation\filter-feature-regression.md" "documentation\filter-feature-regression-part-2.md"

The first input determines the PDF path. Verify the four
MULTI_INPUT_PART_* markers appear exactly once in the PDF, ordered as documented
in filter-feature-regression.md. This checks concatenation order and one
rendered output per Python fence; it does not rerun each fence for every input.

The broad regression fixture documentation\filter-feature-regression.md
exercises nested table formatting, math cell parsing, Unicode handling, and
mixed-input fallback state rollback.

1. Check filter syntax/loading without building a PDF:

       pandoc --from=markdown --to=native --lua-filter=config\markdown-normalizer.lua --lua-filter=config\code-fence-runner.lua

   Provide a small Markdown document on stdin or as an input file.
2. Test the compiler with a disposable .md containing metadata, math, a table,
   an image, citations, and a code fence. Verify the PDF and inspect stderr and
   the temporary LaTeX log before cleanup.
3. Test cache behavior in an isolated MD2PDF_CACHE directory with a small
   Python block that writes an execution counter: omitted run/run=true should
   execute on a cold cache and hit on an unchanged run; run=new and cache=false
   should each execute again and refresh the same cache entry.
4. Test failure paths with a missing input, a Python exception, and a controlled
   destination-PDF copy failure; confirm source files and any pre-existing PDF
   remain intact.
5. Keep config\markdown-normalizer.lua's TEXT_PASSES, AST_PASSES, and FINALIZE_STEPS in their
   documented order. Add each new rule/handler to its named ordered registry,
   keep mutable state in its State table, and preserve the config\markdown-normalizer.lua
   then config\code-fence-runner.lua filter order in compile.bat. Keep the two package skip lists
   aligned with packages managed by config\custom.tex.

Extension points
----------------
- Add prose cleanup in config\markdown-normalizer.lua's SCRUB_RULES or whole-text handling in
  TEXT_PASSES; protect code with the existing literal/fence masking helpers.
- Add AST repairs in the matching handler and AST_PASSES entry; report notable
  loss or changes with the filter's warn() function.
- Add executable languages in config\code-fence-runner.lua's register{} table and provide a
  template using the documented @@CODE@@, @@PREFIX@@, @@DEPS@@, @@WRITES@@,
  and @@FIGURES@@ tokens. Use run_exec's cache and renderer contracts rather
  than adding language-specific dispatch to compile.bat.
- Adjust typography, packages, Pandoc variables, or Unicode mappings in
  config\custom.tex, keeping its documented limitations accurate.
- Update this document whenever invocation, ordering, cache semantics,
  metadata handling, output placement, or supported contracts change.
