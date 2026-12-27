from pathlib import Path
from uuid import uuid4
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## NODES 2 & 3 — SVG safety-net + graph pass + final HTML assembly")

BASE_META = "```yaml\ntitle: Node Two Three\npage-layout: whiteboard_html\n%s\n```\n\n"


# ---------------- NODE 2: preprocessor + graph + final pandoc ----------------

html_case(
    "NH2_offline_no_pdf", "§14 H5/H7/H20 - HTML branch skips XeLaTeX/PDF",
    BASE_META % "" + "# HTML Heading\n\nProse with **bold**.\n",
    "full compile produces HTML only; no PDF, no error-annotator, no resolve_tex",
    html_checks=[r"HTML Heading", r"<strong>bold</strong>", r"wbGraphData", r"floatingToolbar"],
    log_checks=[r"CREATING HTML", r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written", r"HTML:"],
    log_not_checks=[r"CREATING PDF", r"XeLaTeX pass", r"error recovery", r"Compilation Attempt", r"HTML CREATION FAILED"],
    report_extras=["Verified source: compile.bat findstr WHITEBOARD_HTML_LAYOUT -> goto CREATE_HTML before XeLaTeX; no :REPORT / error-annotator / resolve_tex.py in HTML branch."],
)

html_case(
    "NH2_svg_snippet_cached", "§14.1/§14.5 render_snippet_to_svg via xelatex+dvisvgm",
    BASE_META % "" + "# SVG Test\n\n```htmlsvg\n\\begin{tikzpicture}\n\\draw (0,0)--(1.234,0." + f"{int(uuid4().hex[:8], 16):08d}" + ");\n\\end{tikzpicture}\n```\n",
    "MathJax-incompatible htmlsvg rendered to cached SVG and embedded before final HTML conversion",
    html_checks=[r'aria-label="wb-latex-svg"', r"data:image/svg\+xml;base64,"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    html_fn=lambda h, log, new: new >= 1,
    report_extras=["NEW cached svg_*.svg file counted from compile.bat's forced MD2PDF_CACHE (repo md2pdf_cache). SVG is inserted as \\includegraphics[alt=wb-latex-svg]{...} in HTML_TEX BEFORE pandoc -f latex -t html5; offline --embed-resources turns it into a base64 data URI."],
)

html_case(
    "NH2_mathjax_display", "§14 H20/H19 --mathjax=tex-svg-full.js",
    BASE_META % "" + "# Math Test\n\nInline $x^2$ and display:\n\n$$a^2+b^2=c^2$$\n",
    "math converted by Pandoc HTML5 writer with MathJax (tex-svg-full.js)",
    html_checks=[r"MathJax_Display", r"MathJax"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

html_case(
    "NH2_graph_payload_offline", "§14 H11-H16 graph pass + build-graph.js offline vendor",
    BASE_META % "" + "# One\n\n## Two\n\n### Three\n\nBody.\n",
    "graph-only Pandoc pass + node build-graph.js produces payload and offline vendor bundle",
    html_checks=[r'id="wbGraphData"', r'data-wb-assets="offline"', r"btnToggleGraph", r'id="wbVendorGz"', r"wbTocDrawer"],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    report_extras=["Vendor bundle only in offline mode (compile.bat passes GRAPH_VENDOR to build-graph.js)."],
)

html_case(
    "NH2_cdn_graph_no_vendor", "§14 H13/H14/H19 cdn graph payload",
    BASE_META % "html-assets: cdn\nhtml-cdn-base: https://example.com/wb/" + "# One\n\n## Two\n\nBody.\n",
    "cdn mode builds graph payload without vendor bundle",
    html_checks=[r'id="wbGraphData"', r'data-wb-assets="cdn"', r"btnToggleGraph"],
    html_not_checks=[r'id="wbVendorGz"'],
    log_not_checks=[r"Markmap tree build failed"],
)


# ---------------- NODE 3: final HTML assembly ----------------

html_case(
    "NH3_offline_embed_assets", "§14 H20 - offline --embed-resources --css=latex.css + inline viewer",
    BASE_META % "" + "# Offline Assets\n\nBody.\n",
    "offline: latex.css embedded as <style>, wb-viewer.js inline, no CDN viewer tag",
    html_checks=[r"@font-face", r"Latin Modern", r"__wbViewerLoaded", r"floatingToolbar", r'data-wb-box-mode="popup"'],
    html_not_checks=[r'id="wbCdnViewerJs"'],
    report_extras=["Grounded: offline HTML has ~52k CSS chars from latex.css vs ~3.8k in CDN mode; compile.bat offline branch only passes --css/--embed-resources."],
)

html_case(
    "NH3_cdn_viewer_script", "§14 H19 - cdn wb-viewer.js tag + offline banner",
    BASE_META % "html-assets: cdn\nhtml-cdn-base: https://example.com/wb/" + "# CDN Viewer\n\nBody.\n",
    "cdn: wb-viewer.js loaded from base URL; CSS not embedded; offline-banner hooks present",
    html_checks=[r'<script id="wbCdnViewerJs"', r"https://example\.com/wb/config/wb-viewer\.js", r"__wbCdnViewerErr", r'data-wb-assets="cdn"'],
    html_not_checks=[r"@font-face", r"Latin Modern", r'id="wbVendorGz"'],
)

html_case(
    "NH3_html_embed_card", "§14.5 transform_html_embed wbhtmlembed -> HTML card",
    BASE_META % "" + "```html title=InteractiveCard\n<p>CARD_MARKER</p>\n```\n",
    "wbhtmlembed becomes wb-html-card with base64 payload and new-tab launcher",
    html_checks=[r"wb-html-card", r"wb-html-b64", r"wb-html-launch", r"Q0FSRF9NQVJLRVI"],
    report_extras=["CARD_MARKER is base64-encoded in <script class=\"wb-html-b64\">; literal text is not expected."],
)

html_case(
    "NH3_box_details_popup", "§14.3 html-collapsible-boxes marginbox -> <details>",
    BASE_META % "" + "```marginbox title=BoxTitle\nBox body.\n```\n",
    "popup box mode: marginbox rendered as <details> with header summary and modal hooks",
    html_checks=[r"<details class=\"marginbox\"", r'id="wb-box-1"', r"BoxTitle", r"Box body", r'data-wb-box-mode="popup"', r"wb-box-modal"],
)

html_case(
    "NH3_box_mode_inline", "§14 html-box-mode inline marker in final HTML",
    BASE_META % "html-box-mode: inline" + "```marginbox title=InlineBox\nInline body.\n```\n",
    "inline box mode marker reaches final HTML; box still collapsible",
    html_checks=[r'data-wb-box-mode="inline"', r"<details class=\"marginbox\"", r"InlineBox", r"Inline body"],
)

html_case(
    "NH3_width_clamp_100in", "§14 H2 width clamp -> WHITEBOARD_WIDTH_MAX_REACHED",
    BASE_META % "whiteboard-width: 200in" + "# Clamp\n\nBody.\n",
    "width clamped to 100in; warning logged twice (first pass + graph pass); HTML still produced",
    html_checks=[r"Clamp", r"floatingToolbar"],
    log_checks=[r"whiteboard width reached 100in ceiling; clamped to 100in"],
    report_extras=["Doc discrepancy: workflow §14 flowchart says WB_WIDTH_MAX note at end; observed compile.bat HTML branch does NOT print a NOTE line (only the normalizer warning). Recorded, not asserted."],
)

print("WBHTML node 2/3 tests done.")
