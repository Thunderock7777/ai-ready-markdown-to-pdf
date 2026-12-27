from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## MARKDOWN-NORMALIZER GAP TESTS (A4 PDF ONLY)")

PIC_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)
IMG_ASSETS = {"pic.png": PIC_BYTES}

# B1 table_fix / strong_fix bad math
pdf_case("NG_table_bad_math", "§11.1b B1 table_fix + strong_fix", """| A | B |
|---|---|
| **$\\begin{cases}1&2\\\\3&4\\end{cases}$** | text |
| **$a & b$** | **$x \\\\ y$** |
""", "bad math wrappers removed only in table cells", pdf_checks=["A", "B", "text"], log_checks=[r"LaTeX errors were mapped into the PDF"], report_extras=["Observed [!!!] in PDF for `a & b` / `x \\\\ y`; strong_fix protection is incomplete for these probes."])

# image variants
pdf_case("NG_image_existing", "§11.1b B3 image_fix", '![Alt text](pic.png "Nice title")\n\nBody.', "existing local PNG with title", assets=IMG_ASSETS, pdf_checks=["Body"], log_not_checks=[r"dropped image"])
pdf_case("NG_image_remote_dropped", "§11.1b B3 image_fix", "![Remote](https://example.com/no.png)\n\nBody remains.", "remote image dropped with warning", pdf_checks=["Body remains"], log_checks=[r"dropped image \(remote or sandbox image\)"])
pdf_case("NG_image_svg_dropped", "§11.1b B3 image_fix", "![SVG](vector.svg)\n\nBody.", "unsupported svg image dropped", assets={"vector.svg": "<svg></svg>"}, pdf_checks=["Body"], log_checks=[r"dropped image \(unsupported type"])

# link variants
pdf_case("NG_link_local_file", "§11.1b B3 link_fix", "[Open picture](pic.png)\n\nBody.", "local file link -> \\href{run:...}", assets=IMG_ASSETS, pdf_checks=["Open picture", "Body"])
pdf_case("NG_link_file_proto", "§11.1b B3 link_fix", "[Open file](file:///pic.png)\n\nBody.", "file:// local link normalized", assets=IMG_ASSETS, pdf_checks=["Open file", "Body"])
pdf_case("NG_link_remote_utm", "§11.1b B3 link_fix + scrub", "[site](https://example.com/?utm_source=x&id=1)\n\nBare https://example.com/?utm_source=y.", "remote link kept, UTM stripped, bare URI autolinked")

# raw html / str_fix / rawblock_super
pdf_case("NG_raw_html_dropped", "§11.1b B3 raw_html_fix", "A <b>bold</b> B <i>ital</i> C <span>span</span> D &amp; E<br>F.\n", "unknown raw HTML stripped; <br> line break; entity decoded")
pdf_case("NG_str_fix_tex_commands", "§11.1b B3 str_fix crash", r"See \ref{sec}, \cite{key}, \url{https://x.com}, \href{https://y.com}{Y}, \footnote{Foot}, \label{sec}, \nobreakspace{}, \bigskip{}.", "known crash: braced \\bigskip triggers pb_brace nil", log_checks=[r"pb_brace"])
pdf_case("NG_str_fix_safe", "§11.1b B3 str_fix", r"See \ref{sec}, \cite{key}, \url{https://x.com}, \href{https://y.com}{Y}, \footnote{Foot}, \label{sec}, \nobreakspace, \vspace{1em}.", "safe TeX commands avoid pb_brace bug", pdf_checks=["See", "Foot"])
pdf_case("NG_rawblock_super", "§11.1b B3 rawblock_super", """\\begin{align}
x² + y₁ &= zⁿ \\\\
α ≤ β &= γ
\\end{align}
""", "raw LaTeX math env scripts/Unicode normalized")
pdf_case("NG_code_super", "§11.1b B3 note_code_super / C1", "Inline `xⁿ` and block:\n\n```text\naᵇ y₁\n```\n", "superscript letters inside code get newunicodechar definitions")

# figure_fix
pdf_case("NG_figure_fix", "§11.1b B4 figure_fix", "![Figure caption](pic.png)\n\nCaption paragraph.", "image in figure survives; empty figure dropped", assets=IMG_ASSETS, pdf_checks=["Caption paragraph"])
pdf_case("NG_figure_empty_dropped", "§11.1b B4 figure_fix", "![Empty](missing_figure_zz.png)\n\nAfter.", "empty figure dropped with warning")

# environments-to-divs / newtheorem / unwrap-document
pdf_case("NG_proof_env", "§11.1a environments-to-divs / B4 div_fix", """\\begin{proof}
Proof **body** with $x+1$.
\\end{proof}
""", "proof environment becomes Div/quote-like env")
pdf_case("NG_newtheorem_custom", "§11.1a C4 newtheorem + B4 div_fix", """\\newtheorem{mythm}{My Theorem}

\\begin{mythm}
Custom theorem **body**.
\\end{mythm}
""", "custom newtheorem collected into DIV_ENVS")
pdf_case("NG_unwrap_document", "§11.1a TEXT_PASSES unwrap-document", """\\documentclass{article}
\\usepackage{amsmath}
\\begin{document}
Unwrapped **body** with $x+1$.
\\end{document}
""", "pasted full document unwrapped; preamble handled")

# metadata extensions / cleanable extensions
pdf_case("NG_dotmarkdown_input", "§11.1 N2/NREAD cleanable .markdown", "```yaml\ntitle: Dot Markdown\n```\n\n# Body\n\n😀 stripped.", "cleanable .markdown input", input_suffix=".markdown")
pdf_case("NG_txt_input", "§11.1 N2/NREAD cleanable .txt", "```yaml\ntitle: Txt Title\n```\n\n# Body\n\n😀 stripped.", "cleanable .txt input", input_suffix=".txt")

# fenced yaml variants full PDF
pdf_case("NG_tilde_yaml_pdf", "§11.1a C2 fenced yaml", "~~~yaml\ntitle: Tilde PDF\n~~~\n\n# Body\n\nTilde YAML.", "~~~yaml metadata full PDF")
pdf_case("NG_dotyaml_pdf", "§11.1a C2 fenced .yaml", "```.yaml\ntitle: DotYAML PDF\n```\n\n# Body\n\nDot YAML.", "```.yaml metadata full PDF")

# multi-input metadata merge first-wins
def multi_meta(name, first, second):
    d = ROOT / ("pdfng_" + name)
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    write_utf8(d/"a.md", first)
    write_utf8(d/"b.md", second)
    p = subprocess.run(["cmd", "/c", str(REPO/"compile.bat"), str(d/"a.md"), str(d/"b.md")], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    pdf = d/"a.pdf"
    pt = d/"a.txt"
    if pdf.exists():
        subprocess.run(["pdftotext", str(pdf), str(pt)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    txt = pt.read_text(encoding="utf-8", errors="replace") if pt.exists() else ""
    append(f"""## PDF TEST NG_{name} — {'PASS' if pdf.exists() else 'FAIL'}

**Node:** §11.1 NMERGE metadata first-wins, multi-input order
**exit:** {p.returncode}; **PDF:** {pdf.exists()}
**PDF text excerpt:**
```
{txt[:1500]}
```
**Log tail:**
```
{chr(10).join((p.stdout or '').splitlines()[-20:])}
```
""")
    print("NG", name, p.returncode, pdf.exists())

multi_meta("multi_meta_first_wins", "```yaml\ntitle: FIRST_TITLE\n```\n\nFirst body.", "```yaml\ntitle: SECOND_TITLE\n```\n\nSecond body.")

# ---- source-grounded expansion ----
pdf_case("NG_scrub_invisible_all", "§11.1a C7 SCRUB invisible-chars", "A\u200bB\u200cC\u200dD\u2060E\ufeffF\u00adG\u202aH\u202cI", "all REGISTRY.INVISIBLE_CODEPOINTS removed", pdf_checks=["ABCDEFGHI"])
pdf_case("NG_scrub_citations_private", "§11.1a C7 SCRUB citations", "A \ue200 private cite \ue201 B :contentReference[oaicite:3]{index=3} C", "private-use citation markers stripped", pdf_checks=["A", "B", "C"])
pdf_case("NG_table_bad_math_cases_only", "§11.1b B1 strong_fix", "| A |\n|---|\n| **$\\begin{cases}1&2\\end{cases}$** |\n", "cases math in table cell", pdf_checks=["A", "1", "2"])
pdf_case("NG_raw_html_br_only", "§11.1b B3 raw_html_fix", "one<br>two<br/>three", "<br>/<br/> become line breaks", pdf_checks=["one", "two", "three"], pdf_not_checks=["<br"])
pdf_case("NG_header_includes_hoist", "§11.1b S5 inject_header_includes", "```yaml\nheader-includes: |\n  \\newcommand{\\ngcmd}{NG}\n```\n\nBody \\ngcmd.", "header-includes hoisted into preamble", pdf_checks=["NG"], log_checks=[r"moved \d+ preamble line"])
pdf_case("NG_newtheorem_star", "§11.1a C4 newtheorem*", "\\newtheorem*{ng theorem*}{NG Star}\n\n\\begin{ng theorem*}\nStar theorem.\n\\end{ng theorem*}", "newtheorem* collected", pdf_checks=["NG Star", "Star theorem"])

print("normalizer gap tests done.")
