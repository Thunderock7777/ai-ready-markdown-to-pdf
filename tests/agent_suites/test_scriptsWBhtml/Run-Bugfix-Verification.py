from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

# Separate log: re-run the confirmed whiteboard_html table bug plus a control.
TEST_MD = SCRIPTS_DIR / "fix_verification.md"
append("## WHITEBOARD_HTML BUG FIX VERIFICATION")

META = "```yaml\ntitle: Fix Check\npage-layout: whiteboard_html\n```\n\n"

html_case(
    "FIX_wbhtml_br_table", "WBHTML BUG1 - <br> in table cell",
    META + "# Table Fix\n\n| A | B |\n|---|---|\n| line1<br>line2 | cellB |\n",
    "table cell line-break content survives into final HTML",
    html_checks=[r"<table", r"line1", r"line2", r"cellB"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

html_case(
    "FIX_wbhtml_plain_table_control", "control - ordinary table cell",
    META + "# Table Control\n\n| A | B |\n|---|---|\n| plainA | plainB |\n",
    "normal table cells still render after the fix",
    html_checks=[r"<table", r"plainA", r"plainB"],
)

print("WBHTML bug-fix verification done.")
