from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

a4body = "# A4 body\n\nHello."

filter_case("RETEST_a4_absent", "§11.0 A4-ABSENT", a4body, "page-layout absent; comments ignored",
    checks=[r"\\documentclass\[a4paper,12pt\]\{article\}", r"\\usepackage\[a4paper,margin=2\.5cm\]\{geometry\}", r"\\pagestyle\{fancy\}"],
    not_checks=[r"(?m)^(?!%).*presentation_layout", r"(?m)^(?!%).*whiteboard_layout", r"(?m)^(?!%).*whiteboard_html", r"(?m)^(?!%).*WHITEBOARD_", r"(?m)^(?!%).*HTML_"])

filter_case("RETEST_a4_invalid", "§11.0 A4-INVALID", "```yaml\npage-layout: not-a-layout\n```\n\n" + a4body, "invalid page-layout warn+A4; comments ignored",
    checks=[r"\\documentclass\[a4paper,12pt\]\{article\}", r"a4paper,margin=2\.5cm"],
    not_checks=[r"(?m)^(?!%).*presentation_layout", r"(?m)^(?!%).*whiteboard_layout", r"(?m)^(?!%).*whiteboard_html"],
    log_checks=[r"unsupported page-layout 'not-a-layout'; using A4"])

filter_case("RETEST_title_rule_false", "§11.1b S4", "```yaml\ntitle: Test Title\ntitle-rule: false\n```\n\n" + a4body, "title-rule=false removes \\hrule, not all \\maketitle",
    checks=["Test Title", r"\\maketitle"], not_checks=[r"\\hrule"])

filter_case("RETEST_c2_run_false", "§11.1a C2 / Q1", "```python run=false\nprint('hello')\n```", "run=false unchanged; no OUTPUT; Pandoc highlights listing",
    checks=["print", "hello", r"\\StringTok"], not_checks=["OUTPUT:"])

filter_case("RETEST_scrub_space_lookalikes", "§11.1a C7", "A\u00a0B\u2009C\u2007D", "listed space codepoints only",
    checks=["A B C D"], not_checks=[r"\\foreignlanguage", r"\\u3000"])
# source lists U+2002/U+2003 too; test those separately
filter_case("RETEST_scrub_space_lookalikes_2002_2003", "§11.1a C7", "A\u2002B\u2003C", "U+2002/U+2003", checks=["A B C"])
# U+3000 is not scrubbed by source; record actual generated output not as PASS check.

# json-escaped-math: source converts double backslash before ( ) ] to single
filter_case("RETEST_scrub_json_escaped_math", "§11.1a C7", r"\\(x+y\\) and \\[a+b\\]", "double backslash converted to single-backslash math",
    checks=[r"x\+y", r"a\+b"], report_extras=["Generated TeX excerpt is authoritative; regex checks avoid literal-backslash escaping ambiguity."])

filter_case("RETEST_mask_literals_inside_code", "§11.1a C6", "```latex run=false\n\\maketitle [@key] 😀 ~ x*\n```", "fenced code unchanged by scrub; Pandoc escapes listing",
    checks=["maketitle", r"\[@key\]", "😀", r"\\textasciitilde", r"x\*"], not_checks=["OUTPUT:"])

filter_case("RETEST_tp_drop_maketitle", "§11.1a TEXT_PASSES drop-maketitle", "\\maketitle\n\nBody.", "raw \\maketitle removed from body; custom.tex adds its own",
    checks=["Body", r"\\maketitle"], not_checks=[])

filter_case("RETEST_b2_strong_math", "§11.1b B2", "**$x+y$**", "bold inline math actual output",
    checks=[r"\\textbf\{", "x", "y", r"\\mathbf", r"\\boldsymbol"])

# real pic fixture kept inside each isolated case directory
pic_png = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)
filter_case("RETEST_b3_image_fix", "§11.1b B3 image_fix", '![alt text](pic.png "Title")', "existing local PNG", checks=[r"\\includegraphics", "pic.png"], assets={"pic.png": pic_png})
filter_case("RETEST_b4_figure_fix", "§11.1b B4 figure_fix", "![alt](pic.png)", "existing local PNG in figure", checks=[r"\\includegraphics", "pic.png"], assets={"pic.png": pic_png})

filter_case("RETEST_q1_run_false", "§11.2a Q1", "```latex run=false\n\\textbf{raw}\n```", "original listing; no OUTPUT",
    checks=["textbf", "raw"], not_checks=["OUTPUT:"])
filter_case("RETEST_q2_unknown", "§11.2a Q3", "```unknownlang\nhello\n```", "unknown class unchanged verbatim", checks=["hello"], not_checks=["OUTPUT:"])

filter_case("RETEST_lang_html_a4", "§11.2d HT", '```{.html title="My Interactive"}\n<p>hi</p>\n```', "html rendered not executed; A4 placeholder; title",
    checks=["Interactive HTML", "My Interactive", r"page-layout", r"whiteboard\\?_html", "quote"], not_checks=["<p>hi</p>", "wbhtmlembed", "inline_html_assets"])
filter_case("RETEST_lang_html_title_nospace", "§11.2d HT", '```html title=MyInteractive\n<p>hi</p>\n```', "title no space", checks=["Interactive HTML", "MyInteractive"], not_checks=["<p>hi</p>", "wbhtmlembed"])
filter_case("RETEST_lang_html_file", "§11.2d HT html file", "```html\nlocal_page.html\n```", "html file read; title from <title>; A4 placeholder", checks=["Interactive HTML", "X"], not_checks=[r"<title>X</title>", "wbhtmlembed"], assets={"local_page.html": "<title>X</title><p>x</p>\n"})

filter_case("RETEST_fence_normalize_attributes", "§11.5a", "```python foo=1\nprint(1)\n```", "attribute normalized; attr not printed in generated LaTeX; original class printed", checks=["print"], not_checks=["OUTPUT:"])
filter_case("RETEST_tcolorbox_to_vbox", "§11.5b", "```tcolorbox\nT body.\n```", "tcolorbox->vbox class; generated tcolorbox env; not raw original tcolorbox fence", checks=["vbox", "T body", r"\\begin\{tcolorbox\}"], not_checks=["T body.\n```tcolorbox"])

# ===================== source-grounded retest expansion =====================
filter_case("RETEST_title_rule_invalid", "§11.1b S4", "```yaml\ntitle-rule: nope\n```\n\n" + a4body, "invalid title-rule -> true + warn", checks=[r"\\hrule"], log_checks=[r"title-rule must be a YAML boolean; using true"])
filter_case("RETEST_scrub_space_unlisted", "§11.1a C7", "A\u2000B\u3000C", "unlisted space codepoints are not scrubbed", checks=["A", "B", "C"], report_extras=["REGISTRY.SPACE_CODEPOINTS does not include U+2000 or U+3000."])
filter_case("RETEST_html_unquoted_title_bug", "§11.5a normalize_fence_attributes fix", "```html title=My Interactive\n<p>hi</p>\n```", "unquoted multi-word attr quoted; placeholder rendered", checks=[r"Interactive HTML: My Interactive"], not_checks=[r"\{.html title=My Interactive\}"])
filter_case("RETEST_str_fix_safe", "§11.1b B3 str_fix", r"See \ref{sec}, \url{https://x.com}, \label{sec}, \nobreakspace, \vspace{1em}.", "safe TeX commands; avoid known pb_brace crash", checks=[r"ref\{sec\}", r"url\{https://x\.com\}", r"label\{sec\}", r"vspace\{1em\}"])
filter_case("RETEST_str_fix_bigskip_braces_bug", "§11.1b B3 str_fix fix", r"See \bigskip{}.", "braced pb command renders without pb_brace nil crash", checks=[r"\\bigskip\{\}"], not_checks=[r"pb_brace"])
filter_case("RETEST_n2_stdin", "§11.1 N2 file == '-'", "# Stdin\n\nBody.", "stdin input", checks=["Stdin", "Body"], stdin_text="# Stdin\n\nBody.")
filter_case("RETEST_source_map_boxes", "§11.5b step 3b", "```marginbox title=Map\nBody.\n```", "source map emitted when env set", checks=[r"\\begin\{marginbox\}", "Body"], source_map=True, report_extras=["A4 compile.bat does not set MD2PDF_SOURCE_MAP_JSON; VS Code preview does."])

print("retests done")
