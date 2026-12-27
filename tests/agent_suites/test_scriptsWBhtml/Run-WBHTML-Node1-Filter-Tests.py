from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## NODE 1 — custom fence syntax -> standard Markdown/LaTeX (first Pandoc pass)")

BASE = [
    r"WHITEBOARD_HTML_LAYOUT",
    r"% HTML_BOX_MODE: popup",
    r"% HTML_ASSETS: offline",
]

filter_case(
    "NH1_default_markers", "§14 H1/H4 - apply_page_layout whiteboard_html",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\n```\n\n# Heading\n\nBody.\n",
    "whiteboard_html sets layout+HTML markers; width NOT calculated unconditionally",
    checks=BASE,
    not_checks=[r"% WHITEBOARD_WIDTH:", r"a4paper", r"\\pagestyle\{fancy\}", r"WHITEBOARD_WIDTH_MAX_REACHED"],
    report_extras=["Verified source: apply_page_layout calls calculate_whiteboard_width only for html-box-mode=inline or when page-width/whiteboard-width is present."],
)

filter_case(
    "NH1_inline_box_mode_triggers_width", "§14 H2 - html-box-mode=inline -> width calc",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\nhtml-box-mode: inline\n```\n\n# Heading\n\nBody.\n",
    "inline box mode triggers calculate_whiteboard_width -> WHITEBOARD_WIDTH: 11.00in",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"% HTML_BOX_MODE: inline", r"% WHITEBOARD_WIDTH: 11\.00in", r"paperwidth=11\.00in"],
)

filter_case(
    "NH1_popup_page_width_triggers_width", "§14 H2 - page-width triggers width calc under popup",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\npage-width: 20in\n```\n\n# Heading\n\nBody.\n",
    "popup + explicit page-width still triggers width calc -> 20.00in",
    checks=[r"% HTML_BOX_MODE: popup", r"% WHITEBOARD_WIDTH: 20\.00in", r"paperwidth=20\.00in"],
)

filter_case(
    "NH1_cdn_assets_and_base", "§14 H1/H4 - html-assets cdn + html-cdn-base trim",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\nhtml-assets: cdn\nhtml-cdn-base: https://example.com/wb/\n```\n\n# Heading\n\nBody.\n",
    "cdn mode markers; trailing slash trimmed from base; no WHITEBOARD_WIDTH",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"% HTML_ASSETS: cdn", r"% HTML_CDN_BASE: https://example\.com/wb\n"],
    not_checks=[r"% WHITEBOARD_WIDTH:", r"%% HTML_ASSETS: offline"],
)

filter_case(
    "NH1_invalid_modes_warn_default", "§14 H1 - invalid html-box-mode/html-assets",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\nhtml-box-mode: nonsense\nhtml-assets: nonsense\n```\n\n# Heading\n\nBody.\n",
    "invalid values warn and fall back to popup/offline",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"% HTML_BOX_MODE: popup", r"% HTML_ASSETS: offline"],
    log_checks=[r"unsupported html-box-mode 'nonsense'; using popup", r"unsupported html-assets 'nonsense'; using offline"],
)

filter_case(
    "NH1_html_fence_wbhtmlembed", "§14.5 code-fence-runner render_html is_whiteboard_html=true",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\n```\n\n```html title=ProbeTitle\n<p>PROBE_INTERACTIVE</p>\n```\n",
    "html fence becomes wbhtmlembed with base64 payload; NOT A4 placeholder",
    checks=[r"\\begin\{wbhtmlembed\}", r"\\end\{wbhtmlembed\}", r"UHJvYmVUaXRsZQ==", r"PHA\+UFJPQkVfSU5URVJBQ1RJVkU8L3A\+"],
    not_checks=[r"\[Interactive HTML"],
    report_extras=["Payload is base64(title)|base64(missing)|base64(err)|inlined|base64(bundled html); UHJvYmVUaXRsZQ== decodes to ProbeTitle."],
)

filter_case(
    "NH1_html_fence_file_asset", "§14.5 inline_html_assets local file",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\n```\n\n```html title=FilePanel\npanel.html\n```\n",
    "html fence whose BODY is a local .html path is resolved and embedded via wbhtmlembed",
    checks=[r"\\begin\{wbhtmlembed\}", r"RmlsZVBhbmVs", r"RklMRV9QQU5F"],
    assets={"panel.html": "<p>FILE_PANEL_MARKER</p>\n"},
    report_extras=["Source: extract_html_file_candidate(el.text) reads the fence BODY (not a file= attribute); payload carries base64 title and inlined file content."],
)

filter_case(
    "NH1_marginbox_fence_standard_latex", "§14.5 pass_box_fences same as A4",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\n```\n\n```marginbox title=BoxTitle\nBox body.\n```\n",
    "custom marginbox fence converted to standard \\begin{marginbox} LaTeX block",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"\\begin\{marginbox\}", r"BoxTitle", r"Box body"],
)

filter_case(
    "NH1_latex_fence_same_as_a4", "§14.5 latex fence rendered not executed",
    "```yaml\ntitle: Node One\npage-layout: whiteboard_html\n```\n\n```latex\n\\usepackage{amssymb}\n$x+1$\n\\begin{center}\nCentered LaTeX.\n\\end{center}\n```\n",
    "latex fence still rendered as raw LaTeX by same filter process as A4",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"\\begin\{center\}", r"Centered LaTeX", r"\\usepackage\{amssymb\}"],
)

filter_case(
    "NH1_whiteboard_pdf_layout_distinct", "§13 vs §14 - page-layout: whiteboard is NOT whiteboard_html",
    "```yaml\ntitle: Node One\npage-layout: whiteboard\n```\n\n# Heading\n\nBody.\n",
    "control: whiteboard PDF layout has WHITEBOARD_WIDTH but no WHITEBOARD_HTML_LAYOUT",
    checks=[r"% WHITEBOARD_WIDTH: 11\.00in", r"\\pagestyle\{empty\}"],
    not_checks=[r"WHITEBOARD_HTML_LAYOUT", r"% HTML_BOX_MODE:", r"% HTML_ASSETS:"],
)

filter_case(
    "NH1_invalid_layout_falls_back_A4", "§11.0/§14 - invalid page-layout -> A4",
    "```yaml\ntitle: Node One\npage-layout: bogus\n```\n\n# Heading\n\nBody.\n",
    "control: unsupported layout stays A4 with no HTML markers",
    checks=[r"a4paper,margin=2\.5cm", r"\\pagestyle\{fancy\}"],
    not_checks=[r"WHITEBOARD_HTML_LAYOUT", r"% HTML_BOX_MODE:", r"% WHITEBOARD_WIDTH:"],
    log_checks=[r"unsupported page-layout 'bogus'; using A4"],
)

print("WBHTML node 1 filter tests done.")
