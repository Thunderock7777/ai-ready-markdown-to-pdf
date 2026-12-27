from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

# Crosscheck of Agent\hypothetical_mode.md Rule 5 (LaTeX -> SVG in whiteboard_html)
# against the CURRENT (old-mode) pipeline. Rule 5's old-mode half is implemented;
# the new-mode half (no template / no unv strip / body-only standard latex) is
# hypothetical and has no implementation to exercise here.
append("## RULE 5 CROSSCHECK — LaTeX -> SVG in whiteboard_html (vs Agent\\hypothetical_mode.md Rule 5)")

META = "```yaml\ntitle: Rule5 Crosscheck\npage-layout: whiteboard_html\n```\n\n"

R5_DOC = ("`Agent\\hypothetical_mode.md` Rule 5 (lines 48-56) — old mode: template+unv preamble "
          "reused, unv block stripped, each latex fence appended and converted to SVG one by one")

R5_SRC = [
    "`Agent\\hypothetical_mode.md` Rule 5 — lines 48-56",
    "`config\\code-fence-runner.lua` — `html_svg_body` 1378-1380; `render_latex_unv` preamble append 1413-1417; `render_latex` body wrap 1460-1464; `render_htmlsvg` 1509-1511; `process_code_block` is_whiteboard_html 2425",
    "`config\\tex-to-html-preprocessor.lua` — preamble reuse 51-59; `render_snippet_to_svg` 249-301; per-env conversion 495-501; unv strip 711",
    "`compile.bat` — `TEX_OUTPUT`/`HTML_TEX` 81-82; preprocessor call 363; pandoc HTML 396-398",
    "`config\\custom.tex` — `htmlsvg` env 199-200; whiteboard layout flags 91-135",
    "`config\\markdown-normalizer.lua` — `apply_page_layout` 3270-3288",
    "`config\\html-collapsible-boxes.lua` — `html_assets` 9/213; whiteboard HTML assembly 479-519",
]

# ---- 1. old-mode: template + latex_unv preamble is reused for SVG snippet compiles ----
html_case(
    "R5_unv_preamble_reused_in_svg",
    "§14.1 preamble reuse -> render_snippet_to_svg",
    META
    + "```latex_unv\n\\newcommand{\\wbrulemacroB}{R5MACROVALUEB}\n\\begin{document}\n\\end{document}\n```\n\n"
    + "# Reuse\n\n```latex\n\\begin{document}\n\\begin{tikzpicture}\n"
    + "\\node at (0,1) {\\wbrulemacroB};\n\\end{tikzpicture}\n\\end{document}\n```\n",
    "macro defined in latex_unv is available when a latex fence body is compiled to SVG",
    html_checks=[r"data:image/svg\+xml;base64,", r"wb-latex-svg"],
    html_not_checks=[r"failed to generate SVG", r"R5MACROVALUE"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    html_fn=lambda h, log, new: new >= 1,
    responsible=[R5_DOC] + R5_SRC,
    report_extras=[
        "Passing means the snippet compile used the document preamble (custom.tex + latex_unv), "
        "otherwise \\wbrulemacro would be undefined and no SVG would be produced.",
    ],
)

# ---- 2. old-mode: MD2PDF_LATEX_UNV_PREAMBLE_START/END stripped from the HTML intermediate ----
html_case(
    "R5_unv_block_stripped",
    "§14.1 MD2PDF_LATEX_UNV_PREAMBLE_START/END strip",
    META
    + "```latex_unv\n\\newcommand{\\wbstripmacroB}{STRIPVALB}\n\\begin{document}\n\\end{document}\n```\n\n"
    + "# Strip\n\n```latex\n\\begin{document}\n\\begin{tikzpicture}\n"
    + "\\node at (0,2) {\\wbstripmacroB};\n\\end{tikzpicture}\n\\end{document}\n```\n",
    "latex_unv preamble markers are removed before the LaTeX->HTML pass",
    html_checks=[r"data:image/svg\+xml;base64,"],
    html_not_checks=[r"MD2PDF_LATEX_UNV_PREAMBLE", r"wbstripmacroB"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    html_fn=lambda h, log, new: new >= 1,
    responsible=[R5_DOC] + R5_SRC,
    report_extras=[
        "The strip happens after document_preamble is captured (tex-to-html-preprocessor.lua 51-59 "
        "before line 711), so snippet compiles still see the unv macro while the HTML text does not.",
    ],
)

# ---- 3. old-mode: one SVG per latex fence (converted one by one, distinct hashes) ----
html_case(
    "R5_one_svg_per_fence",
    "§14.1 process_environments -> render_snippet_to_svg per htmlsvg",
    META
    + "```latex\n\\begin{document}\n\\begin{tikzpicture}\n"
    + "\\draw (0,0)--(3.24680,4.13579);\n\\end{tikzpicture}\n\\end{document}\n```\n\n"
    + "```latex\n\\begin{document}\n\\begin{tikzpicture}\n"
    + "\\draw (0,0)--(5.86420,6.97531);\n\\end{tikzpicture}\n\\end{document}\n```\n",
    "two latex fences -> two distinct cached SVGs, converted one by one",
    html_checks=[r"data:image/svg\+xml;base64,"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    html_fn=lambda h, log, new: (new == 2 and h.count("<img") == 2
                                 and h.count("data:image/svg+xml;base64,") == 2),
    responsible=[R5_DOC] + R5_SRC,
    report_extras=[
        "Distinct coordinates force distinct hashes, so exactly two new cache files prove "
        "per-fence conversion rather than one shared image.",
    ],
)

# ---- 4. old-mode: \\use before \\begin{document} is still accepted (new mode removes it) ----
html_case(
    "R5_old_std_latex_use_exception",
    "§11.2d render_latex strict gate -> html_svg_body -> §14.1 SVG",
    META
    + "```latex\n\\use{amsmath}\n\\begin{document}\n\\begin{tikzpicture}\n"
    + "\\draw (0,0)--(1.45678,2.56789);\n\\end{tikzpicture}\n\\end{document}\n```\n",
    "old mode accepts \\use before begin and still converts the body to SVG",
    html_checks=[r"data:image/svg\+xml;base64,"],
    log_not_checks=[r"universal permeables require latex_unv"],
    html_fn=lambda h, log, new: new >= 1,
    responsible=[R5_DOC] + R5_SRC,
    report_extras=[
        "This is the old-mode behaviour Rule 5 inherits. Under the hypothetical new mode "
        "(Rule 2 v2) the same \\use line would be a strict violation -> code listing, so no SVG.",
    ],
)

print("rule5_crosscheck done.")
