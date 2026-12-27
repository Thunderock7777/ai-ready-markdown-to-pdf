from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## LATEX DOLLAR-SIGN / COMPLEX-MACRO / UNIVERSAL-PERMEABLE TESTS (A4 PDF ONLY)")

# ---- dollar signs inside latex fence ----
pdf_case("LM_dollar_inline", "§11.2d latex body", """```latex
Inline math $x^2 + y^2 = z^2$ and display $$E = mc^2$$.
```
""", "inline/display dollar math in latex fence body", pdf_checks=["x 2 + y 2 = z 2|z^2", "E = mc 2|E = mc^2"])
pdf_case("LM_dollar_escaped_currency", "§11.1a fix_math_line / raw latex", """```latex
Price is \\$5.00. Also $5 and $7 are currency.
```
""", "escaped dollar and currency pair inside latex fence")
pdf_case("LM_dollar_spaced", "§11.1a fix_math_line", """```latex
Spaced math $ x + 1 $ should be trimmed? raw latex fence keeps text.
```
""", "spaced dollar pair in latex fence")
pdf_case("LM_dollar_md_inline", "§11.1a fix_math_line Markdown", "Inline $x+y$ and spaced $ x + 1 $ and currency $5 and $7.\n\nEscaped \\$5.00.\n", "Markdown dollar handling outside fences")
pdf_case("LM_dollar_md_display", "§11.1a fix_math_line Markdown", "$$a^2+b^2=c^2$$\n\nMulti-line:\n$x =\ny + z$\n", "Markdown display/multiline dollar math")
pdf_case("LM_dollar_code_span", "§11.1a mask_inline_code", "Code span `$x + y$` must stay literal.\n\nReal math $a+b$.\n", "code-span dollars protected")
pdf_case("LM_dollar_table", "§11.1a fix_math_line table", "| A | B |\n|---|---|\n| $a|b$ | $x$ |\n", "table-cell dollar with pipe")

# ---- complex macros in latex fence ----
pdf_case("LM_complex_math_macros", "§11.2d normalize_math_unicode / custom.tex", """```latex
$\\mathbf{x} + \\boldsymbol{\\alpha} + \\text{if } x>0$
$\\ce{H2O}$ $\\qty{1.5}{\\meter}$ $\\Bra{\\psi}\\Ket{\\phi}$
$\\abs{x}$ $\\norm{v}$ $\\dv{f}{x}$ $\\pdv{f}{x}$
$\\cancel{x+1}$ $\\mathbb{R}$ $\\mathscr{F}$
```
""", "complex math macros provided by custom.tex", pdf_checks=[r"\\mathbf\{x\}", r"\\boldsymbol\{alpha\}|α", "H2O|H 2 O", "R"] , report_extras=["PDF text extraction is approximate for math; checks are intentionally permissive."])
pdf_case("LM_unicode_math_body", "§11.2d normalize_math_unicode", """```latex
α β γ ≤ ≥ ∞ ∇ ∂ ∈ ℝ ℂ ℕ ℤ x² y₁ x^2²
```
""", "Unicode math and stacked scripts in latex fence")
pdf_case("LM_newcommand_complex", "§11.2d L5 / user macros", """```latex
\\newcommand{\\vect}[1]{\\mathbf{#1}}
\\newcommand{\\piece}[2]{\\frac{#1}{#2}}
$\\vect{a} + \\piece{1}{2}$
```
""", "user macros with arguments in latex fence")
pdf_case("LM_def_optional_like", "§11.2d L5 / \\def params", """```latex
\\def\\f#1{#1^2}
\\gdef\\g#1#2{#1+#2}
\\edef\\h{\\f{3}}
$\\f{2}$ $\\g{1}{2}$ $\\h$
```
""", "def/gdef/edef with parameters")
pdf_case("LM_xparse_newdocumentcommand", "§11.2d / xparse", """```latex
\\NewDocumentCommand{\\myop}{m O{2}}{\\mathbf{#1}^{#2}}
$\\myop{x}$ $\\myop{y}[3]$
```
""", "xparse NewDocumentCommand with optional argument")

# ---- universal permeables (latex_unv) ----
pdf_case("LM_unv_preamble_macros", "§11.2d LU universal permeable", """```latex_unv
\\newtheorem{mytheorem}{My Theorem}
\\newenvironment{myquote}{\\begin{quote}}{\\end{quote}}
\\DeclareMathOperator*{\\argmax}{arg\\,max}
\\newlength{\\mylen}
\\newcounter{mycounter}
\\newif\\ifmyflag
\\myflagtrue
\\begin{document}
\\begin{mytheorem}Statement.\\end{mytheorem}
\\begin{myquote}Quoted body.\\end{myquote}
$\\argmax_x f(x)$
\\end{document}
```
""", "unv preamble: newtheorem/newenvironment/DeclareMathOperator/length/counter/newif", pdf_checks=["My Theorem", "Statement", "Quoted body", "arg max|argmax"])
pdf_case("LM_unv_dollar_macro", "§11.2d LU dollar in preamble", """```latex_unv
\\newcommand{\\price}{\\$5.00}
\\newcommand{\\formula}{$x^2+y^2$}
\\begin{document}
Price \\price. Formula \\formula.
\\end{document}
```
""", "dollar signs inside universal preamble macros")
pdf_case("LM_unv_complex_defs", "§11.2d LU complex defs", r"""```latex_unv
\\def\\mydf#1{\\mathbf{#1}}
\\gdef\\mygf#1{\\mathit{#1}}
\\edef\\myef{\\mydf{a}}
\\let\\myle\\mygf
\\global\\def\\myglobal{GLOBAL}
\\expandafter\\def\\csname mycs\endcsname{CSNAME}
\\begin{document}
$\\mydf{x}$ $\\mygf{y}$ $\\myef$ $\\myle{z}$ \\myglobal \\mycs
\\end{document}
```
""", "unv preamble complex def/global/csname bypasses")
pdf_case("LM_unv_packages_and_defs", "§11.2d LU managed/unmanaged packages", """```latex_unv
\\usepackage{amsmath}
\\usepackage{tabularx}
\\usetikzlibrary{arrows.meta}
\\newcommand{\\tabcmd}{\\begin{tabularx}{0.5\\linewidth}{|X|}\\hline cell \\\\ \\hline\\end{tabularx}}
\\begin{document}
\\tabcmd
\\begin{tikzpicture}\\draw[->] (0,0)--(1,0);\\end{tikzpicture}
\\end{document}
```
""", "managed package filtered; unmanaged package/library hoisted; macro uses both")
pdf_case("LM_unv_newunicodechar", "§11.2d LU TEMPLATE_REGISTRY unicode", """```latex_unv
\\newunicodechar{☀}{\\ensuremath{\\sun}}
\\begin{document}
Symbol ☀ in body.
\\end{document}
```
""", "non-duplicate newunicodechar in universal preamble")
pdf_case("LM_unv_duplicate_newunicodechar", "§11.2d LU TEMPLATE_REGISTRY unicode", """```latex_unv
\\newunicodechar{≤}{\\ensuremath{\\leq}}
\\begin{document}
Body ≤ still works from template mapping.
\\end{document}
```
""", "duplicate unicode definition ignored with warning", pdf_checks=["Body"], log_checks=[r"ignored preamble definitions already provided by custom\.tex"])

# ---- interactions / strict mode ----
pdf_case("LM_latex_unv_comparison", "§11.2d strict vs universal", """```latex
\\newcommand{\\localcmd}{LOCAL}
\\begin{document}
$\\localcmd$
\\end{document}
```

```latex_unv
\\newcommand{\\globalcmd}{GLOBAL}
\\begin{document}
$\\globalcmd$
\\end{document}
```
""", "latex non-import preamble -> listing; latex_unv preamble -> applied", pdf_checks=[r"\\newcommand\{\\localcmd\}", "Body bar"], log_checks=[r"universal permeables require latex_unv", r"only one latex_unv block is allowed|MD2PDF_LATEX_UNV"])
pdf_case("LM_begin_document_with_dollar_preamble_comment", "§11.2d strict comments", """```latex
% pre math $x$
\\usepackage{amsmath}
\\begin{document}
$x+1$
\\end{document}
```
""", "commented dollar in strict pre-begin removed; import allowed")

# ---- source-grounded expansion ----
pdf_case("LM_dollar_display_multiline", "§11.1a fix_math_line / multiline-math", "First $$a =\nb + c$$ then $x = \ny + z$.\n", "multiline display/inline dollar math in Markdown", pdf_checks=["a", "b", "c", "x", "y", "z"])
pdf_case("LM_dollar_table_strong_math", "§11.1b B2 strong_math in table", "| Cell | Value |\n|---|---|\n| **$x+y$** | $\\alpha$ |\n", "strong math in table cell", pdf_checks=["x", "y", "alpha|α"])
pdf_case("LM_newtheorem_star", "§11.1a C4 newtheorem*", "\\newtheorem*{mythm*}{My Theorem}\n\n\\begin{mythm*}\nStar theorem.\n\\end{mythm*}", "newtheorem* collection", pdf_checks=["mythm|My Theorem", "Star theorem"])
pdf_case("LM_unv_optional_commands", "§11.2d LU optional args", """```latex_unv
\\newcommand{\\opt}[2][D]{#1-#2}
\\begin{document}
\\opt{X} \\opt[Z]{Y}
\\end{document}
```
""", "universal preamble macro with optional argument", pdf_checks=["D-X", "Z-Y"])
pdf_case("LM_unv_newenvironment_nested", "§11.2d LU nested environments", """```latex_unv
\\newenvironment{outer}{\\begin{quote}}{\\end{quote}}
\\newenvironment{inner}{\\textit{}}{\\end}
\\begin{document}
\\begin{outer}Out \\begin{inner}In\\end{inner}\\end{outer}
\\end{document}
```
""", "nested newenvironment in universal preamble", pdf_checks=["Out", "In"])

print("latex macro/dollar/unv tests done.")
