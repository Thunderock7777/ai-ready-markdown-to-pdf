from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

TEST_MD = Path(__file__).resolve().parent / "test.md"
AGENT_CFG = REPO / "config"


def quote(path, start, end, lang="latex"):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    return (f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n"
            f"```{lang}\n"
            + "\n".join(f"{i}: {lines[i - 1]}" for i in range(lo, hi + 1))
            + "\n```")


RESP = [
    "`config\\custom.tex` lines 153-163 (pagestyle/fancyhdr defaults) and 931-942 (`\\maketitle` + `\\thispagestyle{...}` first-page branch)",
    "`config\\code-fence-runner.lua` lines 1382-1427 (`render_latex_unv` preamble hoist) and 2397-2412 (`add_latex_preamble`)",
    "`config\\markdown-normalizer.lua` lines 3270-3309 (`page-layout` mapping) and 3312-3324 (`title-rule`)",
    "`compile.bat` lines 222-237 (engine args / template selection)",
    "`Agent\\workflow.md` §11.2d / §11.4 — `latex_unv` and A4 nodes",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields",
]


def fp_body(header_left="Physics 401: FP", title="FP Default", title_rule=None, page_layout=None) -> str:
    lines = ["```yaml", f'title: "{title}"', 'author: "tests"', f'header-left: "{header_left}"']
    if title_rule is not None:
        lines.append(f"title-rule: {str(title_rule).lower()}")
    if page_layout is not None:
        lines.append(f"page-layout: {page_layout}")
    lines += ["```", "", f"### {title}", "", "Body text for the first-page control fixture."]
    return "\n".join(lines) + "\n"


d, p, tex_text, log_text = filter_case(
    "FP_01_default_firstpage_fancy", "§11 A4 first page (default layout)",
    fp_body(),
    "first-page style resolution for default A4 layout",
    checks=[
        r"\\pagestyle\{fancy\}",
        r"\\thispagestyle\{fancy\}",
        r"\\lhead\{Physics 401: FP\}",
        r"\\makeatletter\\@namedef\{headrulewidth\}\{0pt\}\\makeatother",
    ],
    not_checks=[
        r"\$if\(whiteboard_layout\)",
        r"\\thispagestyle\{empty\}",
        r"\\rhead\{\\thepage\}",
    ],
    responsible=RESP,
)

d, p, tex_text, log_text = filter_case(
    "FP_03_whiteboard_firstpage_empty", "§11 A4 first page (whiteboard layout)",
    fp_body(page_layout="whiteboard"),
    "first-page style when page-layout: whiteboard",
    checks=[
        r"\\thispagestyle\{empty\}",
    ],
    not_checks=[
        r"\\thispagestyle\{fancy\}",
    ],
    responsible=RESP,
)

d, p, tex_text, log_text = filter_case(
    "FP_04_headerleft_titlerule_controllable", "§11 A4 first page (user metadata controls)",
    fp_body(header_left="Physics 401: QFT", title_rule=False),
    "header-left and title-rule metadata controls over first-page chrome",
    checks=[
        r"\\lhead\{Physics 401: QFT\}",
        r"\\maketitle",
    ],
    not_checks=[
        r"\\hrule",
    ],
    responsible=RESP,
)

print("first_page_controls_tests done.")
