from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## LATEX / LATEX_UNV FENCE LOOPHOLE TESTS (A4 PDF ONLY)")

# ---- scaffold bypass attempts on `latex` ----
pdf_case("LF_global_def_scaffold", "§11.2a Q5/Q6 + §11.4 error-annotator", """```latex
\\global\\def\\maketitle{HACK}
Visible body.
```
""", "has_scaffolding_redefinition misses \\global prefix; strip removes \\def but leaves \\global -> body error/[!!!]", pdf_checks=[r"\[!!!\]", "Visible body"], log_checks=[r"XeLaTeX error recovery pass"])

pdf_case("LF_protected_def_scaffold", "§11.2a Q5/Q6", """```latex
\\protected\\def\\maketitle{HACK}
Visible body.
```
""", "prefix \\protected not handled by scaffolding check; strip leaves \\protected -> error/[!!!]")

pdf_case("LF_xdef_scaffold", "§11.2a Q5", """```latex
\\xdef\\maketitle{HACK}
Visible body.
```
""", "strip handles xdef; scaffolding check does not -> command silently ignored, PDF still valid", pdf_checks=["Visible body"], pdf_not_checks=["HACK"], log_checks=[r"ignored template-protected commands in latex block"])

pdf_case("LF_expandafter_csname_scaffold", "§11.2a Q5/Q6", """```latex
\\expandafter\\def\\csname maketitle\\endcsname{HACK}
Visible body.
```
""", "dynamic csname redefinition bypasses scaffolding check and strip -> may override template \\maketitle")

pdf_case("LF_lowercase_scaffold", "§11.2a Q5/Q6", """```latex
\\lowercase{\\def\\maketitle{HACK}}
Visible body.
```
""", "definition nested in \\lowercase bypasses scaffolding check and strip")

# ---- legitimate user definitions in `latex` ----
pdf_case("LF_user_newcommand", "§11.2d L5/L6", """```latex
\\newcommand{\\mycmd}[1]{User macro: #1}
\\mycmd{works}.
```
""", "non-protected \\newcommand must survive strip and execute")

pdf_case("LF_user_def_edef_let", "§11.2d L5/L6", """```latex
\\def\\myA{A}
\\edef\\myB{B}
\\let\\myC\\myA
\\myA \\myB \\myC
```
""", "non-protected def/edef/let must survive")

pdf_case("LF_maketitle_direct_removed", "§11.2a Q5", """```latex
\\maketitle
\\tableofcontents
\\title{X}
\\author{Y}
\\date{Z}
Visible body.
```
""", "protected title/TOC commands stripped from latex fence")

pdf_case("LF_begin_document_in_comment", "§11.2d L3", """```latex
% \\begin{document}
$x+1$
\\end{document}
```
""", "commented \\begin{document} is still found by plain find; may expose nested-document bug")

pdf_case("LF_strict_violation", "§11.2d L3/L4", """```latex
\\makeatletter
\\newcommand{\\foo}{bar}
\\begin{document}
$x+1$
\\end{document}
```
""", "non-import preamble before begin -> strict listing with warning", pdf_checks=[r"\\makeatletter", r"\\newcommand\{\\foo\}", r"\\begin\{document\}"], log_checks=[r"universal permeables require latex_unv"])

pdf_case("LF_usepackage_before_begin", "§11.2d L4", """```latex
\\usepackage{amsmath}
\\usepackage{tabularx}
\\begin{document}
$x+1$
\\end{document}
```
""", "amsmath managed filtered; tabularx hoisted")

pdf_case("LF_usetikzlibrary_before_begin", "§11.2d L4", """```latex
\\usetikzlibrary{arrows.meta}
\\begin{document}
\\begin{tikzpicture}\\draw[->] (0,0)--(1,0);\\end{tikzpicture}
\\end{document}
```
""", "\\usetikzlibrary is treated as import and hoisted")

pdf_case("LF_no_begin_usepackage", "§11.2d L5", """```latex
\\usepackage{tabularx}
$x+1$
```
""", "no begin: import hoisted, body rendered")

pdf_case("LF_nested_htmlsvg_in_latex", "§11.2d L6 + htmlsvg", """```latex
\\begin{htmlsvg}
nested htmlsvg content
\\end{htmlsvg}
```
""", "render_latex wraps body in htmlsvg; nested htmlsvg may expose nesting bug")

pdf_case("LF_unicode_math_body", "§11.2d L6 normalize_math_unicode", """```latex
α + β ≤ γ, x², ∞
```
""", "Unicode math normalized in latex fence body")

pdf_case("LF_show_true", "§11.2d L1", """```latex show=true
$x+1$
```
""", "show=true emits source before rendered body")

# ---- latex_unv loopholes ----
pdf_case("LF_unv_begin_document", "§11.2d LU", """```latex_unv
\\documentclass{article}
\\usepackage{amsmath}
\\newcommand{\\foo}{bar}
\\begin{document}
\\foo $x+1$
\\end{document}
```
""", "documentclass stripped; managed package filtered; user macro kept in preamble")

pdf_case("LF_unv_duplicate_defs", "§11.2d LU TEMPLATE_REGISTRY", """```latex_unv
\\newtheorem{theorem}{Theorem}
\\newcommand{\\maketitle}{HACK}
\\DeclareDocumentEnvironment{marginbox}{}{}{}
\\begin{document}
Body.
\\end{document}
```
""", "template duplicate definitions ignored; body still renders", pdf_checks=["Body"], pdf_not_checks=["HACK"], log_checks=[r"ignored preamble definitions already provided by custom\.tex"])

pdf_case("LF_unv_unmanaged_package", "§11.2d LU filter_template_package_imports_in_place", """```latex_unv
\\usepackage{tabularx}
\\begin{document}
Body.
\\end{document}
```
""", "unmanaged package retained in latex_unv preamble in original order")

pdf_case("LF_unv_no_begin", "§11.2d LU", """```latex_unv
\\newcommand{\\barcmd}{BAR}
\\usepackage{amsmath}
Body \\barcmd.
```
""", "no begin: whole content is universal preamble? may render oddly, loophole candidate")

pdf_case("LF_unv_comment_begin_document", "§11.2d LU", """```latex_unv
% \\begin{document}
Preamble body.
```
""", "commented begin found; pre_content is comment-only, body includes real begin text")

pdf_case("LF_unv_show_true_twice", "§11.2d LU + show=true", """```latex_unv show=true
\\newcommand{\\foo}{bar}
\\begin{document}
Body \\foo.
\\end{document}
```

```latex_unv show=true
\\newcommand{\\second}{bad}
\\begin{document}
Second.
\\end{document}
```
""", "second latex_unv must be listing; show=true source for first and second", pdf_checks=["Body bar", r"\\newcommand\{\\second\}"], log_checks=[r"only one latex_unv block is allowed"])

# ---- source-grounded expansion: more scaffold variants + generated-TeX markers ----
filter_case("LF_filter_unv_preamble_markers", "§11.2d LU", """```latex_unv
\\newcommand{\\foo}{bar}
\\begin{document}
Body \\foo.
\\end{document}
```""", "latex_unv preamble wrapped with MD2PDF_LATEX_UNV_PREAMBLE_START/END", checks=[r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"MD2PDF_LATEX_UNV_PREAMBLE_END", "Body"])

filter_case("LF_filter_strip_protected", "§11.2a Q5", """```latex
\\maketitle
\\tableofcontents
\\title{X}
\\author{Y}
\\date{Z}
Body.
```""", "strip_template_protected_commands removes all protected metadata commands", checks=["Body"], not_checks=[r"\\tableofcontents", r"\\title\{X\}", r"\\author\{Y\}"])

pdf_case("LF_gdef_scaffold_stripped", "§11.2a Q5", """```latex
\\gdef\\maketitle{HACK}
Visible body.
```
""", "gdef target stripped by strip_template_protected_commands", pdf_checks=["Visible body"], pdf_not_checks=["HACK"], log_checks=[r"ignored template-protected commands"])
pdf_case("LF_let_scaffold_stripped", "§11.2a Q5", """```latex
\\let\\maketitle\\relax
Visible body.
```
""", "let target stripped", pdf_checks=["Visible body"], log_checks=[r"ignored template-protected commands"])
pdf_case("LF_newdocumentcommand_scaffold", "§11.2a Q5/Q6", """```latex
\\NewDocumentCommand{\\maketitle}{}{HACK}
Visible body.
```
""", "xparse target stripped; check listing-vs-strip behavior", pdf_checks=["Visible body"], log_checks=[r"ignored template-protected commands"])
pdf_case("LF_documentclass_no_begin", "§11.2d L3", """```latex
\\documentclass{article}
$x+1$
```
""", "documentclass without begin -> listing", pdf_checks=[r"\\documentclass\{article\}"], log_checks=[r"documentclass without \\begin\{document\}"])

print("latex fence loophole PDF tests done.")
