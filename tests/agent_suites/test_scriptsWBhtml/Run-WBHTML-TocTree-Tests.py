from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

import base64
import gzip
import json
import re

append("## WHITEBOARD_HTML — TOC / TREE VIEW / JUMP-LINKS FOR MD, CODE FENCES, LATEX-SVG")

SOURCE_FILES = CONFIG_DIR  # inside root; line ranges quoted below from the refreshed Agent copies


def quote(path, start, end, lang):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    body = "\n".join(f"{i}: {lines[i-1]}" for i in range(start, min(end, len(lines)) + 1))
    return f"**`{path.relative_to(REPO)}` lines {start}-{end}:**\n```{lang}\n{body}\n```"


append("### Source evidence (line-by-line, from refreshed `Agent\\config` copies)\n")
append(quote(SOURCE_FILES / "graph-markdown-extractor.lua", 344, 376, "lua"))
append(quote(SOURCE_FILES / "graph-markdown-extractor.lua", 641, 682, "lua"))
append(quote(SOURCE_FILES / "markmap" / "build-graph.js", 38, 95, "javascript"))
append(quote(SOURCE_FILES / "markmap" / "build-graph.js", 163, 179, "javascript"))
append(quote(SOURCE_FILES / "html-collapsible-boxes.lua", 508, 576, "lua"))
append(quote(SOURCE_FILES / "wb-viewer.js", 1729, 1788, "javascript"))
append(quote(SOURCE_FILES / "wb-viewer.js", 1994, 2007, "javascript"))
append(quote(SOURCE_FILES / "wb-viewer.js", 2395, 2406, "javascript"))

RESPONSIBLE = [
    "`config\\graph-markdown-extractor.lua` — emits `wb-mm-node` spans and `data-wb-j*` jump metadata for headings, code fences and latex-SVG bodies",
    "`config\\markmap\\build-graph.js` — decompresses payload format `{v:2,gz,stats}` and copies jump metadata into `node.payload.wb`",
    "`config\\html-collapsible-boxes.lua` — injects `#wbTocDrawer`, `#btnToggleToc`, `#wbGraphData`, `#wbGraphWorkspace`, `#btnGraphJumpSelected`",
    "`config\\wb-viewer.js` — builds/jumps via `wb-mm-jump`, `resolveWhiteboardTarget`, `jumpToNote`, and SVG jump buttons",
    "`compile.bat` — reference HTML branch; not invoked by the harness's direct full-compile path here",
]

META = """```yaml
title: TOC Tree Test
page-layout: whiteboard_html
```

"""


def decode_graph(h):
    m = re.search(r'<script type="application/json" id="wbGraphData"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        return None, []
    payload = json.loads(m.group(1))
    tree = json.loads(gzip.decompress(base64.b64decode(payload["gz"])).decode("utf-8"))
    wbs = []

    def walk(n):
        if isinstance(n, dict):
            wb = (n.get("payload") or {}).get("wb")
            if wb:
                wbs.append((n.get("content", ""), wb))
            for c in n.get("children", []) or []:
                walk(c)

    walk(tree)
    return payload, wbs


# ---------- normal markdown headings feed TOC + tree ----------
notes = []

def normal_checks(h):
    data, wbs = decode_graph(h)
    heading_wbs = [w for _, w in wbs if w.get("jtype") == "h"]
    notes.append(f"graph payload version={data.get('v') if data else 'NONE'}, nodes_with_wb={len(wbs)}, heading_jumps={len(heading_wbs)}")
    notes.append("heading jump titles: " + ", ".join(repr(w.get("jtitle")) for _, w in wbs if w.get("jtype") == "h")[:500])
    return len(heading_wbs) >= 2


html_case(
    "TOC_normal_md", "§14 H11-H16 + §14.3 TOC/tree injection",
    META + "# Alpha Heading\n\nParagraph one.\n\n## Beta Heading\n\nParagraph two.\n",
    "normal Markdown headings become TOC entries and tree nodes with jump metadata",
    html_checks=[
        r'id="wbTocDrawer"', r"btnToggleToc", r'id="wbTocList"',
        r'id="wbGraphData"', r"btnToggleGraph", r'id="wbGraphWorkspace"',
        r'id="btnGraphJumpSelected"', r"Jump to Note",
    ],
    html_fn=lambda h, log, new: normal_checks(h),
    log_not_checks=[r"Markmap tree build failed"],
    responsible=RESPONSIBLE,
    report_extras=notes,
)

# ---------- code fences in tree ----------
code_notes = []

def code_checks(h):
    data, wbs = decode_graph(h)
    code_wbs = [w for _, w in wbs if w.get("jitem") == "code"]
    contents = " ".join(c for c, _ in wbs)
    code_notes.append(f"code jump nodes={len(code_wbs)}; payload sample={json.dumps(code_wbs[:3])[:600]}")
    code_notes.append("tree contains [python_code]: " + str("[python_code]" in contents))
    return len(code_wbs) >= 1 and "[python_code]" in contents


html_case(
    "TREE_code_fences", "§14.5 `[<lang>_code]` graph nodes + jump metadata",
    META + "# Code Section\n\n```python run=false caption=PyBlock\nprint(\"TREE_CODE_MARKER\")\n```\n\n```text\nplain line\n```\n",
    "code fences appear as tree leaf nodes with jitem=code and caption snippet",
    html_checks=[r'id="wbGraphData"', r"btnToggleGraph", r"floatingToolbar"],
    html_fn=lambda h, log, new: code_checks(h),
    responsible=RESPONSIBLE,
    report_extras=code_notes,
)

# ---------- latex -> SVG in tree ----------
svg_notes = []

def svg_checks(h):
    data, wbs = decode_graph(h)
    diag_wbs = [w for _, w in wbs if w.get("jitem") == "diag"]
    contents = " ".join(c for c, _ in wbs)
    svg_notes.append(f"diag jump nodes={len(diag_wbs)}; sample={json.dumps(diag_wbs[:2])[:600]}")
    svg_notes.append("tree has wb-latex-svg/latex_svg: " + str(("wb-latex-svg" in contents or "[latex_svg]" in contents)))
    return (len(diag_wbs) >= 1 and ("wb-latex-svg" in contents or "[latex_svg]" in contents)
            and 'alt="wb-latex-svg"' in h)


html_case(
    "TREE_latex_svg", "§14.5 latex/latex_unv SVG safety-net graph nodes",
    META + "# SVG Section\n\n```latex\n\\begin{tikzpicture}\n\\draw (0,0)--(1,1);\n\\end{tikzpicture}\n```\n",
    "latex-to-SVG snippets become tree leaf nodes with jitem=diag and wb-latex-svg image",
    html_checks=[r'aria-label="wb-latex-svg"', r'id="wbGraphData"', r"wb-mm-jump-svg"],
    html_fn=lambda h, log, new: svg_checks(h),
    responsible=RESPONSIBLE,
    report_extras=svg_notes,
)

# ---------- jump-to-notes links in the tree ----------
jump_notes = []

def jump_checks(h):
    data, wbs = decode_graph(h)
    typed = [w for _, w in wbs if w.get("jtype") in ("h", "box", "top")]
    with_ids = [w for w in typed if w.get("jid")]
    with_titles = [w for w in typed if w.get("jtitle")]
    jump_notes.append(f"typed jump nodes={len(typed)}, with jid={len(with_ids)}, with jtitle={len(with_titles)}")
    jump_notes.append("viewer jump helpers in HTML: " + str(all(k in h for k in [
        "function jumpToNote", "function resolveWhiteboardTarget", "btnGraphJumpSelected", "wb-mm-jump-svg"
    ])))
    return len(with_titles) >= 2 and all(k in h for k in [
        "function jumpToNote", "function resolveWhiteboardTarget", "btnGraphJumpSelected"
    ])


html_case(
    "TREE_jump_to_notes", "§14.6 wb-mm-jump / btnGraphJumpSelected",
    META + "# Jump Root\n\n```marginbox title=JumpBox\nInside box.\n\n### Inner Heading\n\nInner body.\n```\n\nAfter box.\n",
    "tree nodes carry resolvable jtype/jtitle/janc metadata and viewer has jump-to-notes code",
    html_checks=[r'id="wbGraphData"', r"btnToggleGraph", r"btnGraphJumpSelected", r"Jump to Note"],
    html_fn=lambda h, log, new: jump_checks(h),
    responsible=RESPONSIBLE,
    report_extras=jump_notes,
)

print("WBHTML TOC/tree tests done.")
