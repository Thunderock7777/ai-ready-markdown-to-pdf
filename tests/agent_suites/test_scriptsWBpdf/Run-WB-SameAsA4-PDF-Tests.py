from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WB-Tests.py").read_text(encoding="utf-8"))

append("## WHITEBOARD PDF — REMAINING STAGES VERIFIED SAME-AS-A4")

Y = lambda extra="": "```yaml\ntitle: Same Test\npage-layout: whiteboard\n" + extra + "\n```\n\n"

pdf_case(
    "WB_SA_markdown", "§11 + §13.3 normalizer/fences/custom.tex identical",
    Y() + "# WB Markdown\n\nParagraph with **bold**, *italic*, `code`, [link](https://example.com/?u=1), α + β ≤ γ.\n\n- bullet one\n- bullet two\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n$$x^2 + y^2 = z^2$$\n",
    "basic markdown; width unaffected; A4-equivalent rendering pipeline",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"WB Markdown", r"bullet one", r"bold", r"italic"],
)

pdf_case(
    "WB_SA_fenced_yaml_title", "§11.1a C2 + §11.1b S4 (same as A4)",
    "```yaml\ntitle: WB Fenced Title\nauthor: Agent\npage-layout: whiteboard\nheader-left: Custom Notes\nfontsize: 11pt\ntitle-rule: true\n```\n\n# Body\n\nFenced YAML under whiteboard.\n",
    "fenced YAML metadata; header-left has no visible header under pagestyle{empty} but title/author render",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"WB Fenced Title", r"Agent", r"Body", r"Fenced YAML under whiteboard"],
)

pdf_case(
    "WB_SA_latex_fence", "§11.2d L1-L6 + §13.3 (same as A4)",
    Y() + "```latex\n\\usepackage{amssymb}\n$x+1$\n\\begin{center}\nCentered LaTeX.\n\\end{center}\n```\n",
    "latex fence rendered not executed; imports hoisted; whiteboard geom unchanged",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"Centered LaTeX"],
)

pdf_case(
    "WB_SA_latex_unv_begin", "§11.2b latex_unv (same as A4; begin required)",
    Y() + "```latex_unv\n\\newcommand{\\wbfoo}{BAR}\n\\usepackage{amssymb}\n\\begin{document}\nBody \\wbfoo.\n\\end{document}\n```\n",
    "latex_unv with begin{document} separates preamble from body (safe form)",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"Body BAR"],
)

pdf_case(
    "WB_SA_htmlsvg", "§11.2d HS + custom.tex (same as A4)",
    Y() + "```htmlsvg\n\\begin{tikzpicture}\n\\draw (0,0)--(1,1);\n\\end{tikzpicture}\n```\n",
    "htmlsvg PDF-native passthrough under whiteboard",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"Same Test"],
    report_extras=["TikZ drawing produces no extractable text; assertion focuses on successful build + geometry."],
)

pdf_case(
    "WB_SA_html_placeholder", "§13.3/§13.4 is_whiteboard_html=false (not wbhtml)",
    Y() + "```{.html title=\"Interactive\"}\n<p>hi</p>\n```\n",
    "html fence -> A4-style [Interactive HTML] placeholder, not wbhtmlembed / browser tab",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"Interactive HTML", r"whiteboard_html"],
    pdf_not_checks=[r"<p>hi</p>"],
)

pdf_case(
    "WB_SA_run_false_unknown", "§11.2a Q1/Q2/Q3 (same as A4)",
    Y() + "```latex run=false\n\\textbf{raw}\n```\n\n```unknownlang\nplain text\n```\n\n```text\ntext hello\n```\n",
    "run=false; unknown language; text fence verbatim under whiteboard",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"raw", r"plain text", r"text hello"],
)

pdf_case(
    "WB_SA_marginbox_nested", "§11.5b marginbox LIFO (same as A4)",
    Y() + "```marginbox title=Outer\nOuter.\n\n```marginbox title=Inner\nInner.\n```\n```\n",
    "nested marginbox LIFO under whiteboard; extra XeLaTeX passes; depth 2 expands width to 12.5in=900pt",
    geom_fn=lambda w, h, p: abs(w - 900) < 1 and p == 1,
    pdf_checks=[r"Outer", r"Inner"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
    report_extras=["900pt page width is expected: calculate_whiteboard_width adds +1.5in per box nesting level, depth 2 -> 11+1.5=12.5in. Original 792pt assertion was a harness expectation error, not a source defect."],
)

pdf_case(
    "WB_SA_python_exec", "§11.2b/§11.2c python run_exec (same as A4)",
    Y() + "```python trusted=true show=true output=true\nprint(\"WB_PY_MARKER\")\n```\n",
    "executable python under whiteboard; trusted skips consent; OUTPUT shown",
    feed_yes=True,
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"WB_PY_MARKER", r"OUTPUT"],
)

pdf_case(
    "WB_SA_error_recovery", "§11.3 + §11.4 error-annotator (same as A4)",
    Y() + "```latex\n\\thiscommanddoesnotexist\nVisible body.\n```\n",
    "undefined command -> [!!!] recovery; whiteboard geometry intact",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and p == 1,
    pdf_checks=[r"\[!!!\]", r"Visible body"],
    log_checks=[r"XeLaTeX error recovery pass", r"LaTeX errors were mapped into the PDF"],
)

pdf_case(
    "WB_SA_invalid_layout_A4", "§11.0 + §13.4 invalid page-layout -> A4 (same as A4)",
    "```yaml\npage-layout: bogus\n```\n\n# A4 Body\n\nInvalid layout stays A4.\n",
    "unsupported page-layout warns and falls back to A4 geometry (595x842pt)",
    geom_fn=lambda w, h, p: 590 < w < 600 and 835 < h < 850 and p == 1,
    pdf_checks=[r"A4 Body", r"Invalid layout stays A4"],
    log_checks=[r"unsupported page-layout 'bogus'; using A4"],
)

print("WB same-as-A4 verification tests done.")
