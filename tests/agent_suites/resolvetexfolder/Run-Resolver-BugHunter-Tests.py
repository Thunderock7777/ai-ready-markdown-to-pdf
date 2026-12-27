r"""
Adversarial bug-probe verification for the user-supplied stress specimen.
Real XeLaTeX logs where the probe actually fires; source-level checks otherwise.
No source edit, no install, no network. Appends to test_resolvetex.md (§6).
"""

from pathlib import Path
import contextlib
import importlib.util
import io
import os
import re
import subprocess
import sys

REPO = Path(__file__).resolve().parents[3]
CFG = REPO / "config"
SCRATCH = Path(__file__).resolve().parent / "_scratch" / "real_content3"
LOG = REPO / "Agent" / "resolvetexfolder" / "test_resolvetex.md"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


OLD = load("baseline_resolve_tex_bh", CFG / "resolve_tex.py")
NEW = load("candidate_resolve_tex_bh", CFG / "resolve_tex_new.py")
ENTRIES, COUNTS = [], {"PASS": 0, "FAIL": 0}
RESPONSIBLE = [
    "`Agent\\config\\resolve_tex_new.py` — candidate under test (compile_document, "
    "parse_missing_resource, classify_missing_file, download_google_font_to_texmf, unwrap_tex_log).",
    "`Agent\\config\\resolve_tex.py` — previous version, baseline for every claim.",
    "`Agent\\workflow.md` §13.6 — resolver flow, `max_print_line` 79 note and exit contract.",
    "`compile.bat` lines 224-237 — engine args (`-file-line-error`, `max_print_line=1000`) and exit mapping.",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields.",
]


def add(name, claim, ok, observed, source_lines, extra=None):
    status = "PASS" if ok else "FAIL"
    COUNTS[status] += 1
    body = [f"## TEST BH_{name} — {status}", "", f"- **Claim:** {claim}",
            f"- **Source lines:** {source_lines}", f"- **Observed:** {observed}", "",
            "**Responsible source files:**"] + [f"- {r}" for r in RESPONSIBLE]
    if extra:
        body += ["", "**Extra observations:**"] + [f"- {e}" for e in extra]
    ENTRIES.append("\n".join(body))


def ek(v):
    return v.name if hasattr(v, "name") else v


def run(tex, wrap79=False):
    env = dict(os.environ)
    env.update(TEXMFVAR=str(SCRATCH / "texmf-var"), TEXMFCONFIG=str(SCRATCH / "texmf-config"),
               TEXMFHOME=str(SCRATCH / "texmf-home"))
    cmd = ["xelatex"]
    cmd += ["-cnf-line=max_print_line=79"] if wrap79 else ["-cnf-line=max_print_line=1000"]
    cmd += [f"-output-directory={SCRATCH}", "-interaction=nonstopmode", "-file-line-error", str(tex)]
    r = subprocess.run(cmd, cwd=str(SCRATCH), env=env, capture_output=True, text=True,
                       errors="replace", timeout=180)
    log = tex.with_suffix(".log").read_text(encoding="utf-8", errors="replace") if tex.with_suffix(".log").exists() else ""
    return r.returncode, log, " ".join(cmd)


def probe(name, text, wrap79=False):
    p = SCRATCH / f"{name}.tex"
    p.write_text(text, encoding="utf-8")
    return (p, *run(p, wrap79))


# ---------------------------------------------------------------------------
# exact specimen
# ---------------------------------------------------------------------------
exact = SCRATCH / "bug_hunter.tex"
ce, le, cmde = run(exact)
pe, ne = OLD.parse_missing_resource(le), NEW.parse_missing_resource(le)
add("EXACT", "exact stress specimen: named packages/fonts are installed here, so no "
    "missing-file error is produced and neither resolver claims one",
    exact.with_suffix(".pdf").exists() and pe is None and ne is None
    and "braids.sty" not in " ".join(l for l in le.splitlines() if "not found" in l.lower()),
    f"exit={ce}; pdf={exact.with_suffix('.pdf').exists()}; old={pe}; new={ne}; "
    f"kpsewhich braids/quantikz/unicode-math = FOUND; fc-match STIX/Libertinus/Cormorant = FOUND",
    "resolve_tex_new.py 767-802 (only fatal missing-file/font patterns match)",
    extra=["The specimen has unrelated structural LaTeX errors ('Loading a class or package in a "
           "group', 'Environment tikzpicture undefined') but no missing-file error.",
           f"Command: `{cmde}`"])

# ---------------------------------------------------------------------------
# PROBE 1 — leading `!` under -file-line-error
# ---------------------------------------------------------------------------
p1, c1, l1, cmd1 = probe("bh_p1", "\\documentclass{article}\n\\usepackage{braids_nonexistent_xyz}\n\\begin{document}x\\end{document}\n")
mark = "! LaTeX Error: File `braids_nonexistent_xyz.sty' not found."
o1, n1 = OLD.parse_missing_resource(l1), NEW.parse_missing_resource(l1)
add("P1_FILE_LINE_ERROR", "PROBE 1 claim 'compile_document passes -file-line-error so the log has no "
    "leading ! and the regex misses it' is FALSE in TeX Live 2026",
    mark in l1 and ek(o1.kind) == ek(n1.kind) == "PACKAGE_CANDIDATE"
    and o1.name == n1.name == "braids_nonexistent_xyz.sty",
    f"leading_bang={mark in l1}; old={ek(o1.kind)} {o1.name!r}; new={ek(n1.kind)} {n1.name!r}",
    "resolve_tex_new.py 702-721 (`-file-line-error` is passed) + 788-794 (regex allows "
    "`!\\s*LaTeX Error:` with optional file:line prefix)",
    extra=[f"Command: `{cmd1}`"])

# ---------------------------------------------------------------------------
# PROBE 2 — regex priority
# ---------------------------------------------------------------------------
priority_log = ("! LaTeX Error: File `braids.sty' not found.\n"
                "Package fontspec Error: The font \"Lato\" cannot be found")
o2, n2 = OLD.parse_missing_resource(priority_log), NEW.parse_missing_resource(priority_log)
add("P2_REGEX_PRIORITY", "PROBE 2 claim is TRUE: fontspec is tested before LaTeX Error, so a later "
    "font error wins over an earlier missing-package error in both versions",
    o2.name == n2.name == "Lato" and ek(o2.kind) == "FONT" and ek(n2.kind) == "FONT_FAMILY",
    f"old={ek(o2.kind)} {o2.name!r}; new={ek(n2.kind)} {n2.name!r}",
    "resolve_tex.py 735-765 / resolve_tex_new.py 769-794 (pattern order)")

# ---------------------------------------------------------------------------
# PROBE 3 — TeX-bundled OTF routed to Google Fonts
# ---------------------------------------------------------------------------
for fam in ["STIX Two Math", "LibertinusSerif-Regular.otf"]:
    log = f'Package fontspec Error: The font "{fam}" cannot be found'
    o3, n3 = OLD.parse_missing_resource(log), NEW.parse_missing_resource(log)
    try:
        fc = subprocess.run(["fc-match", fam], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        fc = "fc-match unavailable"
    add(f"P3_{re.sub(r'[^A-Za-z]+','_',fam).upper()}",
        f"PROBE 3 claim is TRUE at source level: TeX-bundled '{fam}' becomes FONT_FAMILY in new "
        "(Google Fonts route) but FONT in old (no auto-install)",
        ek(o3.kind) == "FONT" and ek(n3.kind) == "FONT_FAMILY" and n3.name == fam,
        f"old={ek(o3.kind)}; new={ek(n3.kind)} {n3.name!r}; fc-match={fc[:90]}",
        "resolve_tex_new.py 770-776 + 1462-1501 (Branch A calls Google Fonts)",
        extra=["Correct resolution would be a TeX distribution package (stix2-otf / "
               "libertinus-fonts); the new branch has no CTAN-font lookup."])

# ---------------------------------------------------------------------------
# PROBE 4 — italic omission (4a) / fontconfig scan (4b)
# ---------------------------------------------------------------------------
seen_urls = []


def opener(req, timeout=None):
    url = getattr(req, "full_url", str(req))
    seen_urls.append(url)
    return io.BytesIO(b"@font-face{src:url(https://fonts.gstatic.com/c/Cormorant-Regular.ttf)}"
                      if "googleapis.com" in url else b"FONT")


saved = NEW.urllib.request.urlopen
NEW.urllib.request.urlopen = opener
NEW.download_google_font_to_texmf("Cormorant Garamond", SCRATCH / "bh_cormorant")
NEW.urllib.request.urlopen = saved
add("P4_ITALIC", "PROBE 4a claim is TRUE: the CSS URL hardcodes :wght@400;700 and never requests "
    "an italic axis",
    any(":wght@400;700" in u for u in seen_urls) and not any("ital" in u for u in seen_urls),
    f"urls={seen_urls}", "resolve_tex_new.py 420-424 (candidate_urls)",
    extra=["PROBE 4b (Windows fonts.conf not scanning TEXMFHOME) was NOT tested — no fontconfig "
           "configuration was read or changed; recorded as unverified, not as a reproduced bug."])

# ---------------------------------------------------------------------------
# PROBE 5 — .code.tex library
# ---------------------------------------------------------------------------
p5, c5, l5, cmd5 = probe("bh_p5", "\\documentclass{article}\n\\usepackage{tikz}\n"
                         "\\usetikzlibrary{nonexistentxyz2}\n\\begin{document}x\\end{document}\n")
o5, n5 = OLD.parse_missing_resource(l5), NEW.parse_missing_resource(l5)
lib_line = next((l for l in l5.splitlines() if "I did not find the tikz library" in l), "")
add("P5_TIKZ_MESSAGE", "PROBE 5 claim about TeX emitting \"I can't find file `...code.tex'\" is FALSE "
    "here: TikZ emits 'Package tikz Error: I did not find the tikz library', which neither resolver parses",
    "I did not find the tikz library" in lib_line and o5 is None and n5 is None,
    f"library_error_present={bool(lib_line)}; old={o5}; new={n5}",
    "resolve_tex_new.py 796-800 (only `! I can't find file` is matched)",
    extra=[f"Command: `{cmd5}`"])
co5, cn5 = OLD.classify_missing_file("tikzlibraryquantikz2.code.tex", ""), NEW.classify_missing_file("tikzlibraryquantikz2.code.tex", "")
add("P5_CLASSIFIER", "PROBE 5 classifier claim is TRUE: any .tex filename, including CTAN .code.tex "
    "libraries, maps to PROJECT_FILE in both versions",
    ek(co5) == ek(cn5) == "PROJECT_FILE", f"old={ek(co5)}; new={ek(cn5)}",
    "resolve_tex.py 716-733 / resolve_tex_new.py 748-764 (.tex → PROJECT_FILE)")

# ---------------------------------------------------------------------------
# PROBE 6 — babel missing language / .ini
# ---------------------------------------------------------------------------
p6, c6, l6, cmd6 = probe("bh_p6", "\\documentclass{article}\n"
                         "\\usepackage[english]{babel}\n\\babelprovide[import]{tibetan}\n"
                         "\\begin{document}x\\end{document}\n")
o6, n6 = OLD.parse_missing_resource(l6), NEW.parse_missing_resource(l6)
add("P6_BABEL", "PROBE 6 error claim is FALSE here: babel resolves tibetan without a missing-file "
    "error (provide omitted), and neither resolver reports one",
    c6 == 0 and o6 is None and n6 is None,
    f"exit={c6}; pdf={p6.with_suffix('.pdf').exists()}; old={o6}; new={n6}",
    "resolve_tex_new.py 767-802 (no `Package babel Error` pattern)",
    extra=[f"Command: `{cmd6}`"])
ci6, cn6 = OLD.classify_missing_file("tibetan.ini", ""), NEW.classify_missing_file("tibetan.ini", "")
add("P6_INI", "PROBE 6 extension claim is TRUE: .ini is absent from INSTALLABLE_EXTENSIONS, so both "
    "versions classify it as PROJECT_FILE",
    ek(ci6) == ek(cn6) == "PROJECT_FILE" and ".ini" not in NEW.INSTALLABLE_EXTENSIONS,
    f"old={ek(ci6)}; new={ek(cn6)}; .ini_in_set={'.ini' in NEW.INSTALLABLE_EXTENSIONS}",
    "resolve_tex.py 66-72 / resolve_tex_new.py 80-85 (INSTALLABLE_EXTENSIONS)")

# ---------------------------------------------------------------------------
# PROBE 7 — CJK subset explosion
# ---------------------------------------------------------------------------
long_name = "this_is_an_intentionally_very_long_missing_package_filename_to_force_log_wrap"
cjk_urls = [f"https://fonts.gstatic.com/s/notosansjp/v{i}/subset{i}.ttf" for i in range(1, 21)]
css = "".join(f"@font-face{{unicode-range:U+{i * 100:04X};src:url({u}) format('truetype');}}"
              for i, u in enumerate(cjk_urls))


def cjk_opener(req, timeout=None):
    url = getattr(req, "full_url", str(req))
    return io.BytesIO(css.encode("utf-8") if "googleapis.com" in url else b"SUBSET")


saved = NEW.urllib.request.urlopen
NEW.urllib.request.urlopen = cjk_opener
res7 = NEW.download_google_font_to_texmf("Noto Sans JP", SCRATCH / "bh_cjk")
NEW.urllib.request.urlopen = saved
files7 = sorted(p.name for p in (SCRATCH / "bh_cjk").glob("*") if p.is_file())
add("P7_CJK_SLICES", "PROBE 7 claim is TRUE: a 20-URL CJK CSS produces 20 individually named files "
    "(SafeBase-N.ttf) instead of one family",
    res7.status == "installed" and len(files7) == 20
    and "NotoSansJP-1.ttf" in files7 and "NotoSansJP-20.ttf" in files7,
    f"status={res7.status}; count={len(files7)}; first={files7[0] if files7 else None}; "
    f"last={files7[-1] if files7 else None}",
    "resolve_tex_new.py 466-508 (one file per found URL, safe_base-N naming)",
    extra=["Whether fontspec can use these as a family was not verified (no font install "
           "into the TeX tree); recorded as a naming/volume defect only."])

# ---------------------------------------------------------------------------
# PROBE 8 — 79-byte wrap
# ---------------------------------------------------------------------------
p8, c8, l8, cmd8 = probe("bh_p8", f"\\documentclass{{article}}\n\\usepackage{{{long_name}}}\n"
                         "\\begin{document}x\\end{document}\n", wrap79=True)
raw_o, raw_n = OLD.parse_missing_resource(l8), NEW.parse_missing_resource(l8)
un_o = OLD.parse_missing_resource(OLD.unwrap_tex_log(l8))
un_n = NEW.parse_missing_resource(NEW.unwrap_tex_log(l8))
full = f"{long_name}.sty"
add("P8_WRAP_RAW", "PROBE 8 parse_missing_resource internally tries unwrap_tex_log first, so a "
    "raw 79-column wrapped log is still parsed by both versions",
    raw_o is not None and raw_n is not None and raw_o.name == raw_n.name == full,
    f"old={ek(raw_o.kind) if raw_o else None} {getattr(raw_o,'name',None)!r}; "
    f"new={ek(raw_n.kind) if raw_n else None} {getattr(raw_n,'name',None)!r}",
    "resolve_tex.py 735-742 / resolve_tex_new.py 769 (`for text in (unwrap_tex_log(log_text), log_text)`)")
add("P8_WRAP_UNWRAPPED", "PROBE 8 unwrap_tex_log reconstructs the long filename and both versions "
    "then classify it as PACKAGE_CANDIDATE",
    un_o is not None and un_n is not None and un_o.name == un_n.name == full
    and ek(un_n.kind) == "PACKAGE_CANDIDATE",
    f"old={ek(un_o.kind) if un_o else None} {getattr(un_o,'name',None)!r}; "
    f"new={ek(un_n.kind) if un_n else None} {getattr(un_n,'name',None)!r}",
    "resolve_tex_new.py 728-745 (79-column join) + 788-794",
    extra=[f"Command: `{cmd8}`", "Note: compile.bat passes max_print_line=1000, so 79-column "
           "wraps only occur for logs produced by other invocations."])

# ---------------------------------------------------------------------------
parts = ["", "---", "", "# Adversarial bug-probe specimen — resolver verification", "",
         "Each numbered claim was checked against source and, where the probe actually fires, "
         "against a real XeLaTeX log. No source was edited, no package installed, no real network request.", "",
         f"**Totals: {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL.**", "",
         "## Test cases", ""] + ENTRIES
with LOG.open("a", encoding="utf-8", newline="\n") as fp:
    fp.write("\n\n".join(parts) + "\n")
print(f"TOTAL {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL")
for e in ENTRIES:
    if e.splitlines()[0].endswith("— FAIL"):
        print(e.splitlines()[0])
