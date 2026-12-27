from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

TEST_MD = Path(__file__).resolve().parent / "test.md"
AGENT_CFG = REPO / "config"

RESP = [
    "`config\\code-fence-runner.lua` lines 1382-1427 (`render_latex_unv`: pre-`\\begin{document}` content is hoisted as universal preamble) and 2397-2412 (`add_latex_preamble`)",
    "`config\\custom.tex` lines 157-163 (fancyhdr defaults) and 931-938 (`\\maketitle` + `\\thispagestyle{fancy}`)",
    "`compile.bat` lines 222-237 (engine args / template selection)",
    "`Agent\\workflow.md` §11.2d / §11.4 — `latex_unv` and A4 nodes",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields",
]


def quote(path, start, end, lang="latex"):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    return (f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n"
            f"```{lang}\n"
            + "\n".join(f"{i}: {lines[i - 1]}" for i in range(lo, hi + 1))
            + "\n```")


append("## LATEX_UNV USER-PREAMBLE DEEP (user-written latex only)")

d, p, tex_text, log_text = filter_case(
    "LU_deep_user_preamble", "§11.2d latex_unv user-written preamble + body",
    "```latex_unv\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac: $x^2$.\n\\end{document}\n```\n",
    "deep: user-written latex (macro + math) via latex_unv survives into preamble/body",
    checks=[
        r"\\newcommand\{\\usermac\}\{USERVAL\}",
        r"Body uses",
    ],
    not_checks=[
        r"\\usepackage\{amsmath\}",
    ],
    responsible=RESP,
)

d, p, tex_text, log_text = pdf_case(
    "LU_deep_full_pdf", "§11.2d latex_unv user-written latex full compile",
    "```latex_unv\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac: $x^2$.\n\\end{document}\n```\n",
    "deep: full compile.bat PDF from user-written latex_unv content",
    pdf_checks=[r"Body uses"],
    log_not_checks=[r"universal permeables require latex_unv"],
    responsible=RESP,
)

print("latex_unv user-preamble deep tests done.")
