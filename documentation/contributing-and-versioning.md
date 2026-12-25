PROJECT WORKING RULES
====================

Purpose
-------
These rules apply to anyone changing this repository. Read this file before
making a change. The goal is to preserve the workflow's behavior, keep its
documentation trustworthy, and make version changes auditable without wasting
time rebuilding the full regression document for every small edit.

1. Before changing anything
---------------------------
1. Inspect the repository layout and current version-control status. Identify
   generated files, caches, user inputs, and any uncommitted changes. Preserve
   work that is not part of the requested task.
2. Read README.md and every text guide in documentation\ in full before making
   implementation or architecture changes. For a small, isolated change, at
   minimum read the relevant guide sections and check the other guides for
   conflicting statements.
3. Trace the behavior through the actual implementation before editing. The
   principal components are compile.bat, config\markdown-normalizer.lua,
   config\code-fence-runner.lua, and config\custom.tex. Keep their contracts
   and filter order in mind.
4. State the requested behavior and its acceptance check before editing. Keep
   the change focused; do not fold unrelated cleanup into it.
5. If the request, intended behavior, or scope is unclear, do not make a
   change based on assumptions. Ask the user a specific clarifying question
   and wait for the answer before editing.
6. Prefer a logically general solution that addresses the underlying behavior
   over a one-off fix for a single example. Keep the implementation focused on
   the demonstrated requirement; generality must not introduce unrelated
   behavior, speculative edge-case handling, or unnecessary abstraction.
7. Zero hardcoded machine/host paths: Toolchains, compilers, interpreters, and
   runtime paths must never use machine-specific absolute directories or user
   paths. Resolve executables generally via standard system PATH or relative
   project paths so the workflow remains fully portable across machines.
8. Standard code fence rule of thumb for non-Markdown languages:
   Except Markdown itself, any other language (such as LaTeX, Python, YAML, C,
   C++, Java, or any language added in the future) MUST use fenced code block
   syntax (```<lang> ... ``` or ```{.<lang>} ... ```) for execution, configuration,
   metadata, or rendering. Non-fenced delimiters (such as raw YAML `--- ... ---`,
   unescaped top-level language directives, or custom boundary tokens) are
   strictly prohibited to prevent collisions with Markdown syntax and ensure
   consistent, uniform workflow parsing and maintenance.

2. Implementation comments and source changes
----------------------------------------------
- Before implementing a new feature or changing architecture, add or revise a
  concise source comment at the relevant implementation point that records the
  intended behavior, important invariant, or ordering constraint. Then make
  the implementation match that documented intent in the same change.
- For bug fixes, update or add a source comment when the reason or invariant is
  non-obvious. Do not add comments that merely repeat the next line of code.
- If a change touches Lua, batch, or TeX files, review comments in every
  touched implementation file for accuracy. Do not leave stale comments or
  duplicate the documentation verbatim in source.
- Preserve the critical order in compile.bat:
  markdown-normalizer.lua must run before code-fence-runner.lua.
- Do not silently discard content or turn errors into success-shaped output.
  Keep user-visible warnings and failures consistent with the surrounding
  code's conventions.

3. Documentation review after every project change
--------------------------------------------------
After a behavior, feature, bug-fix, or architecture change:
1. Explicit Documentation Audit Checklist:
   Every project change MUST review README.md and explicitly audit each markdown file
   in the documentation\ folder by name against the modified behavior:
   - README.md: Root entry point, quick start, feature summary, current version number, and code fence options.
   - documentation\rendering-rules.md: Master language rendering reference, TeX group isolation guarantees, and execution models across all supported languages.
   - documentation\installation-and-usage.md: Setup prerequisites, CLI commands, workflow rules of thumb, and beginner-to-advanced usage guidelines.
   - documentation\tex-package-resolution.md: Missing-file classification, TeX distribution manager selection, package prompts, and recovery limits.
   - documentation\workflow-architecture.md: Pipeline stages, filter execution order, multi-pass compilation, error annotator recovery, and persistence architecture.
   - documentation\markdown-normalizer-architecture.md: Text cleaning passes, Unicode symbol normalization, citation resolution, and AST mutation contracts for markdown-normalizer.lua.
   - documentation\code-fence-runner-architecture.md: Code execution, language dispatch, policy tables, wrapper synthesis, and cache hash specifications for code-fence-runner.lua.
   - documentation\contributing-and-versioning.md: Working rules, documentation audit requirements, testing guidelines, and the cumulative line-count version ledger.
   - documentation\workflow-assessment.md: Technical assessment scorecard, operational security analysis, and architectural limitations.
   - documentation\filter-feature-regression.md: Primary end-to-end regression fixture exercising normalized formatting, preamble extraction, and standard behaviors.
   - documentation\filter-feature-regression-part-2.md: Companion regression fixture verifying multi-input concatenation order and single-output execution guarantees.
  - documentation\compiled-fence-test.md: Manual regression fixture covering representative executable fence languages, attributes, and failure modes; it is not exhaustive.
2. Update README.md and each affected guide in the same change. Keep definitions,
   syntax, policy tables, error diagnostics, and feature descriptions synchronized.
3. Confirm that unaffected guides remain accurate. Do not edit unrelated files
   merely to make every document appear changed; record no change when the
   content is still correct.
4. Keep command examples, paths, folder layout, feature descriptions, known
   limitations, and expected results consistent across all documentation files.
   The README is the GitHub entry point and must never contradict any guide.

Documentation-only edits still require checking links and nearby references,
but do not require a PDF build unless a documentation test specifically needs
one.

4. Testing and the regression fixture
-------------------------------------
- Mandatory for every feature addition and bug fix: create or update a focused
  test input (.md or .txt) that exercises the changed behavior, then run that input
  through the real `compile.bat` workflow. Verify the relevant PDF content,
  console warning/error, or Python side effect—not merely that the process
  exited. Keep the case in the regression fixture when it is a lasting
  supported behavior; otherwise use a disposable test file and remove it
  after the test.
- If the behavior is specifically multi-input, use at least two inputs.
  If it involves Python, exercise it only with trusted test code and verify the
  expected output/cache/side effect. For an expected failure, confirm the
  expected diagnostic and whether the PDF is or is not produced/preserved.
- Additional focused checks such as Lua filter loading, static path/link
  checks, or cache-unit probes are useful, but do not replace the required
  workflow test for a feature or bug fix.
- Documentation-only, comment-only, and formatting-only changes do not require
  a compile test unless they alter a documented example or expected behavior;
  validate links, paths, and wording instead.
- Do NOT compile filter-feature-regression.md after every change. It is a
  comparatively large end-to-end demonstration; rebuilding it for an unrelated
  documentation edit or a small isolated change wastes time and compute.
- The mandatory test is a small, targeted test case, not a requirement to
  rebuild the full FILTER_FEATURE_REGRESSION fixture. A short disposable test
  input is sufficient when it verifies the exact change.
- The regression fixture is available to any user as an end-to-end workflow
  check. Its single-input and two-input commands, expected warnings, marker
  checks, and output location are documented in
  filter-feature-regression.md.
- Run the relevant fixture when changing the pipeline, either Lua filter,
  template behavior, Python execution/cache behavior, or when a complete
  integration check is needed. Run it before a release when practical, or when
  the user explicitly requests full validation. Do not claim it was run if it
  was not run.
- Do not mark a feature or bug fix complete until its focused test has
  run through `compile.bat` and its expected behavior has been checked. If
  required dependencies or tools are unavailable, report the test as blocked
  and state the blocker; do not silently substitute a weaker check.
- When a test is skipped, state why and report which focused checks were run.
  Expected Python failure messages inside the fixture are not themselves a
  failed PDF build; verify the expected PDF/output as documented.

5. Git and change hygiene
-------------------------
- Check `git status` before and after work. Never discard or overwrite unrelated
  user changes.
- Keep each commit focused and explain the user-visible reason. Review the
  staged diff, including documentation and generated files, before committing.
- Do not commit md2pdf_cache contents, temporary build files, or personal
  input/output files. This repository already tracks a regression PDF; update
  that existing artifact only when the requested deliverable or an agreed
  release process requires it. Do not regenerate or stage it for routine edits.
- Do not use destructive history rewriting or force-push shared branches.
- Keep user changes and generated artifacts separate from source changes. The
  repository's .gitignore is the authority for ignored runtime files; review it
  before adding new generated output.

6. Version policy and line-change tracking
-------------------------------------------
Starting version: 1.0.0
Line-change budget: 500 changed lines per version cycle; releases may occur earlier
Starting accumulated count: 0

The project adopts 1.0.0 as its working baseline when this policy is accepted.
Version tags and published releases are managed separately from this ledger.
If a formal baseline tag is used, name it v1.0.0; do not move an existing tag.

The 500-line budget is a tracking threshold, not a requirement to delay a
release. A user-facing feature or other meaningful change may be versioned
before the threshold. Apply the project's version increment rules to each
intentional release:
- Bug fixes and small, backward-compatible feature additions increment the
  patch number: for example, 1.2.0 -> 1.2.1 -> 1.2.2.
- A major feature addition increments the middle number and resets the patch
  number: for example, 1.2.2 -> 1.3.0 -> 1.4.0.
- An incompatible public behavior/API change increments the first number and
  resets the other numbers: for example, 1.4.0 -> 2.0.0.
- A focused follow-up fix released after a patch may use a fourth component:
  1.8.8 -> 1.8.8.1. Increment that component for each follow-up in the same
  patch series; the next regular patch returns to three components.
- Documentation-only or maintenance-only releases use the patch increment
  unless they are included in another versioned change.

A version increment starts a new line-count cycle at zero regardless of the
previous cycle's count. This ledger records version changes; Git commits, tags,
and publication are managed separately.

Counting rule:
- Count changed lines only in project-maintained system files whose content
  directly affects workflow execution, processing, configuration, or output.
  Exclude documentation, regression fixtures, sample/user inputs, and other
  non-implementation content. A replacement counts as one deletion plus one
  addition. Renames with no content changes count as zero.
- Do not count .git internals, caches, temporary files, generated PDFs or other
  generated binaries, or personal documents that are not project-maintained.
- For each merged/accepted change, record its date or commit identifier, a
  short description, the added/deleted line counts for qualifying system
  files only, and the new cumulative total in the ledger below. Use Git diff
  statistics, classify changed paths by their role in the workflow, sum
  numeric additions and deletions for qualifying files, and skip binary rows.
  Do not stage personal files or generated artifacts just to count them, and
  do not estimate from file length.
- When a release is made, record its version and reason, then reset the new
  cycle's count to zero. The 500-line budget may prompt a release review but
  does not force a release or determine the version increment.
- Update this ledger and any version references in README.md in the same
  versioning change. Create the corresponding Git tag/release only after the
  versioned change is committed and validated.

Line-count ledger
-----------------
Baseline
  Version: 1.0.0
  Starting count: 0 / 500

Change ledger
  2026-11-04 | Python consent and workspace-scoped cache | source +41 / -16 | 57 / 500
  2026-11-05 | Mixed-input rollback and nested table math formatting | source +87 / -13 | 157 / 500
  2026-11-05 | Added manual normalizer fix fixture | source +0 / -0 | 157 / 500
  2026-11-05 | YAML presentation page-size preset | source +22 / -6 | 185 / 500
  2026-11-05 | Versioned presentation page-size feature as 1.1.0 (MINOR)

Version 1.1.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-05 | YAML-controlled title-rule visibility | source +24 / -2 | 24 / 500
  2026-11-05 | Versioned title-rule option as 1.2.0 (MINOR)

Version 1.2.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-07 | Fenced YAML metadata, unified fence rules, and console color themes | source +109 / -15 | 124 / 500
  2026-11-07 | Versioned fenced YAML, unified fences, and console theme as 1.2.1 (PATCH)

Version 1.2.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-07 | Localized XeLaTeX error recovery, list math normalization, and Windows default Python launcher | source +269 / -7 | 276 / 500
  2026-11-07 | Versioned localized XeLaTeX error recovery as 1.2.2 (PATCH)

Version 1.2.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-07 | Executable C, C++, and Java code fences with universal attributes and persistent caching | source +281 / -42 | 323 / 500
  2026-11-07 | Versioned C, C++, and Java code fences as 1.3.0 (MINOR)

Version 1.3.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-07 | Migrated documentation files from .txt to .md and updated cross-references | source +0 / -0 | 0 / 500
  2026-11-07 | 579a93d | Universal block boundary spacing and disabled simple_tables | source +55 / -3 | 58 / 500
  2026-11-07 | Scaffolding macro redefinition demotion, universal code fence isolation, and disabled raw_tex | source +58 / -11 | 127 / 500
  2026-11-07 | XeLaTeX log unwrap threshold alignment, JAVAC_COMPILER empty guard, and documentation consistency | source +7 / -6 | 140 / 500
  2026-11-08 | 10c8b08 | Premature citeproc warning elimination (moved citation resolution entirely to normalizer) | source +0 / -1 | 141 / 500
  2026-11-08 | LaTeX code fence preamble-only command routing, local macro scoping, and regression fix | source +4 / -2 | 147 / 500
  2026-11-08 | Versioned citeproc fix, preamble-only command routing, and documentation consistency as 1.3.1 (PATCH)

Version 1.3.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-09 | 8b9bca6 | LaTeX fence font family extraction, global conflict protection, and operator hoisting safety | source +144 / -8 | 152 / 500
  2026-11-09 | Versioned font family extraction, global conflict protection, and operator hoisting safety as 1.3.2 (PATCH)

Version 1.3.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-09 | Synchronized rendering rules, test suites, regression fixtures, and explicit documentation audit checklist | source +0 / -0 | 0 / 500
  2026-11-09 | LaTeX fence paired delimiter hoisting safety and TeX primitive (\def, \let) extraction | source +62 / -7 | 69 / 500
  2026-11-09 | Versioned paired delimiter hoisting safety and TeX primitive extraction as 1.3.3 (PATCH)

Version 1.3.3 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-10 | LaTeX preamble demotion without begin{document}, nested env stack, robust display math unwrap, and currency math isolation | source +33 / -18 | 51 / 500
  2026-11-10 | Versioned Group 2 LaTeX and Markdown pipeline fixes as 1.3.4 (PATCH)

Version 1.3.4 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-10 | Full Unicode subscript coverage, newtheorem reset counters, unbraced operator commands, AST raw tex protection, and trailing backslash code spans | source +136 / -43 | 179 / 500
  2026-11-10 | Versioned silent LaTeX and Markdown pipeline fixes as 1.3.5 (PATCH)

Version 1.3.5 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-10 | Universal preamble hoisting (DeclarePairedDelimiterX/XPP, newtheorem counters/styles, hypersetup, mathtoolsset), bare display math auto-wrapping, physics collision guards, and dynamic theorem environment registration | source +93 / -13 | 106 / 500
  2026-11-10 | Versioned universal preamble hoisting, math wrapping, and theorem environment registration as 1.3.6 (PATCH)

Version 1.3.6 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-10 | Starred cross-references/citations, URL/href/footnote AST preservation, space-tolerant begin/end regexes, and universal SIMPLE_PREAMBLE hoisting | source +54 / -24 | 78 / 500
  2026-11-10 | Spaced document begin/end unwrapping, minted verbatim masking, and top-to-bottom header-includes ordering | source +17 / -15 | 110 / 500
  2026-11-10 | Odd-backslash parity check for escaped dollars in single-line math | source +7 / -2 | 119 / 500
  2026-11-10 | CLI metadata overlay, space-tolerant newtheorem, comment parity after breaks, error annotator path/boundary matching, and prose pagebreak/spacing preservation | source +98 / -32 | 249 / 500
  2026-11-10 | Starred macro markdown protection, group-comment handling, trailing env comment closure, file URI/query image cleaning, and pandoc fallback paths | source +56 / -16 | 321 / 500
  2026-11-10 | Blockquote-aware math and tables, environment boundary and row spacing protection, and %20 image path decoding | source +36 / -19 | 376 / 500
  2026-11-10 | Accurate javac availability check, structural pagebreak boundary separation, and spacing/layout command preservation | source +11 / -1 | 388 / 500
  2026-11-10 | Babel multilingual font mapping (Bengali, Hindi, CJK) and automatic script routing | source +26 / -3 | 417 / 500
  2026-11-10 | Versioned multilingual font support and pipeline stabilization as 1.3.7 (PATCH)

Version 1.3.7 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-10 | Automated environment installer setup.bat for Pandoc, LaTeX, and package configuration with optional runtime checks | source +264 / -0 | 264 / 500
  2026-11-10 | Multilingual script router for Bengali, Hindi, and CJK with str_fix repair | source +55 / -2 | 321 / 500
  2026-11-10 | List-continuation and indented math/environment literal unmasking in mask_literals | source +23 / -0 | 344 / 500
  2026-11-16 | Local file link normalization (file URI stripping, %20 decoding, and run: OS launch emission) | source +24 / -0 | 368 / 500
  2026-11-24 | Breakable colorful nested boxes (tcolorbox) and callout div support | source +64 / -11 | 443 / 500
  2026-11-24 | Historical colored box syntax and color divergence (superseded: current source has no ```color fence / pass_color_fences; use marginbox/tcolorbox/vbox and assign_box_colors) | source +94 / -0 | 537 / 500
  2026-11-24 | Versioned colorful boxes and dynamic color divergence as 1.3.8 (PATCH; historical color-fence syntax later removed)

Version 1.3.8 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-24 | Space boundary protection for fenced divs, callout boxes, and tcolorbox | source +6 / -1 | 7 / 500
  2026-11-24 | Whiteboard single-page layout with dynamic canvas height and strict pagebreak prohibition | source +65 / -6 | 72 / 500
  2026-11-24 | Flexible whiteboard width with 11in minimum floor, table column protection, and unbreakable box overflow fix | source +135 / -6 | 207 / 500
  2026-11-24 | Whiteboard multi-page height limit ceiling (100in) and breakable box page overflow handling | source +21 / -10 | 228 / 500
  2026-11-24 | Documented nested child box tcolorbox pagebreak limitation across features and limitations | source +0 / -0 | 228 / 500
  2026-11-24 | Whiteboard maximum width ceiling clamp (100in) matching height limit | source +5 / -0 | 233 / 500
  2026-11-24 | Pure TeX marginbox architecture replacing rigid vbox/tcolorbox with 100% nested child box pagebreakability | source +258 / -28 | 463 / 500
  2026-11-24 | Bold marginbox design with solid header band, accent bar, and drop shadow | source +93 / -34 | 522 / 500
  2026-11-24 | Versioned pure TeX breakable marginbox with bold header band and drop shadow as 1.3.9 (PATCH)

Version 1.3.9 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-24 | Dual-box ecosystem: side-by-side marginbox and vbox/tcolorbox, fence mapping, and shared random color divergence | source +124 / -31 | 155 / 500
  2026-11-24 | Stabilized marginbox 3-pass TikZ overlay rendering and protected whiteboard preamble aux loading | source +18 / -3 | 176 / 500
  2026-11-24 | Declarative Mermaid vector PDF diagram rendering, SHA-1 caching, and mmdc CLI auto-detection | source +77 / -4 | 257 / 500
  2026-11-24 | Whiteboard maximum width ceiling notification in compile.bat and LaTeX warning | source +25 / -1 | 283 / 500
  2026-11-24 | Hoist and guard DeclareMathSymbol, DeclareMathDelimiter, and DeclareMathAccent in LaTeX fences | source +18 / -1 | 302 / 500
  2026-11-24 | Universal preamble hoisting for colors, math alphabets, setters, counters, lengths, and symbols | source +84 / -31 | 417 / 500
  2026-11-24 | Allow sequential operator redeclaration in same fence while preserving cross-fence conflict protection | source +0 / -3 | 420 / 500
  2026-11-24 | Co-occurrence hoisting for local macros sharing tokens with universal permeables in same fence | source +46 / -6 | 472 / 500
  2026-11-24 | Versioned pure TeX marginbox, dual-box ecosystem, Mermaid diagrams, whiteboard canvas, expanded preamble hoisting, and co-occurrence hoisting as 1.4.0 (MINOR)

Version 1.4.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-25 | Explicit universal permeable fence latex_unv / tex_unv and strict local latex fence validation | source +96 / -122 | 218 / 500
  2026-11-25 | Single latex_unv pass-through, begin-doc boundary, and usepackage exception in standard latex | source +146 / -475 | 839 / 500 (cycle limit exceeded, versioned as 1.4.1 PATCH)

Version 1.4.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-25 | Generalize library import detection (\use and \Require prefix) covering usetikzlibrary and usepgfplotslibrary | source +12 / -10 | 22 / 500
  2026-11-25 | Remove hardcoded has_preamble_only_command, enforcing pure boundary and fence rules | source +0 / -27 | 49 / 500
  2026-11-25 | Generational box color assignment: uniform same-generation color and strict tree-wide ancestor divergence | source +38 / -15 | 102 / 500
  2026-11-25 | Versioned generalized library imports, pure boundary-based fence validation, and generational box coloring as 1.4.2 (PATCH)

Version 1.4.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-25 | Disambiguate inner unadorned code fences in pass_box_fences via global fence census | source +77 / -8 | 85 / 500
  2026-11-25 | Map marginbox violet preset to distinct LaTeX Violet preventing RoyalPurple collision | source +1 / -1 | 86 / 500
  2026-11-26 | Replace fence census with inside-out center-to-surface reduction logic in pass_box_fences | source +81 / -82 | 249 / 500
  2026-11-26 | Algorithmic random color generation with ancestor collision check and regeneration | source +73 / -19 | 341 / 500
  2026-11-26 | Add whiteboard_html layout preset with final-step LaTeX-to-HTML conversion, LaTeX.css styling, and hierarchical collapsible nested details boxes | source +134 / -1 | 476 / 500
  2026-11-26 | Exact box color fidelity for HTML details boxes via LaTeX hypertarget metadata transfer | source +55 / -17 | 514 / 500 (cycle limit reached, versioned as 1.4.3 PATCH)

Version 1.4.3 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | XeLaTeX-to-SVG compilation pipeline safety net for HTML export (TikZ, CircuiTikZ, chemfig, quantikz, forest, and htmlsvg fence/env), algorithmic Plane-1 Unicode math normalization, and offline MathJax shield | source +704 / -68 | 772 / 500 (cycle limit exceeded, versioned as 1.5.0 MINOR)

Version 1.5.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Automatic build-time MathJax incompatibility detector and SVG fallback routing for display math, inline math, and complex environments | source +104 / -0 | 104 / 500
  2026-11-26 | Cross-device HTML portability: responsive equation/table scroll wrappers, touch hit targets, automatic system dark mode, floating reading toolbar, and smart print stylesheet | source +403 / -4 | 511 / 500 (cycle limit reached, versioned as 1.5.1 PATCH)

Version 1.5.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Add mandatory Node.js and npm automated verification and installation to setup.bat | source +72 / -12 | 84 / 500
  2026-11-26 | Self-contained zero-external-network HTML math via native MathML and progressive polyfill | source +33 / -14 | 131 / 500
  2026-11-26 | Universal MathML token and fallback layout: enforce horizontal token flow and pure CSS fraction/script layout | source +50 / -8 | 189 / 500
  2026-11-26 | Expand HTML canvas max-width to min(96vw, 1320px) and optimize nested box padding for deep nesting width | source +49 / -4 | 242 / 500
  2026-11-26 | Revert mobile MathML hacks and restore desktop Chrome MathJax engine | source +29 / -118 | 271 / 500
  2026-11-26 | Dynamic whiteboard canvas expansion in HTML: scale document width from box nesting depth and content | source +81 / -12 | 352 / 500
  2026-11-26 | Enforce full whiteboard canvas width expansion beyond viewport in latex.css (and print reset) | source +5 / -2 | 359 / 500
  2026-11-26 | Remove leftover mobile viewport media queries in latex.css and sync README and architecture docs with PDF/HTML whiteboard behavior | source +0 / -41 | 400 / 500
  2026-11-26 | Comprehensive bold math normalization (\mathbf lowercase Greek, symbols, operators, trig/log functions, Strong inline math) and MathJax \checkmark macro | source +184 / -13 | 597 / 500 (cycle limit reached, versioned as 1.5.2 PATCH)

Version 1.5.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Switch HTML MathJax to self-contained tex-svg-full.js so embedded builds retain built-in boldsymbol, ams, and offline glyph paths | source +11 / -3 | 14 / 500
  2026-11-26 | Make page-layout: whiteboard_html HTML-only in compile.bat by skipping full-document XeLaTeX PDF generation | source +19 / -4 | 37 / 500
  2026-11-26 | Add top red incompatible-viewer warning banner (#viewerCompatWarning) with ES5 capability & MathJax verification in whiteboard_html | source +113 / -3 | 153 / 500
  2026-11-26 | Add Option A container-anchored PDF-style annotations (Pen, Highlighter, Sticky Notes, Eraser, Undo/Clear, Save HTML self-contained export, draft auto-save, print preservation) | source +833 / -26 | 1012 / 500 (cycle limit exceeded, versioned as 1.6.0 MINOR)

Version 1.6.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Add cursor line-by-line highlighting, in-place Save HTML overwrite + Save As modal window, and beforeprint/afterprint full box expansion for Ctrl+P | source +507 / -2 | 509 / 500 (cycle limit reached, versioned as 1.6.1 PATCH)

Version 1.6.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Move unified PDF-viewer-style toolbar to pinned top bar (#floatingToolbar top:0) with Print button and automatic body top-padding offset sync | source +22 / -41 | 63 / 500
  2026-11-26 | Unwrap Pandoc Highlighting/Shaded code blocks to verbatim/lstlisting in tex-to-html-preprocessor.lua (clearing fvextra verbatim redefinitions) so HTML renders proper pre/code with intact indentation and line breaks | source +131 / -0 | 194 / 500
  2026-11-26 | Add html/htm interactive attachment fence for whiteboard_html (inline HTML or .html path resolution, recursive local CSS/JS/ES-module/image inlining, non-fatal missing-asset warnings, PDF placeholder, and Blob new-tab launcher) | source +787 / -1 | 982 / 500 (cycle limit exceeded, versioned as 1.7.0 MINOR)

Version 1.7.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Add dirty Save HTML indicator, beforeunload close guard, and on-leave/status-click unsaved-annotations popup menu (#wbUnsavedPopup) | source +170 / -11 | 181 / 500
  2026-11-26 | Add instant CSS hover tooltips (.wb-has-tip) on Save HTML and Save As explaining local update vs standalone sharing | source +42 / -2 | 225 / 500 (versioned as 1.7.1 PATCH)

Version 1.7.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Add accent-tinted bottom ▲ Collapse button (.marginbox-footer / .wb-box-collapse-btn) inside every expanded box generation with off-screen header scroll recovery | source +68 / -3 | 71 / 500
  2026-11-26 | Add offline Markmap Tree View (config/graph-markdown-extractor.lua, config/markmap/package.json + build-graph.js, setup.bat installer, L1 default view, cream typography, 60/40 draggable VS Code-style Split View sash, L1-L3/All depth, Search+zoom, Export .svg, New Tab, exact item-level Jump ↗) and leftmost PDF-style Table of Contents drawer (#btnToggleToc / #wbTocDrawer, rightmost Expand All) | source +2671 / -27 | 2742 / 500 (pending release; exceeds 500-line cycle budget -> next MINOR 1.8.0)
  2026-11-26 | Shrink whiteboard_html size in both offline and repo-linked CDN modes: gzip-compress #wbGraphData (v:2) + lazy-loaded #wbVendorGz (v:1, DecompressionStream), extract viewer runtime to config/wb-viewer.js, commit static config/markmap/vendor/ assets, add html-assets: offline|cdn + html-cdn-base YAML options, and add CDN offline/reconnect warning banner (#wbCdnOfflineBanner + Reload Page button) | source +1005 / -1172 (modified tracked source) + new config/wb-viewer.js, config/graph-markdown-extractor.lua, config/markmap/ | versioned as 1.8.0 MINOR

Version 1.8.0 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-26 | Center bottom ▲ Collapse button (.marginbox-footer) horizontally inside collapsible boxes | source +1 / -1 | 2 / 500
  2026-11-27 | Render Tree View ↗ jump buttons as unclipped SVG badges (<g class="wb-mm-jump wb-mm-jump-svg">) outside foreignObject, strip inline jump buttons from build-graph.js, and await KaTeX CSS load in CDN mode | source +108 / -36 | 146 / 500 (versioned as 1.8.1 PATCH)

Version 1.8.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Replace inline nested box width expansion with responsive floating breadcrumb box modal (#wbBoxModalBackdrop, Split View right-pane scoping, Expand All/print inline fallback, html-box-mode: popup|inline), lock main-page scroll while modal open, keep TOC accessible above/beside modal, remove redundant bottom ▲ Collapse button, and add mobile/tablet responsive CSS | source +580 / -61 | 641 / 500 (versioned as 1.8.2 PATCH)

Version 1.8.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Seal higher-tick unadorned code fences inside boxes in pass_box_fences, and sync <html> background/theme classes with <body> for CDN dark mode | source +33 / -5 | 38 / 500 (versioned as 1.8.3 PATCH)

Version 1.8.3 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Seal excess unadorned bare code fences (e.g. ``` ... ``` ASCII diagrams inside ```marginbox) before LIFO box pairing in pass_box_fences | source +60 / -0 | 60 / 500 (versioned as 1.8.4 PATCH)

Version 1.8.4 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Add portable VS Code Whiteboard HTML Preview extension (vscode-extension/, install-vscode-extension.bat, Lua source-map scroll sync skipping collapsed boxes, GitHub filter fallback, setup.bat auto-runner, and Webview Save bridge) | source +1530 / -10 | 1540 / 500 (versioned as 1.8.6)

Version 1.8.6 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Preserve HTML line breaks inside Markdown tables and LaTeX minipage table cells | source +66 / -2 | 68 / 500
  2026-11-27 | Keep the VS Code preview unchanged on save and add in-preview refresh | source +19 / -2 | 89 / 500
  2026-11-27 | Versioned the preview and table fixes as 1.8.7 (PATCH)

Version 1.8.7 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-27 | Build timeout support and subsequent fixes/reverts through the 1.8.8 release | source +193 / -114 | 307 / 500 (versioned as 1.8.8 PATCH)

Version 1.8.8 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-28 | Unicode-safe Windows HTML paths and decoding of saved-page local asset URLs | source +44 / -9 | 53 / 500
  2026-11-28 | Preserve explicit ordered-list starts in the HTML LaTeX-reader pass | source +4 / -0 | 57 / 500 (versioned as 1.8.8.1 PATCH)

Version 1.8.8.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-29 | Template-aware LaTeX fence filtering, duplicate-definition protection, title/TOC cleanup, and failure-triggered TeX package diagnosis and recovery | source +1852 / -4 | 1856 / 500 (cycle limit exceeded, released as v1.8.9 PATCH)

Version 1.8.9 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-29 | Refine Tree View/TOC for executable code fences ([<lang>_code]) and latex/latex_unv SVG bodies (AST extraction, custom/physics/mathtools KaTeX guard, top-level & embed SVG jump), strip hoisted latex_unv preamble safely from HTML intermediate, tag LaTeX SVGs (wb-latex-svg) for VS Code scroll sync, and render Mermaid fences client-side in VS Code Webview | source +267 / -37 | 304 / 500 (versioned as 1.8.9.1 PATCH)

Version 1.8.9.1 cycle
  Starting count: 0 / 500

Change ledger
2026-11-30 | Prevent VS Code preview hangs by closing child stdin and wiring a 60s timeout fallback in execFileAsync, pass MD2PDF_CACHE alongside MD2PDF_CACHE_ROOT so cached figures resolve inside localResourceRoots, set MD2PDF_CONFIRM_EXEC=0 for non-interactive preview execution, and URI-decode local image paths in transformHtmlForWebview | source +18 / -5 | 23 / 500 (versioned as 1.8.9.2 PATCH)

Version 1.8.9.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-11-30 | Fix A4 braced page-break `str_fix` crash, unquoted multi-word HTML fence attributes, `img` fallback with valid PNG, raw custom `newtheorem` collection, and whiteboard_html `<br>` table-cell text loss; sync shipped docs to current source | source +124 / -13 | 137 / 500 (versioned as 1.8.9.3 PATCH)

Version 1.8.9.3 cycle
  Starting count: 0 / 500

Change ledger

Version 1.8.9.4 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-02 | MathJax v3 injects its right-click context menu and info popups directly into <body> with a default z-index of 200–201, causing them to render behind .wb-box-modal-backdrop (z-index: 8800). Override .CtxtMenu_MenuFrame (10050) and .CtxtMenu_ContextMenu / .CtxtMenu_Menu / .CtxtMenu_Info (10051) in config/latex.css so equation menus and popups appear above all whiteboard overlays and toolbars. | source +10 / -0 | 10 / 500 (versioned as 1.8.9.4 PATCH)

Version 1.8.9.5 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-02 | Fixed setup.bat for compulsory python installation, fixed .gitignore | source +0 / -0 | 10 / 500 (versioned as 1.8.9.5 PATCH)

Version 1.8.9.6 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-03 | Fix A4 braced page-break `str_fix` crash (BUG 1), unquoted multi-word HTML fence attributes (BUG 2), `latex`/`latex_unv` `\global\def`/`\protected\def` prefix crash and `\xdef` gap (BUG 3), `img` fallback with valid PNG (BUG 4), raw custom `newtheorem` collection (BUG 6); add YAML fence space protection parity in `extract_yaml_fences`; make `header-left` optional with zero-width header rule and no page number in `custom.tex` | source +28 / -3 | 31 / 500 (versioned as 1.8.9.6 PATCH)

Version 1.8.9.7 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-18 | Accept fence delimiters (```, ~~~) at any indentation; de-indent unfenced content indented 4+ spaces; protect list continuations and fenced code | source +88 / -1 | 89 / 500 (versioned as 1.8.9.8 PATCH)

Version 1.8.9.8 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-18 | VS Code extension: portable README paths; untitled/unsaved document preview via temp file (no tab close); autoRefreshOnSave setting (default false); scroll bridge disables on edit with bottom banner; Refresh Preview re-enables scroll sync | source +25 / -16 | 41 / 500 (versioned as 1.8.9.9 PATCH)

Version 1.8.9.9 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-19 | VS Code extension Jump-to-Content command (editor->preview, opens marginbox modal chain, keeps collapsed box in view after close); editor-to-preview auto-scroll disabled while preview-to-editor retained; both actions moved from injected webview buttons to the VS Code editor title bar | source +107 / -58 | 165 / 500 (versioned as 1.8.10 MINOR)

Version 1.8.10 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-19 | General LaTeX text-symbol rendering in whiteboard_html: Math filter converts `\text{...}` payloads via Pandoc's own LaTeX reader to Unicode, so textcomp commands (\AA, \ae, \copyright, \S, …) render as glyphs instead of literal command names in MathJax; no hardcoded command table | source +25 / -0 | 25 / 500 (versioned as 1.8.10.1 PATCH)

Version 1.8.10.1 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-22 | VS Code preview: title-bar Refresh Preview now resets the scroll-bridge state (scrollBridgeDisabled=false + contentHash) so the preview-to-editor scroll bridge works again after an edit + refresh | source +2 / -0 | 2 / 500 (versioned as 1.8.10.2 PATCH)

Version 1.8.10.2 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-24 | VS Code preview: undo-to-preview-text auto-reconnects scroll bridge after 500ms debounce (frozen contentHash + banner removal); large-document build timeout raised 60s -> 300s; Tree View node boxes with matching measurement CSS and branch spacing (paddingX 14, spacingHorizontal 100, spacingVertical 24) for both offline and CDN | source +43 / -16 | 59 / 500 (versioned as 1.8.10.3 PATCH)

Version 1.8.10.3 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-24 | Global line, math, and list spacing in `custom.tex`: `\setstretch{1.25}` via `setspace`, `\lineskiplimit{2pt}`, `\lineskip{4pt}`, `\jot{6pt}`, and `\tightlist` with `itemsep=3pt`/`parskip=1pt`; fonts unchanged | source +5 / -1 | 5 / 500 (versioned as 1.8.10.4 PATCH)

Version 1.8.10.4 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-24 | `setup.bat`: ask before installing Python with warning that `resolve_tex.py` will not work if declined; check installer errorlevel and verify on PATH before reporting success; fix MiKTeX package list (`setspace`, `lm`, `tex-gyre`, `mpm --update-db`, remove invalid IDs); real TeX Live check (`call tlmgr list --only-installed`); Node.js MSI 20 -> 24 and msiexec error/verification; TeX Live PATH prepend and Pandoc `%LOCALAPPDATA%\Pandoc` PATH fix; remove tracked `documentation\filter-feature-regression.pdf` | source +61 / -32 | 66 / 500 (included in 1.8.10.4 PATCH)
  2026-12-25 | `config\resolve_tex.py`: fix all 6 showstopper bugs from code review — match `-file-line-error` error regexes, execute `raw_engine_path` instead of resolved symlink, catch `TimeoutExpired`/`OSError`/`EOFError`/`KeyboardInterrupt` exiting 2, clear stale `.log` + resolve `-output-directory`/`-jobname`, earliest-match-by-offset parsing, filename allowlist before `tlmgr`/`miktex`, strip `"http"`/`"cannot open"` from network keywords | source +217 / -64 | 66 / 500 (included in 1.8.10.4 PATCH)

Version 1.8.10.5 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-25 | `config\custom.tex`: `\usepackage[no-math]{fontspec}` stops `fontspec` overwriting math accents at `\begin{document}`, fixing `realhats` and the `\mathbf{\Gamma}`/`\mathbf{\Delta}` missing-character bug; `documentation\SKILL.md` placeholder text wrapped in `\text{}`; `compile.bat` primary XeLaTeX pass adds `-halt-on-error`; `config\resolve_tex.py` adds `kpsewhich` install verification, stdout+stderr combining, `self_update`/`verification` error classes, `tlmgr update --self` + single-prompt UAC elevation + CTAN mirror fallback + `mktexlsr`, local-timeout classification, and Windows process-tree kill on timeout; `verify_uac_caveat.py` live verifier added | source +390 / -30 | 390 / 500 (versioned as 1.8.10.6 PATCH)

Version 1.8.10.6 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-25 | 4 bug fixes in resolve_tex.py (run_cmd TypeError, UAC cleanup crash, timeout/fallback wiring, --no-persistent-downloads flag) + initial math-bracket scrub attempt in markdown-normalizer.lua (later replaced) + SKILL.md response format updates + README v1.8.10.6 notes | source +45 / -18 | 45 / 500 (PATCH)
  2026-12-25 | `config\markdown-normalizer.lua`: route escaped prose-placeholder recovery through the active math AST pipeline after input rereading, preserving real bracketed math; skip bold wrapping for `\overrightarrow` and `\mathring`; add focused regression and update docs | source +27 / -24 | 72 / 500 (PATCH)
  | versioned as 1.8.10.6 PATCH

Version 1.8.10.7 cycle
  Starting count: 0 / 500

Change ledger
  2026-12-25 | `config\resolve_tex.py`: exit code fix — changed `sys.exit(2)` → `sys.exit(1)` for generic "Compilation failed, no missing-file error detected" and for `missing.kind != PACKAGE_CANDIDATE` so `compile.bat` continues to `error-annotator.lua` instead of aborting with `TEX PACKAGE RESOLUTION FAILED` | source +2 / -2 | 2 / 500 (PATCH)
  2026-12-25 | `Agent\resolvetexfolder\Run-Resolver-Tests.py`: test mock `compile_document` now returns 3 values `(code, log, log_path)` instead of 2 | source +1 / -1 | 1 / 500 (PATCH)
  2026-12-25 | `Agent\config\resolve_tex_new.py`: unpack `code, log_text, log_path = compile_document(...)` (3 values) instead of `(code, log_text)` (2 values) | source +1 / -1 | 1 / 500 (PATCH)
  | versioned as 1.8.10.7 PATCH

7. Release readiness
-------------------
Before publishing a version:
- Confirm the README and every documentation file are accurate and internally consistent.
- Review the source diff and ensure the version ledger is current.
- Run focused checks for the changed behavior and the single-/multi-input
  regression when changes affect end-to-end compilation.
- Confirm generated PDFs/logs/caches and personal files are not included
  accidentally.
- Verify the version/tag and release notes describe what was actually tested.

These are project maintenance rules, not a promise that every platform,
dependency combination, or arbitrary input is supported.
