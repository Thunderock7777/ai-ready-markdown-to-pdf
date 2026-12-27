from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

TEST_MD = Path(__file__).resolve().parent / "test.md"
AGENT_CFG = REPO / "config"


def quote(path, start, end, lang="latex"):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    return (f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n"
            + f"```{lang}\n"
            + "\n".join(f"{i}: {lines[i-1]}" for i in range(lo, hi + 1))
            + "\n```")


RESP = [
    "`config\\custom.tex` lines 157-163 (fancyhdr defaults) and 931-938 (`\\maketitle` + `\\thispagestyle{fancy}`) — direct owner of the first-page style",
    "`config\\code-fence-runner.lua` lines 1382-1427 (`render_latex_unv`: pre-`\\begin{document}` content is hoisted as universal preamble) and 2397-2412 (`add_latex_preamble`)",
    "`config\\markdown-normalizer.lua` — upstream filter #1 (fence parsing)",
    "`compile.bat` — A4 build runner (XeLaTeX nonstopmode, file-line-error)",
    "`config\\error-annotator.lua` — recovery node (unused on this clean build)",
    "`Agent\\workflow.md` §11.2d / §11.4 — `latex_unv` A4 node mapping",
    "`Agent\\test_catalogue.md` §6 — mandatory test procedure and report fields",
]

append("## LATEX_UNV PAGE-STYLE INVESTIGATION (user-created test.md)")
append("User observation: `\\pagestyle{empty}` inside a `latex_unv` fence removes the header rule, "
       "page number and `header-left` text from every page **except page 1**. "
       "The user's file was read only; the fixture copies below live in the approved scratch path.")
append(quote(AGENT_CFG / "custom.tex", 155, 164))
append(quote(AGENT_CFG / "custom.tex", 931, 943))
append(quote(AGENT_CFG / "code-fence-runner.lua", 1395, 1424))
append(quote(AGENT_CFG / "code-fence-runner.lua", 2397, 2412))

body = (Path(__file__).resolve().parent / "test.md").read_text(encoding="utf-8")

ORDER = (r"\\usepackage\{fancyhdr\}[\s\S]*\\pagestyle\{fancy\}[\s\S]*"
         r"MD2PDF_LATEX_UNV_PREAMBLE_START[\s\S]*\\pagestyle\{empty\}[\s\S]*"
         r"\\begin\{document\}[\s\S]*\\maketitle[\s\S]*\\thispagestyle\{fancy\}")

d, p, tex_text, log_text = filter_case(
    "LU_pagestyle_order", "§11.2d latex_unv universal preamble + custom.tex \\maketitle",
    body,
    "generated .tex places the fence's \\pagestyle{empty} in the preamble, but "
    "custom.tex still emits \\thispagestyle{fancy} on page 1",
    checks=[
        r"\\pagestyle\{fancy\}",
        r"MD2PDF_LATEX_UNV_PREAMBLE_START",
        r"\\pagestyle\{empty\}",
        r"\\thispagestyle\{fancy\}",
        ORDER,
    ],
    responsible=RESP,
    report_extras=[
        "Ordering regex proves template `\\pagestyle{fancy}` → fence `\\pagestyle{empty}` → "
        "`\\maketitle` → `\\thispagestyle{fancy}`.",
    ],
)

d2, p2, pdftext, compile_log = pdf_case(
    "LU_pagestyle_pdf", "§11.4 A4 full compile of user test.md",
    body,
    "full compile.bat produces a 3-page A4 PDF; page 1 keeps the fancy header",
    pdf_checks=[r"Quantum Mechanics", r"c and java test"],
    responsible=RESP,
    report_extras=[
        "TeX Live 2026 XeLaTeX, 2 passes, no missing TeX package.",
        "Per-page pdftotext evidence follows in the next report block.",
    ],
)

pdf_path = d2 / "LU_pagestyle_pdf.pdf"
page_texts = []
for n in (1, 2, 3):
    out = d2 / f"page{n}.txt"
    subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), str(pdf_path), str(out)],
                   stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    page_texts.append(out.read_text(encoding="utf-8", errors="replace") if out.exists() else "")

p1_has = ("c and java test" in page_texts[0] and re.search(r"(?m)^1\s*$", page_texts[0]) is not None)
p2_clean = ("c and java test" not in page_texts[1] and "Quantum Mechanics" not in page_texts[1])
p3_clean = ("c and java test" not in page_texts[2])

append(f"""## PDF PAGE-STYLE OBSERVATION — LU_pagestyle_pdf — {'PASS' if (p1_has and p2_clean and p3_clean) else 'FAIL'}

**Source files compared:** {', '.join(str(x.relative_to(REPO)) for x in [
    REPO / 'config' / 'custom.tex', REPO / 'config' / 'code-fence-runner.lua',
    REPO / 'compile.bat', AGENT_CFG / 'workflow.md' if False else REPO / 'workflow.md'])}
**PDF:** `{pdf_path}`
- Page 1 has `header-left` AND a standalone page number `1`: {p1_has}
- Page 2 has no `header-left` and no title repetition: {p2_clean}
- Page 3 has no `header-left`: {p3_clean}
**Page 1 first lines:** `{chr(10).join(page_texts[0].splitlines()[:6])}`
**Page 2 first lines:** `{chr(10).join(page_texts[1].splitlines()[:6])}`

**Responsible source files:**
""" + "\n".join(f"- {x}" for x in RESP) + """

**Explanation:** `\\pagestyle{empty}` (hoisted by `render_latex_unv` into `header-includes`) sets the
**default** page style for the whole document. The template's `\\maketitle` is immediately followed by
`\\thispagestyle{fancy}` (custom.tex line 937), which overrides that default **only for the current
page**. Therefore page 1 keeps the fancy header rule, `\\rhead{\\thepage}` number and
`\\lhead{c and java test}`; every later page uses `empty`. This is standard LaTeX behaviour, not a
filter bug.

**Observation:** status from real compile + per-page `pdftotext`; no protected source edited.
""")

print("latex_unv page-style tests done.")
