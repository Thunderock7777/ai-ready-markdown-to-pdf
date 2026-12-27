from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## WHITEBOARD_HTML EXTRA COVERAGE — PREPROCESSOR / GRAPH / FAILURE GAPS")

META = "```yaml\ntitle: Gap HTML\npage-layout: whiteboard_html\n%s\n```\n\n"
NO_NODE_PATH = r"C:\Windows\system32;C:\Windows;C:\Users\biswa\AppData\Local\Pandoc;C:\texlive\2026\bin\windows"
NO_TEXLUA_PATH = r"C:\Windows\system32;C:\Windows;C:\Users\biswa\AppData\Local\Pandoc;C:\Program Files\nodejs"

# ---- MathJax-incompatible environments beyond htmlsvg/TikZ ----
for tag, pkg, snippet in [
    ("NG2_chemfig_svg", "chemfig", r"\chemfig{A-B}"),
    ("NG2_circuitikz_svg", "circuitikz", r"\draw (0,0) to[R] (4.321,0);"),
    ("NG2_quantikz_svg", "quantikz", r"\begin{quantikz}\wire[0] \gate{1} \end{quantikz}"),
    ("NG2_forest_svg", "forest", r"\begin{forest}for tree={grow=south}[A[B][C]]\end{forest}"),
]:
    html_case(
        tag, "§14.1 target_envs/is_mathjax_incompatible -> render_snippet_to_svg",
        META % "" + "```latex_unv\n\\usepackage{" + pkg + "}\n\\begin{document}\n\\end{document}\n```\n\n# " + tag + "\n\n```htmlsvg\n" + snippet + "\n```\n",
        pkg + " snippet routed through XeLaTeX+dvisvgm instead of MathJax",
        html_checks=[r"wb-latex-svg", r"data:image/svg\+xml;base64,"],
        log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
        html_fn=lambda h, log, new: new >= 1,
        report_extras=["Document preamble is reused from generated .tex (includes latex_unv package hoist), so the incompatible environment compiles to SVG."],
    )

# ---- preprocessor structural fixes ----
html_case(
    "NG2_highlighting_unwrap", "§14.1 unwrap_highlighting_blocks / unescape_pandoc_highlighting",
    META % "" + "# Highlighting\n\n```python run=false\nHIGHLIGHT_MARKER = 1\n```\n",
    "Pandoc Highlighting/Shaded unwrapped into plain verbatim in final HTML",
    html_checks=[r"HIGHLIGHT_MARKER"],
    html_not_checks=[r"Highlighting", r"Shaded"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

html_case(
    "NG2_table_minipage_breaks", "§14.1 sanitize_table_minipage_breaks",
    META % "" + "# Table Breaks\n\n| A | B |\n|---|---|\n| line1<br>line2 | cellB |\n",
    "table cell with <br> survives LaTeX minipage handling into HTML",
    html_checks=[r"<table", r"line1", r"line2", r"cellB"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

html_case(
    "NG2_latex_unv_preamble_strip", "§14.1 MD2PDF_LATEX_UNV_PREAMBLE_START/END strip",
    META % "" + "```latex_unv\n\\usepackage{amssymb}\n\\newcommand{\\wbcustom}{CUSTOMVAL}\n\\begin{document}\nBody \\wbcustom.\n\\end{document}\n```\n",
    "latex_unv preamble markers stripped; body rendered in HTML",
    html_checks=[r"Body CUSTOMVAL"],
    html_not_checks=[r"MD2PDF_LATEX_UNV_PREAMBLE"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

# ---- graph build failure paths (no config edits; PATH manipulation only) ----
html_case(
    "NG2_node_absent_graph_failopen", "§14 H11 where node -> skip graph, continue HTML",
    META % "" + "# No Node\n\n## Two\n\nBody.\n",
    "node absent from PATH -> graph pass skipped; HTML still produced",
    html_checks=[r"No Node", r"floatingToolbar"],
    html_not_checks=[r'id="wbGraphData"', r'id="btnToggleGraph"'],
    env_extra={"PATH": NO_NODE_PATH},
    report_extras=["PATH keeps pandoc + texlive + Windows system dirs but excludes C:\\Program Files\\nodejs; compile.bat's 'where node' fails and the graph branch is skipped."],
)

html_case(
    "NG2_texlua_absent_fallback", "§14 H7 fallback copy TEX_OUTPUT -> HTML_TEX",
    META % "" + "# Fallback\n\nBody.\n",
    "texlua absent from PATH -> preprocessor skipped, copy fallback used, HTML still produced",
    html_checks=[r"Fallback", r"Body", r"floatingToolbar"],
    log_not_checks=[r"Preprocessed LaTeX written"],
    env_extra={"PATH": NO_TEXLUA_PATH},
    report_extras=["PATH keeps pandoc + node + Windows system dirs but excludes texlive bin; no incompatible snippets, so fallback copy is sufficient."],
)

# ---- cache reuse (explicit) ----
SVG_SNIPPET = "```htmlsvg\n\\begin{tikzpicture}\n\\draw (0,0)--(9.876,5.432);\n\\end{tikzpicture}\n```\n"
html_case(
    "NG3_svg_cache_first", "§14.1 MD2PDF_CACHE svg hash miss",
    META % "" + "# Cache One\n\n" + SVG_SNIPPET,
    "first compile of snippet creates a new cached SVG",
    html_checks=[r"wb-latex-svg"],
    html_fn=lambda h, log, new: new >= 1,
)
html_case(
    "NG3_svg_cache_second", "§14.1 MD2PDF_CACHE svg hash hit",
    META % "" + "# Cache Two\n\n" + SVG_SNIPPET,
    "identical snippet reuses cache: zero new SVG files",
    html_checks=[r"wb-latex-svg"],
    html_fn=lambda h, log, new: new == 0,
)

# ---- multi-input order ----
html_case(
    "NG3_multi_input_order", "§11.4 PANDOC_INPUTS order (HTML branch)",
    "# First Doc\n\nFIRST_MARKER.\n",
    "two .md inputs preserved in order; HTML named after first input",
    extra_inputs={"second.md": "# Second Doc\n\nSECOND_MARKER.\n"},
    html_checks=[r"First Doc", r"Second Doc", r"FIRST_MARKER", r"SECOND_MARKER"],
    html_fn=lambda h, log, new: 0 <= h.find("FIRST_MARKER") < h.find("SECOND_MARKER"),
)

# ---- final HTML failure exit code ----
html_case(
    "NG3_html_creation_failed", "§14 H21 HTML CREATION FAILED exit path",
    META % "" + "# Fail\n\nBody.\n",
    "output path occupied by a directory -> pandoc HTML5 write fails -> exit 1",
    dirs=["NG3_html_creation_failed.html"],
    expect_exit=1,
    expect_html=False,
    log_checks=[r"HTML CREATION FAILED"],
)

print("WBHTML HTML-gap tests done.")
