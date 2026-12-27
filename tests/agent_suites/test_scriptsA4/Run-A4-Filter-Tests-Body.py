from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

a4body = "# A4 body\n\nHello."
PIC_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)

# ===================== §11.0 A4 gating =====================
filter_case("a4_absent", "§11.0 A4-ABSENT / S3", a4body, "page-layout absent -> nothing; A4",
    checks=[r"\\documentclass\[a4paper,12pt\]\{article\}", r"\\usepackage\[a4paper,margin=2\.5cm\]\{geometry\}", r"\\pagestyle\{fancy\}"],
    not_checks=[r"(?m)^(?!%).*presentation_layout", r"(?m)^(?!%).*whiteboard_layout", r"(?m)^(?!%).*whiteboard_html", r"(?m)^(?!%).*WHITEBOARD_", r"(?m)^(?!%).*HTML_"],
    report_extras=["compile.bat checks only these markers in generated .tex; template comments containing them are intentionally ignored here."])

filter_case("a4_invalid", "§11.0 A4-INVALID / S3", "```yaml\npage-layout: not-a-layout\n```\n\n" + a4body, "invalid page-layout -> warn + A4",
    checks=[r"\\documentclass\[a4paper,12pt\]\{article\}", r"a4paper,margin=2\.5cm"],
    not_checks=[r"(?m)^(?!%).*presentation_layout", r"(?m)^(?!%).*whiteboard_layout", r"(?m)^(?!%).*whiteboard_html"],
    log_checks=[r"unsupported page-layout 'not-a-layout'; using A4"])

filter_case("a4_fontsize", "§11.0 A4-DIMENSIONS / S3", "```yaml\nfontsize: 10pt\n```\n\n" + a4body, "fontsize meta", checks=["10pt", "a4paper"])
filter_case("a4_header_left", "§11.4 custom.tex / S5", "```yaml\nheader-left: My Notes\n```\n\n" + a4body, "header-left", checks=["My Notes"])
filter_case("a4_title_rule_default", "§11.1b S4 apply_title_rule", "```yaml\ntitle: Test Title\n```\n\n" + a4body, "title-rule default true", checks=["title_rule", "Test Title", r"\\maketitle"])
filter_case("a4_title_rule_false", "§11.1b S4 apply_title_rule", "```yaml\ntitle: Test Title\ntitle-rule: false\n```\n\n" + a4body, "title-rule false -> no \\hrule", checks=["Test Title", r"\\maketitle"], not_checks=[r"\\hrule"])
filter_case("a4_title_rule_invalid", "§11.1b S4 apply_title_rule", "```yaml\ntitle-rule: nope\n```\n\n" + a4body, "title-rule invalid -> true + warn", checks=[r"\\hrule"], log_checks=[r"title-rule must be a YAML boolean; using true"])

# ===================== §11.1a C1/C2 metadata =====================
filter_case("c1_crlf_bom", "§11.1a C1", "\ufeff# Heading\r\n\r\nParagraph\rwith CR.\r\n" + a4body, "strip BOM; CRLF/CR->LF", checks=["Heading", "Paragraph"])
filter_case("c2_classic_yaml_not_recognized", "§11.1a C2", "---\ntitle: Classic Title\n---\n\n# Body\n\nClassic YAML.", "classic --- NOT recognized", checks=["title: Classic Title", "Classic YAML"], not_checks=[r"Classic Title\s*\\maketitle"])
filter_case("c2_fenced_yaml", "§11.1a C2", "```yaml\ntitle: Fenced Title\nauthor: Agent\n```\n\n# Body\n\nFenced YAML.", "fenced yaml metadata recognized", checks=["Fenced Title", "Agent", "Fenced YAML"])
filter_case("c2_fenced_dotyaml", "§11.1a C2", "```.yaml\ntitle: Dot YAML\n```\n\nBody.", "fenced .yaml recognized", checks=["Dot YAML"])
filter_case("c2_tilde_yaml", "§11.1a C2", "~~~yaml\ntitle: Tilde YAML\n~~~\n\nBody.", "~~~yaml recognized", checks=["Tilde YAML"])
filter_case("c2_run_false_verbatim", "§11.1a C2 / Q1", "```python run=false\nprint('hello')\n```", "run=false verbatim; not executed", checks=["print", "hello", r"\\StringTok|\\FunctionTok"], not_checks=["OUTPUT:"])

# ===================== SCRUB_RULES one by one =====================
filter_case("scrub_invisible_chars", "§11.1a C7 SCRUB invisible-chars", "A\u200bB\u200cC\u200dD\u2060E\ufeffF", "invisible chars removed", checks=["ABCDEF"], not_checks=["200B", "Zero Width"])
filter_case("scrub_space_lookalikes_listed", "§11.1a C7 SCRUB space-lookalikes", "A\u00a0B\u202fC\u2009D\u2007E\u2002F\u2003G", "only REGISTRY.SPACE_CODEPOINTS normalized", checks=[r"A B C D E F G"])
filter_case("scrub_space_lookalikes_unlisted", "§11.1a C7 SCRUB space-lookalikes", "A\u2000B\u3000C", "unlisted U+2000/U+3000 may survive", checks=["A", "B", "C"], report_extras=["Source REGISTRY.SPACE_CODEPOINTS lists U+00A0,U+202F,U+2009,U+2007,U+2002,U+2003 only."])
filter_case("scrub_citations", "§11.1a C7 SCRUB citations", "Text [cite_start] [cite: 3] [source: 1] [source 2] [ChatGPT citation] end.", "strip_citations", checks=["Text", "end"], not_checks=["cite_start", "cite: 3", "source: 1"])
filter_case("scrub_emoji", "§11.1a C7 SCRUB emoji", "Before 😀 🔥 🎉 after.", "strip_emoji", checks=["Before", "after"], not_checks=["😀", "🔥", "🎉"])
filter_case("scrub_utm", "§11.1a C7 SCRUB utm-tracking", "[link](https://example.com/?utm_source=x&utm_medium=y&id=1) and https://example.com/?utm_source=x.", "strip UTM tracking", checks=["id=1", "https://example.com"], not_checks=["utm_source", "utm_medium"])
filter_case("scrub_json_escaped_math", "§11.1a C7 SCRUB json-escaped-math", r"\\(x+y\\) and \\[a+b\\]", "double-backslash JSON math converted", checks=[r"\\\(x\+y\\\)|x\+y", r"\\\[a\+b\\\]|a\+b"], report_extras=["Source rule_json_escaped_math converts `\\\\(...\\\\)`/`\\\\[...\\\\]` to single-backslash math; single-backslash input is already valid Pandoc math."])
filter_case("scrub_json_escaped_math_single", "§11.1a C7 SCRUB json-escaped-math", r"\(x+y\) and \[a+b\]", "single-backslash math already valid", checks=[r"\(x\+y\)|x\+y", r"\[a\+b\]|a\+b"])
filter_case("scrub_html_leftovers_sub_sup_br", "§11.1a C7 SCRUB html-leftovers", "H<sub>2</sub>O x<sup>2</sup> line1<br>line2", "<sub>/<sup>/<br> converted", checks=[r"\\textsubscript\{2\}", r"\\textsuperscript\{2\}", "line1", "line2"], not_checks=["<sub>", "<sup>", "<br>"])
filter_case("scrub_latex_ties", "§11.1a C7 SCRUB latex-ties", r"Eq.~\eqref{eq1} and Fig.~\ref{fig1} and ~\cite{key}.", "LaTeX ties ~ before refs/cites", checks=[r"eqref\{eq1\}", r"ref\{fig1\}", r"cite\{key\}"])
filter_case("scrub_starred_commands", "§11.1a C7 SCRUB starred-commands", r"\ref*{fig1} \cite*{key} \foo*{bar}", "protect starred LaTeX macros from emphasis", checks=[r"ref\*\{fig1\}|ref\\\*\{fig1\}", r"cite\*\{key\}|cite\\\*\{key\}"])
filter_case("mask_literals_inside_code", "§11.1a C6 mask_literals / mask_inline_code", "```latex run=false\n\\maketitle [@key] 😀 ~ x*\n```", "fenced code never altered by scrub", checks=["maketitle", r"\[@key\]", "😀", r"x\*"], report_extras=["Pandoc LaTeX writer escapes code-listing backslashes/tildes; scrub source protects the raw text before Pandoc rendering."])

# ===================== TEXT_PASSES =====================
filter_case("tp_unwrap_document", "§11.1a TEXT_PASSES unwrap-document", "```latex\n\\documentclass{article}\n\\begin{document}\nHello inside.\n\\end{document}\n```", "unwrap-document", checks=["Hello inside"])
filter_case("tp_drop_maketitle", "§11.1a TEXT_PASSES drop-maketitle", "\\maketitle\n\nBody.", "raw body \\maketitle removed; custom.tex still emits its own", checks=["Body", r"\\maketitle"], report_extras=["Check only that the raw body command is not duplicated; custom.tex adds `\\maketitle` from title_rule."])
filter_case("tp_space_tables", "§11.1a TEXT_PASSES space-tables / B1", "A\n| a | b |\n|---|---|\n| 1 | 2 |\nB", "space-tables; table_fix", checks=[r"\\begin\{tabular|tabularx|longtable", "a", "1", "B"])
filter_case("tp_multiline_math", "§11.1a TEXT_PASSES multiline-math", "$x = \ny + z$", "multiline math", checks=["x", "y", "z"])
filter_case("tp_wrap_math_envs", "§11.1a TEXT_PASSES wrap-math-envs", "\\begin{align}\nx &= 1\\\ny &= 2\n\\end{align}", "wrap math envs", checks=["x", "1", "y", "2"])
filter_case("tp_hoist_commands", "§11.1a TEXT_PASSES hoist-commands", "\\usepackage{amssymb}\n\nBody with \\mathbb{R}.", "hoist preamble commands", checks=["Body with", "amssymb"])
filter_case("tp_markdown_in_lists", "§11.1a TEXT_PASSES markdown-in-lists", "- item **bold** `code`", "markdown in lists", checks=[r"\\item", "bold", "code"])
filter_case("tp_environments_to_divs", "§11.1a TEXT_PASSES environments-to-divs", "\\begin{warning}\nWarn body\n\\end{warning}", "environments-to-divs; div_fix", checks=["Warn body", "warning"])

# ===================== Stage B =====================
filter_case("b1_table_fix", "§11.1b B1 table_fix", "| A | B |\n|---|---|\n| 1<br>2 | 3 |", "table_fix line breaks", checks=["A", "1", "2", "3"])
filter_case("b2_strong_math", "§11.1b B2 bold_inline_math_in_strong", "**$x+y$**", "Strong math", checks=[r"\\mathbf\{x", r"\\boldsymbol\{"] )
filter_case("b3_math_pipeline", "§11.1b B3 math_pipeline", "α + β ≤ γ, x^2, x_i, \\textrm{text}.", "Unicode math; repair; super/subscripts", checks=["alpha|\\\\alpha|α", "beta|\\\\beta|β", "leq|≤", "x", "2"])
filter_case("b3_image_fix", "§11.1b B3 image_fix", '![alt text](pic.png "Title")', "image_fix with existing local PNG", checks=[r"\\includegraphics", "pic.png"], assets={"pic.png": PIC_BYTES})
filter_case("b3_image_fix_missing", "§11.1b B3 image_fix", "![alt](missing_zz.png)\n\nBody.", "missing image dropped with warning", checks=["Body"], not_checks=[r"\\includegraphics"], log_checks=[r"dropped image \(file not found next to the input\)"])
filter_case("b3_link_fix", "§11.1b B3 link_fix", "[site](https://example.com/?utm_source=x)", "link_fix", checks=["example.com", "href"])
filter_case("b3_raw_html_fix", "§11.1b B3 raw_html_fix", "A<br>B <sub>x</sub> <sup>y</sup>", "raw HTML fix", checks=["A", "B", "x", "y"], not_checks=["<br>", "<sub>", "<sup>"])
filter_case("b3_str_fix", "§11.1b B3 str_fix", 'Smart "quotes" and -- dashes...', "str_fix", checks=["Smart", "quotes", "dashes"])
filter_case("b3_note_code_super", "§11.1b B3 note_code_super", "`x^2` and `a_b`.", "note_code_super", checks=["x", "a"])
filter_case("b4_figure_fix", "§11.1b B4 figure_fix", "![alt](pic.png)", "figure_fix with existing image", checks=[r"\\includegraphics", "pic.png"], assets={"pic.png": PIC_BYTES})
filter_case("b4_figure_empty_dropped", "§11.1b B4 figure_fix", "![empty](missing_zz.png)\n\nAfter.", "empty figure dropped", checks=["After"], not_checks=[r"\\includegraphics"], log_checks=[r"dropped image"])
filter_case("b4_div_fix", "§11.1b B4 div_fix", "::: warning\nWarn body\n:::", "div_fix warning", checks=["warning", "Warn body"])
filter_case("s1_code_superscripts", "§11.1b S1 code-superscripts", "`x^2` `a_b`", "newunicodechar code super", checks=["x", "2", "a", "b"])
filter_case("s5_header_includes", "§11.1b S5 inject_header_includes", "```yaml\nheader-includes: |\n  \\newcommand{\\foo}{bar}\n```\n\nBody `\\foo`.", "header-includes merge; hoisted", checks=[r"newcommand.*foo", "bar", "foo"])

# ===================== citeproc =====================
cite_dir = ROOT / "citeproc_src"
cite_dir.mkdir(parents=True, exist_ok=True)
write_utf8(cite_dir / "refs.bib", "@book{key, title={A Title}, author={Doe, Jane}, year={2020}}\n")
bib_path = (cite_dir / "refs.bib").as_posix()
filter_case("ncite_citeproc", "§11.1 NCITE/NPROC citeproc", '```yaml\nbibliography: "' + bib_path + '"\n```\n\nAs shown [@key].', "doc.meta.bibliography -> pandoc.utils.citeproc", checks=["Doe|key|A Title", "References|reference"])

# ===================== N2 input kinds =====================
filter_case("n2_txt_cleanable", "§11.1 N2/NREAD cleanable txt", "CONFIG \n😀 emoji removed.", "txt cleanable", checks=["CONFIG", "emoji removed"], not_checks=["😀"], input_name="input.txt")
filter_case("n2_noncleanable_extension_fallback", "§11.1 N2 NFB2 ext not md/txt/markdown", "Not cleanable `x`.", "fallback original parse", checks=["Not cleanable"], input_name="input.foo")

# ===================== code-fence-runner basic =====================
filter_case("q1_run_false", "§11.2a Q1/QN run=false", "```latex run=false\n\\textbf{raw}\n```", "run=false returns nil original listing", checks=["Highlighting", "textbackslash", "raw"], not_checks=["OUTPUT:"])
filter_case("q2_unknown", "§11.2a Q2/Q3/QN2 unknown", "```unknownlang\nhello\n```", "unknown class -> nil verbatim", checks=["Highlighting", "hello"], not_checks=["OUTPUT:"])
filter_case("q2_text", "§11.2a Q3 text", "```text\nhello\n```", "text -> nil verbatim", checks=["hello"], not_checks=["OUTPUT:"])
filter_case("q2_noclass", "§11.2a Q2 no class", "```\nhello\n```", "no class -> nil verbatim", checks=["hello"], not_checks=["OUTPUT:"])

# ===================== LANGS rendered (not executed) =====================
filter_case("lang_latex", "§11.2b LANGS latex / §11.2d L1-L6", "```latex\n$x+1$\n\\usepackage{amssymb}\n```", "latex rendered not executed", checks=[r"x\+1", "amssymb"])
filter_case("lang_tex_alias", "§11.2b latex alias tex", "```tex\nx+1\n```", "tex alias", checks=[r"x\+1"])
filter_case("lang_latex_unv", "§11.2b LANGS latex_unv / §11.2d LU", "```latex_unv\n\\newcommand{\\foo}{bar}\n\\usepackage{amssymb}\nBody \\foo.\n```", "latex_unv permeable preamble; header-includes", checks=[r"newcommand.*foo", "amssymb", "bar", "Body"])
filter_case("lang_tex_unv_alias", "§11.2b latex_unv alias tex_unv", "```tex_unv\nx+1\n```", "tex_unv alias", checks=[r"x\+1"])
filter_case("lang_htmlsvg", "§11.2b LANGS htmlsvg / §11.2d HS", "```htmlsvg\n\\begin{tikzpicture}\\draw (0,0)--(1,1);\\end{tikzpicture}\n```", "htmlsvg PDF-native passthrough", checks=[r"\\begin\{htmlsvg\}", r"\\end\{htmlsvg\}", "tikzpicture", "draw"])
filter_case("lang_svg_alias", "§11.2b htmlsvg alias svg", "```svg\n<svg viewBox='0 0 1 1'></svg>\n```", "svg alias; html_svg_body", checks=[r"\\begin\{htmlsvg\}", "svg"])
filter_case("lang_html_a4", "§11.2b LANGS html / §11.2d HT render_html", '```{.html title="My Interactive"}\n<p>hi</p>\n```', "html A4 placeholder not raw HTML; quoted title", checks=["Interactive HTML: My Interactive|Interactive HTML", "page-layout", r"whiteboard\\?_html", "quote"], not_checks=["<p>hi</p>", "wbhtmlembed", "inline_html_assets"])
filter_case("lang_html_unquoted_title_bug", "§11.5a normalize_fence_attributes fix", "```html title=My Interactive\n<p>hi</p>\n```", "unquoted multi-word attribute quoted; no literal brace leak", checks=[r"Interactive HTML: My Interactive"], not_checks=[r"\{.html title=My Interactive\}", r"title=My Interactive\}"])
filter_case("lang_htm_alias", "§11.2b html alias htm", "```htm\n<title>X</title><p>x</p>\n```", "htm alias", checks=["Interactive HTML", "X"], not_checks=["<p>x</p>", "wbhtmlembed"])
filter_case("lang_html_file", "§11.2d html file.html", "```html\nlocal_page.html\n```", "html file path in body resolves title from local file", checks=["Interactive HTML", "Local Title"], not_checks=[r"<title>Local Title</title>", "wbhtmlembed"], assets={"local_page.html": "<title>Local Title</title><p>x</p>\n"})

# ===================== protected/scaffolding =====================
filter_case("q5_protected_commands", "§11.2a Q4/Q5 strip_template_protected_commands", "```latex\n\\maketitle\n\\tableofcontents\n\\title{X}\nBody.\n```", "protected title/TOC commands ignored", checks=["Body"], not_checks=[r"\\tableofcontents", r"\\title\{X\}"])
filter_case("qn3_scaffolding_renew", "§11.2a Q4/Q5", "```latex\n\\renewcommand{\\maketitle}{x}\nBody.\n```", "renewcommand target stripped before scaffolding check", checks=["Body"], not_checks=[r"\\renewcommand\{\\maketitle\}"])
filter_case("qn3_scaffolding_global_loophole", "§11.2a Q6 loophole", "```latex\n\\global\\def\\maketitle{HACK}\nBody.\n```", "global prefix bypasses scaffolding regex", checks=["Body"], report_extras=["Known loophole: strip removes `\\def\\maketitle`, leaves `\\global`; full PDF needs error recovery."])
filter_case("qn3_scaffolding_xdef_loophole", "§11.2a Q5/Q6 mismatch", "```latex\n\\xdef\\maketitle{HACK}\nBody.\n```", "xdef handled by strip but not has_scaffolding_redefinition", checks=["Body"], log_checks=[r"ignored template-protected commands"])

# ===================== 11.5a fences =====================
filter_case("fence_3_vs_4", "§11.5a fence_mark N-tick", "````text\n```x```\n````", "4-tick closed by >=4; 3-tick cannot close 4", checks=["x"])
filter_case("fence_tilde", "§11.5a fence_mark tilde", "~~~text\nhello\n~~~", "~~~ fence", checks=["hello"])
filter_case("fence_normalize_attributes", "§11.5a normalize_fence_attributes", "```python foo=1\nprint(1)\n```", "```lang rest -> ```{.lang rest}; attr not printed in LaTeX", checks=["print"], not_checks=["OUTPUT:"], report_extras=["normalize_fence_attributes emits `{.python foo=1}`; Pandoc does not echo attributes in generated LaTeX."])
filter_case("fence_malformed_oneline", "§11.5a malformed one-line", "```x```", "malformed one-line warning; source preserved", checks=["x"])
filter_case("fence_unclosed", "§11.5a unclosed code fence", "```text\nhello", "unclosed code fence warning; remaining treated as code", checks=["hello"])

# ===================== 11.5b marginbox LIFO =====================
filter_case("marginbox_simple", "§11.5b marginbox fence -> div_fix", "```marginbox title=Test\nMargin body.\n```", "marginbox; no whiteboard width A4", checks=[r"\\begin\{marginbox\}", "Margin body", "title|Test"], not_checks=["paperwidth", "WHITEBOARD_WIDTH", "wbSavedHeight"])
filter_case("marginbox_nested_lifo", "§11.5b marginbox LIFO inner before outer", "```marginbox title=Outer\nOuter.\n```marginbox title=Inner\nInner.\n```", "nested boxes; LIFO", checks=[r"\\begin\{marginbox\}", "Outer", "Inner"])
filter_case("vbox_simple", "§11.5b vbox", "```vbox\nV body.\n```", "vbox", checks=["vbox|V body"])
filter_case("tcolorbox_to_vbox", "§11.5b tcolorbox -> vbox", "```tcolorbox\nT body.\n```", "tcolorbox fence -> vbox class -> tcolorbox env", checks=["vbox", "T body", r"\\begin\{tcolorbox\}"], report_extras=["Source: pass_box_fences maps tcolorbox to vbox class; div_fix maps vbox/tcolorbox class back to \\begin{tcolorbox}."])
filter_case("marginbox_inside_code", "§11.5b marginbox inside code doesn't count", "```text\n```marginbox\nx\n```", "marginbox inside code opaque; no real marginbox generated", checks=["marginbox", "x"], not_checks=[r"\\begin\{marginbox\}"])

# ===================== assign_box_colors =====================
filter_case("nac_marginbox_colors", "§11.1 NAC assign_box_colors", "```marginbox color=red bg=blue\nColorful.\n```", "named colors; marginbox color/bg", checks=["Colorful", "marginbox", "red|blue"])
filter_case("nac_genbox", "§11.1 NAC algorithmic colors", "```marginbox\nA\n```", "genboxT%dD%d + definecolor", checks=["genbox|definecolor", "marginbox"])

# ===================== custom.tex =====================
filter_case("custom_htmlsvg_passthrough", "§11.4 custom.tex htmlsvg", "```htmlsvg\nx\n```", "htmlsvg passthrough env", checks=[r"\\begin\{htmlsvg\}", r"\\end\{htmlsvg\}", "x"])
filter_case("custom_header_includes", "§11.4 custom.tex header-includes", "```yaml\nheader-includes: |\n  \\newcommand{\\foo}{bar}\n```\n\nBody.", "header-includes inserted", checks=[r"newcommand.*foo", "bar"])

# ===================== expanded A4 cases grounded in config/workflow §11 =====================
filter_case("n2_stdin", "§11.1 N2 file == '-'", "# Stdin heading\n\nStdin body.", "stdin input path handling", checks=["Stdin heading", "Stdin body"], stdin_text="# Stdin heading\n\nStdin body.")
filter_case("n2_markdown_cleanable", "§11.1 N2 cleanable .markdown", "```yaml\ntitle: Markdown Ext\n```\n\n😀 gone.", "cleanable .markdown extension", checks=["Markdown Ext", "gone"], not_checks=["😀"], input_name="input.markdown")
filter_case("c2_yaml_metadata_first_wins", "§11.1 NMERGE first-wins", "```yaml\ntitle: First Title\n```\n\n```yaml\ntitle: Second Title\n```\n\nBody.", "extract_yaml_fences keeps first metadata key", checks=["First Title"], not_checks=[r"Second Title.*\\maketitle"])

filter_case("c4_newtheorem_collect", "§11.1a C4 REGISTRY.DIV_ENVS", "\\newtheorem{mythm}{My Theorem}\n\n\\begin{mythm}\nTheorem body.\n\\end{mythm}", "newtheorem collected into DIV_ENVS", checks=["mythm", "Theorem body"], report_extras=["Known A4 loophole from full PDF: raw \\newtheorem{mythm} may remain visible; this filter-level probe records generated TeX."])
filter_case("c5_fence_lint_logs", "§11.1a C5 fence lint", "```x```\n\n```text\nunclosed", "malformed + unclosed fence warnings", checks=["unclosed"], log_checks=[r"malformed|unclosed"])
filter_case("s5_header_includes_warning", "§11.1b S5 inject_header_includes", "```yaml\nheader-includes: |\n  \\newcommand{\\foo}{bar}\n```\n\nBody.", "hoisted preamble lines in header-includes", checks=[r"newcommand.*foo", "Body."])

filter_case("b3_raw_html_unknown_tags", "§11.1b B3 raw_html_fix", "A <b>bold</b> B <span>span</span> C &amp; D", "unknown raw HTML stripped, entity LaTeX-escaped", checks=["A", "bold", "B", "span", r"C \\& D"], not_checks=[r"<b>", r"<span>"])
filter_case("b3_str_fix_safe_commands", "§11.1b B3 str_fix", r"See \ref{sec}, \url{https://x.com}, \label{sec}, \nobreakspace, \vspace{1em}.", "str_fix safe TeX commands", checks=[r"ref\{sec\}", r"url\{https://x\.com\}", r"label\{sec\}", "nobreakspace|~", r"vspace\{1em\}"])
filter_case("s1_code_super_letters", "§11.1b S1 define_code_superscripts", "Inline `xⁿ` and block:\n\n```text\naᵇ y₁\n```", "superscript letters in code declared in preamble", checks=["ⁿ|x", "ᵇ|a", "₁|y"], log_checks=[r"defined \d+ superscript"])
filter_case("nac_nested_generational_colors", "§11.1 NAC assign_box_colors depth", "```marginbox\nOuter\n\n```marginbox\nInner\n```\n```", "nested box colors by generation", checks=[r"genboxT\d+D\d+", "Outer", "Inner"])

filter_case("source_map_boxes", "§11.5b step 3b MD2PDF_SOURCE_MAP_JSON", "```marginbox title=Sample\nBody.\n```\n\n```python run=false\nprint('code')\n```", "source map anchors/boxes/codeSpans", checks=["Sample", "Body"], source_map=True, report_extras=["Source map is emitted only when MD2PDF_SOURCE_MAP_JSON is set; A4 compile.bat does not set it (VS Code preview does)."])
filter_case("fence_4tick_closed_3_warning", "§11.5a fence_mark N-tick", "````text\n```close-attempt\n````", "3-tick inside 4-tick code is content, 4-tick closes", checks=[r"close.*attempt"], not_checks=[r"unclosed code fence"])
filter_case("marginbox_4tick_closed_3", "§11.5b mixed LIFO", "````marginbox title=Four\nFour body.\n```", "4-tick box closed by 3-tick bare", checks=[r"\\begin\{marginbox\}", "Four body"])
filter_case("excess_bare_2b_filter", "§11.5b step 2b", "```marginbox title=Ascii\nBefore.\n\n```\n+---+\n| x |\n+---+\n```\n\nAfter.\n```", "excess bare ASCII sealed before LIFO", checks=[r"\\begin\{marginbox\}", "Before", "After"])

print("A4 filter tests done.")
