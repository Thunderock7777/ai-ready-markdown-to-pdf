from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WB-Tests.py").read_text(encoding="utf-8"))

append("## WHITEBOARD PDF — VARIABLE WIDTH/HEIGHT MEASUREMENT (full compile.bat -> PDF)")

Y = lambda extra="": "```yaml\ntitle: Height Test\npage-layout: whiteboard\n" + extra + "\n```\n\n"

# Height is measured by 2 XeLaTeX passes: pass 1 paperheight=100in writes \wbSavedHeight
# = \pagetotal; pass 2 uses \wbSavedHeight + 1.2in clamped 3in..98in. Multi-page keeps 100in.
# Grounded pdfinfo values (2026-11-30): 1 line=302.40pt, 20=711.84pt, 100=2445.34pt,
# 300=6779.09pt, 800 lines => 3 pages at 7200pt (100in).

pdf_case(
    "WB_H_basic_rerun", "§13.1/§13.6 wbSavedHeight height loop (2 passes)",
    Y() + "# Heading One\n\nBody line.\n",
    "height loop: pass1 100in -> wbSavedHeight -> pass2 saved+1.2in; width floor 11in=792pt",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and 216 <= h < 400 and p == 1,
    pdf_checks=[r"Heading One", r"Body line"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---", r"PDF   :"],
    report_extras=["Expected page height 3in..400pt (samples: 302.4pt for 1 body line). Confirms saved-height + 1.2in loop, not the 100in first-pass height."],
)

pdf_case(
    "WB_H_twenty_lines", "§13.6 height grows with content",
    Y() + "# H20\n\n" + "\n\n".join("Line %d" % i for i in range(20)),
    "20 body lines -> larger measured height (~711.84pt)",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and 600 < h < 900 and p == 1,
    pdf_checks=[r"H20", r"Line 0", r"Line 19"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

pdf_case(
    "WB_H_hundred_lines", "§13.6 height grows with content (large)",
    Y() + "# H100\n\n" + "\n\n".join("Line %d" % i for i in range(100)),
    "100 body lines -> height ~2445pt, still below 100in",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and 2000 < h < 3000 and p == 1,
    pdf_checks=[r"H100", r"Line 99"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

pdf_case(
    "WB_H_threehundred_lines_near_ceiling", "§13.6 height clamp 98in upper bound",
    Y() + "# H300\n\n" + "\n\n".join("Line %d" % i for i in range(300)),
    "300 lines -> ~6779pt < 7200pt; clamp upper bound not yet hit",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and 6000 < h < 7200 and p == 1,
    pdf_checks=[r"H300", r"Line 299"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

pdf_case(
    "WB_H_multipage_keeps_100in", "§13.1/§13.6 wbTotalPages>1 -> paperheight=100in",
    Y() + "# H800\n\n" + "\n\n".join("Line %d" % i for i in range(800)),
    "multi-page content -> wbTotalPages>1 -> keep 100in (7200pt) height, 3 pages",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and abs(h - 7200) < 2 and p >= 2,
    pdf_checks=[r"H800"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
    report_extras=["Grounded: 800 lines produced 3 pages at 7200pt (100in), confirming the wbTotalPages>1 branch keeps the first-pass height."],
)

pdf_case(
    "WB_H_user_width_20in_geom", "§13.2 width feeds custom.tex geometry",
    Y("whiteboard-width: 20in") + "# Wide\n\nBody.\n",
    "user width 20in -> pdf page width 1440pt; height loop still applied",
    geom_fn=lambda w, h, p: abs(w - 1440) < 1 and h < 7200 and p == 1,
    pdf_checks=[r"Wide", r"Body"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

pdf_case(
    "WB_H_table_width_geom", "§13.2 table-driven width -> PDF geometry",
    Y() + "# Table\n\n| A | B | C | D | E | F | G | H |\n|---|---|---|---|---|---|---|---|\n| " + ("z" * 40) + " | b | c | d | e | f | g | h |\n",
    "8-column table width 14in -> pdf page width 1008pt",
    geom_fn=lambda w, h, p: abs(w - 1008) < 1 and p == 1,
    pdf_checks=[r"Table"],
)

pdf_case(
    "WB_H_clamp_100in_pdf", "§13.2/§13.4 whiteboard_width_max -> compile.bat WB_WIDTH_MAX",
    Y("whiteboard-width: 200in") + "# Clamp\n\nBody.\n",
    "200in request clamped to 100in: pdf page width 7200pt + compile.bat ceiling warning",
    geom_fn=lambda w, h, p: abs(w - 7200) < 1 and p == 1,
    pdf_checks=[r"Clamp"],
    log_checks=[r"Whiteboard width reached maximum ceiling", r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

pdf_case(
    "WB_H_marginbox_height", "§13.5 marginbox + wbSavedHeight guard (same-as-A4 box engine)",
    Y() + "```marginbox title=Box\nBox body.\n```\n\nAfter box.\n",
    "marginbox triggers extra passes; height loop still produces small page",
    geom_fn=lambda w, h, p: abs(w - 792) < 1 and h < 7200 and p == 1,
    pdf_checks=[r"Box", r"Box body", r"After box"],
    log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"],
)

print("WB height/width PDF tests done.")
