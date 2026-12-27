from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# HYPOTHETICAL-MODE DEEP TESTS (v2): force the agent-side copy of the filter (no-template simulation).
CONFIG_DIR = REPO / "config"

TEST_MD = Path(__file__).resolve().parent / "test.md"
AGENT_CFG = REPO / "config"

RESP = [
    "`config\\code-fence-runner.lua` render_latex_unv (lines ~1382-1427): pre-`\\begin{document}` content is hoisted as universal preamble",
    "`config\\code-fence-runner.lua` render_latex (lines ~1429-1484): standard latex strict gate (v2: ONLY body accepted, no use/Require exception)",
    "`config\\custom.tex` lines 931-938 (`\\maketitle` + `\\thispagestyle{fancy}`)",
    "`compile.bat` lines 222-237 (engine args / template selection)",
    "`Agent\\workflow.md` §11.2d / §11.4 — `latex_unv` and A4 nodes",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields",
]

append("## LATEX_NO_TEMPLATE DEEP (hypothetical mode v2: no custom.tex / no template)")

EMPTY_TPL = REPO / "cpreview_empty_template.tex"
from pathlib import Path as _P
write_utf8(EMPTY_TPL, "")

d, p, tex_text, log_text = filter_case(
    "LT_std_body_only", "§11.2d hypothetical v2 no-template: standard latex body only (begin/end only accepted)",
    "```latex\n\\begin{document}\nBody uses USERVAL: $x^2$.\n\\end{document}\n```\n",
    "deep: hypothetical no-template mode v2, standard latex accepts ONLY body content",
    env_extra={"MD2PDF_TEMPLATE_PATH": str(EMPTY_TPL)},
    checks=[
        r"Body uses",
    ],
    not_checks=[
        r"MD2PDF_LATEX_PREAMBLE_START",
        r"MD2PDF_LATEX_UNV_PREAMBLE_START",
        r"universal permeables require latex_unv",
    ],
    responsible=RESP,
)

d, p, tex_text, log_text = filter_case(
    "LT_std_import_rejected", "§11.2d hypothetical v2 no-template: standard latex use-import before begin rejected",
    "```latex\n\\use{amsmath}\n\\begin{document}\nBody uses USERVAL: $x^2$.\n\\end{document}\n```\n",
    "deep: hypothetical no-template mode v2, standard latex rejects any pre-begin content (no use/Require exception)",
    env_extra={"MD2PDF_TEMPLATE_PATH": str(EMPTY_TPL)},
    not_checks=[
        r"MD2PDF_LATEX_PREAMBLE_START",
        r"MD2PDF_LATEX_UNV_PREAMBLE_START",
    ],
    log_checks=[
        r"universal permeables require latex_unv",
    ],
    responsible=RESP,
)

d, p, tex_text, log_text = filter_case(
    "LT_unv_user_preamble", "§11.2d hypothetical no-template: latex_unv user preamble",
    "```latex_unv\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac: $x^2$.\n\\end{document}\n```\n",
    "deep: hypothetical no-template mode, latex_unv user preamble",
    env_extra={"MD2PDF_TEMPLATE_PATH": str(EMPTY_TPL)},
    checks=[
        r"MD2PDF_LATEX_UNV_PREAMBLE_START",
        r"\\newcommand\{\\usermac\}\{USERVAL\}",
        r"Body uses",
    ],
    not_checks=[
        r"MD2PDF_LATEX_PREAMBLE_START",
        r"universal permeables require latex_unv",
    ],
    responsible=RESP,
)

write_utf8(REPO / "cpreview_empty_template.tex", "")
print("latex_no_template_deep_tests done.")
