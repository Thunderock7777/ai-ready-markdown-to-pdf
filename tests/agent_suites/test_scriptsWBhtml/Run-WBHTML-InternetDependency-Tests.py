from pathlib import Path
from uuid import uuid4
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## NODE 3 — offline vs cdn internet dependency (mathjax + html card)")

BASE_META = "```yaml\ntitle: Net Dep\npage-layout: whiteboard_html\n%s\n```\n\n"

html_case(
    "NH3_mathjax_offline_inline", "§14 H19/H20 MathJax inlined in offline whiteboard HTML",
    BASE_META % "" + "# MathNet\n\nInline $x^2$ display math.\n\n$$a^2+b^2=c^2$$\n\n```html title=NetCard\n<p>CARD_MARKER</p>\n```\n",
    "offline: MathJax inlined via --embed-resources; no external script src; html card base64 self-contained",
    html_checks=[
        r"window\.MathJax\s*=\s*\{",
        r"MathJax",
        r"wb-html-card",
        r"wb-html-b64",
        r"Q0FSRF9NQVJLRVI",
    ],
    html_not_checks=[
        r"<script src=[^>]*https://cdn",
        r"data-wb-assets=\"cdn\"",
    ],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
    responsible=[
        "`compile.bat` lines 368-370 (HTML_ASSETS_CDN detection) and 395-398 (pandoc --mathjax/--embed-resources)",
        "`config\\markdown-normalizer.lua` lines 3292-3305 (html-assets / html-cdn-base mapping)",
        "`config\\html-collapsible-boxes.lua` lines 211-232, 362-390, 473-495, 516-619 (CDN vs offline assembly)",
        "`config\\custom.tex` lines 98-101 (HTML_ASSETS / HTML_CDN_BASE markers)",
        "`Agent\\workflow.md` §14 — whiteboard_html flowchart node",
    ],
)

html_case(
    "NH3_mathjax_cdn_external", "§14 H19/H20 MathJax external (cdn) whiteboard HTML",
    BASE_META % "html-assets: cdn\nhtml-cdn-base: https://example.com/wb/" + "# MathNet\n\nInline $x^2$\n\n```html title=NetCard\n<p>CARD_MARKER</p>\n```\n",
    "cdn: MathJax external script src + viewer css/js from CDN; internet required",
    html_checks=[
        r"MathJax",
        r"https://cdn\.jsdelivr\.net/npm/mathjax@3/es5/tex-svg-full\.js",
        r'<script id="wbCdnViewerJs"',
        r"data-wb-assets=\"cdn\"",
    ],
    html_not_checks=[
        r"<script src=[^>]*https://cdn",
    ],
    log_checks=[r"\[tex-to-html-preprocessor\] Preprocessed LaTeX written"],
)

def blob_check(h, log_text, new_svgs):
    i = h.find('<script type="text/plain" class="wb-html-b64"')
    if i < 0:
        return False
    gt = h.find(">", i)
    end = h.find("</script>", gt)
    if gt < 0 or end < 0:
        return False
    import base64 as _b64
    raw = _b64.b64decode(h[gt + 1:end].strip()).decode("utf-8", "replace")
    ok = True
    for pat, expect in [
        ("BLOBBREMOTEMARKER", True),
        ("https://example.com/remote.png", True),
        ("data:image/png;base64", True),
    ]:
        present = pat in raw
        if present != expect:
            ok = False
    return ok


html_case(
    "NH3_html_blob_remote_img", "§14 H20 html fence blob: remote img vs local inline",
    BASE_META % "" + "# Blob Remote\n\n```html title=BlobRemote\n<p>BLOBBREMOTEMARKER</p>\n<img src=\"https://example.com/remote.png\">\n<img src=\"diagram.png\">\n```\n",
    "html fence blob: remote img preserved (external -> internet needed); local img inlined",
    assets={"diagram.png": "x"},
    html_checks=[
        r"wb-html-card",
        r"wb-html-b64",
    ],
    html_fn=blob_check,
)

print("WBHTML internet dependency tests done.")
