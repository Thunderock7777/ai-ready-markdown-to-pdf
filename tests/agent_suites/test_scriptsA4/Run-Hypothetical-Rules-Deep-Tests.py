from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# HYPOTHETICAL-MODE DEEP TESTS against Agent\hypothetical_mode.md (Rules 1-4).
# Force the agent-side copy of the filter (simulated hypothetical mode v2).
CONFIG_DIR = REPO / "config"

TEST_MD = Path(__file__).resolve().parent / "test.md"

RESP = [
    "`Agent\\hypothetical_mode.md` Rule 1 — `latex_unv`: pre-begin → universal preamble; post-begin → body; one unv per document",
    "`Agent\\hypothetical_mode.md` Rule 2 — standard `latex`: only begin→end accepted; no use/Require exception; pre-begin → strict violation → code listing",
    "`Agent\\hypothetical_mode.md` Rule 3 — `latex_unv` mandatory + `run=true` always; no template → nothing generates",
    "`Agent\\hypothetical_mode.md` Rule 4 — YAML fence restricted to page-layout (+ html-assets for whiteboard_html) and the mode-choice key",
    "`config\\code-fence-runner.lua` `render_latex_unv` / `render_latex` / `process_code_block`",
    "`config\\markdown-normalizer.lua` `apply_page_layout` / `html-assets` / `extract_yaml_fences`",
]

append("## HYPOTHETICAL_MODE RULES DEEP (against Agent\\hypothetical_mode.md)")

EMPTY_TPL = REPO / "cpreview_empty_template.tex"
write_utf8(EMPTY_TPL, "")


def case(name, node, body, feature, checks=None, not_checks=None, log_checks=None, log_not_checks=None):
    return filter_case(
        name, node, body, feature,
        env_extra={"MD2PDF_TEMPLATE_PATH": str(EMPTY_TPL)},
        checks=checks,
        not_checks=not_checks,
        log_checks=log_checks,
        log_not_checks=log_not_checks,
        responsible=RESP,
    )


# ---------------- Rule 1 — latex_unv: pre-begin → preamble; post-begin → body ----------------
case(
    "HR_rule1_unv_preamble", "Rule 1: latex_unv pre-begin → preamble, post-begin → body",
    "```latex_unv\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac.\n\\end{document}\n```\n",
    "Rule 1 deep: unv user preamble + body",
    checks=[r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"\\newcommand\{\\usermac\}\{USERVAL\}", r"Body uses"],
    not_checks=[r"MD2PDF_LATEX_PREAMBLE_START", r"universal permeables require latex_unv"],
)

# Rule 1 bookkeeping: only one latex_unv per document; a second is rendered as a code listing.
case(
    "HR_rule1_one_per_doc", "Rule 1: second latex_unv rendered as code listing",
    "```latex_unv\n\\newcommand{\\firstmac}{ONE}\n\\begin{document}\nFirst body.\n\\end{document}\n```\n\n"
    "```latex_unv\n\\newcommand{\\secondmac}{TWO}\n\\begin{document}\nSecond body.\n\\end{document}\n```\n",
    "Rule 1 deep: one latex_unv per document bookkeeping",
    checks=[r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"\\firstmac", r"First body\."],
    log_checks=[r"only one latex_unv block is allowed per document"],
)

# ---------------- Rule 2 — standard latex: only begin→end accepted; no use/Require exception ----------------
case(
    "HR_rule2_body_only", "Rule 2: standard latex body only accepted",
    "```latex\n\\begin{document}\nBody uses USERVAL.\n\\end{document}\n```\n",
    "Rule 2 deep: body-only standard latex",
    checks=[r"Body uses"],
    not_checks=[r"MD2PDF_LATEX_PREAMBLE_START", r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"universal permeables require latex_unv"],
)

case(
    "HR_rule2_import_rejected", "Rule 2: use import before begin rejected (no exception)",
    "```latex\n\\use{amsmath}\n\\begin{document}\nBody uses USERVAL.\n\\end{document}\n```\n",
    "Rule 2 deep: use import before begin rejected",
    not_checks=[r"MD2PDF_LATEX_PREAMBLE_START", r"MD2PDF_LATEX_UNV_PREAMBLE_START"],
    log_checks=[r"universal permeables require latex_unv"],
)

case(
    "HR_rule2_user_preamble_rejected", "Rule 2: user preamble before begin rejected",
    "```latex\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac.\n\\end{document}\n```\n",
    "Rule 2 deep: user preamble before begin rejected",
    not_checks=[r"MD2PDF_LATEX_PREAMBLE_START", r"MD2PDF_LATEX_UNV_PREAMBLE_START"],
    log_checks=[r"universal permeables require latex_unv"],
)

# ---------------- Rule 3 — latex_unv mandatory + run=true always ----------------
case(
    "HR_rule3_run_true", "Rule 3: latex_unv run=true renders",
    "```{ .latex_unv run=true }\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac.\n\\end{document}\n```\n",
    "Rule 3 deep: latex_unv run=true renders",
    checks=[r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"Body uses"],
)

case(
    "HR_rule3_run_false", "Rule 3: latex_unv run=false must not generate (dropped)",
    "```{ .latex_unv run=false }\n\\newcommand{\\usermac}{USERVAL}\n\\begin{document}\nBody uses \\usermac.\n\\end{document}\n```\n",
    "Rule 3 deep: latex_unv run=false dropped (no preamble/body)",
    not_checks=[r"MD2PDF_LATEX_UNV_PREAMBLE_START", r"MD2PDF_LATEX_PREAMBLE_START"],
)

# ---------------- Rule 4 — YAML fence restriction ----------------
case(
    "HR_rule4_yaml_allowed", "Rule 4: page-layout whiteboard_html + html-assets cdn allowed",
    "```yaml\npage-layout: whiteboard_html\nhtml-assets: cdn\n```\n\n"
    "```latex_unv\n\\begin{document}\nBody.\n\\end{document}\n```\n",
    "Rule 4 deep: allowed YAML keys honored",
    checks=[r"HTML_ASSETS: cdn", r"Body\."],
)

# html-assets is allowed only when page-layout is whiteboard_html.
case(
    "HR_rule4_yaml_assets_gated", "Rule 4: html-assets ignored without whiteboard_html",
    "```yaml\nhtml-assets: cdn\n```\n\n"
    "```latex_unv\n\\begin{document}\nBody.\n\\end{document}\n```\n",
    "Rule 4 deep: html-assets gated on whiteboard_html",
    checks=[r"Body\."],
    not_checks=[r"HTML_ASSETS: cdn"],
)

write_utf8(REPO / "cpreview_empty_template.tex", "")
print("hypothetical_rules_deep_tests done.")
