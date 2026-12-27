from pathlib import Path
from uuid import uuid4
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## NODE 3 — GENERAL DEEP whiteboard_html end-to-end probe")

BASE_META = "```yaml\ntitle: Deep WB HTML\npage-layout: whiteboard_html\nhtml-assets: offline\n%s\n```\n\n"

html_case(
    "NH3_general_deep_end_to_end", "§14 general deep whiteboard_html end-to-end probe",
    BASE_META % "" + "# Deep WB HTML\n\nIntro with inline $x^2$ math and display:\n\n$$E = mc^2$.\n\n## Section Two\n\nProse with **bold**.\n\n### Deep Box\n\n```marginbox title=DeepBox\nDeep box body text.\n```\n\n```html title=DeepCard\n<p>DEEPMARKER</p>\n```\n",
    "deep general whiteboard_html build: math + box + html card + headings + toolbar",
    html_checks=[
        r"Deep WB HTML",
        r"<strong>bold</strong>",
        r"MathJax",
        r"wb-html-card",
        r"Deep Box",
        r'id="wbGraphData"',
        r"floatingToolbar",
    ],
    log_checks=[
        r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written",
        r"CONVERSION COMPLETED",
        r"HTML: ",
    ],
    log_not_checks=[r"HTML CREATION FAILED"],
    expect_exit=0,
    expect_html=True,
    responsible=[
        "`compile.bat` lines 356-408 (HTML branch, pandoc -f latex -t html5)",
        "`config\\markdown-normalizer.lua` lines 3270-3309 (page-layout mapping)",
        "`config\\code-fence-runner.lua` lines 1382-1427 (latex_unv hoist), 1990-2060 (html fence)",
        "`config\\html-collapsible-boxes.lua` lines 130-175 (wb-html-b64 blob), 346+ (wbhtmlembed div)",
        "`config\\tex-to-html-preprocessor.lua` (SVG safety net)",
        "`config\\graph-markdown-extractor.lua` + `config\\markmap\\build-graph.js` (tree view)",
        "`config\\wb-viewer.js` + `config\\latex.css` (final HTML assembly)",
        "`Agent\\workflow.md` §14 — whiteboard_html flowchart node",
    ],
)


print("WBHTML general deep tests done.")
