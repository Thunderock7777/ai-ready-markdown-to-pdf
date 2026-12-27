from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# This folder's harness default points at the old root log; keep reports in the
# catalogue-designated A4 log instead (like Run-C-Java-Fence-Tests.py does).
TEST_MD = SCRIPTS_DIR / "test.md"

# §11.5b: a flush-left marginbox pasted between indented list items must render
# as a box, and the following list must resume as a real list (not verbatim).
RESPONSIBLE = [
    r"config\markdown-normalizer.lua:1473-1522 (`space_fences`), 1588-1881 (`pass_box_fences`: box fence scan, LIFO pairing, emit loop), 1969-2002 (`clean`) - direct implementer",
    r"config\markdown-normalizer.lua:2851-2960 (`is_box_div` / `div_fix`) - turns the `.marginbox` Div into `\begin{marginbox}`",
    r"config\custom.tex:606-680,671 (`\DeclareDocumentEnvironment{marginbox}`) - rendered environment",
    r"config\code-fence-runner.lua:2383-2411 (`process_code_block`) - leaves fenced Divs to the normalizer; downstream consumer",
    r'compile.bat:249 (`findstr /C:"\begin{marginbox}"`) - extra XeLaTeX passes for boxes; downstream consumer',
]

ordered_body = (
    "- **B. Worked Problems:**\n"
    "    1. First item.\n"
    "    2. Second item.\n"
    "```marginbox title=Test\n"
    "Box body.\n"
    "```\n"
    "    3. Third item.\n"
    "       - sub point.\n"
    "    4. Fourth item."
)

filter_case(
    "marginbox_list_resume_ordered",
    "§11.5b pass_box_fences emit-loop / ordered-list resume",
    ordered_body,
    feature="flush-left marginbox between indented ordered items; tail must resume as list",
    checks=[
        r"\\begin\{marginbox\}", "Box body",
        r"\\end\{itemize\}", r"\\begin\{enumerate\}",
        r"\\setcounter\{enumi\}\{2\}", "Third item", "Fourth item", "sub point",
    ],
    not_checks=[r"\\begin\{verbatim\}", r"MD2PDF.{0,6}LIST.{0,6}RESUME"],
    responsible=RESPONSIBLE,
    report_extras=[
        "Current design: the flush-left marginbox is emitted between the two list blocks (not spliced back into the parent itemize); Pandoc resumes the ordered list with `\\setcounter{enumi}{2}` and no `\\begin{verbatim}`.",
    ],
)

bullet_body = (
    "- Outer bullet\n"
    "    - inner one\n"
    "```marginbox\n"
    "Box body.\n"
    "```\n"
    "    - inner two\n"
    "- Next top bullet"
)

filter_case(
    "marginbox_list_resume_bullet",
    "§11.5b pass_box_fences emit-loop / bullet-list resume",
    bullet_body,
    feature="flush-left marginbox between indented bullet items; tail must resume as list",
    checks=[r"\\begin\{marginbox\}", "Box body", r"\\begin\{itemize\}", "inner two", "Next top bullet"],
    not_checks=[r"\\begin\{verbatim\}", r"MD2PDF.{0,6}LIST.{0,6}RESUME"],
    responsible=RESPONSIBLE,
    report_extras=[
        "Checks the same sentinel/splice path with `-` markers so any list type is covered.",
    ],
)

print("A4 marginbox list-resume tests done.")
