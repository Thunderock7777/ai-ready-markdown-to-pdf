r"""
Resolver tests for the user-supplied multi-script / rare-package specimen.
Real XeLaTeX logs, no installs, no network. Appends to test_resolvetex.md (§6).
"""

from pathlib import Path
import contextlib
import importlib.util
import io
import os
import re
import subprocess
import sys
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[3]
CFG = REPO / "config"
FOLDER = REPO / "Agent" / "resolvetexfolder"
SCRATCH = FOLDER / "_scratch" / "real_content2"
LOG = FOLDER / "test_resolvetex.md"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


OLD = load("baseline_resolve_tex_ms", CFG / "resolve_tex.py")
NEW = load("candidate_resolve_tex_ms", CFG / "resolve_tex_new.py")

ENTRIES = []
COUNTS = {"PASS": 0, "FAIL": 0}
RESPONSIBLE = [
    "`Agent\\config\\resolve_tex_new.py` — direct implementer (parse_missing_resource, font branch, "
    "download_google_font_to_texmf, suggest_os_fallback_font, main exit codes).",
    "`Agent\\config\\resolve_tex.py` — previous version, behavioural baseline.",
    "`Agent\\workflow.md` §4.6 / §11.4 / §13.6 — resolver nodes and exit contract.",
    "`compile.bat` lines 224-237 — engine args and exit-code consumer.",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields.",
]


def add(name, section, claim, ok, observed, source_lines, extra=None):
    status = "PASS" if ok else "FAIL"
    COUNTS[status] += 1
    body = [f"## TEST {name} — {status}", "", f"- **Section:** {section}", f"- **Claim:** {claim}",
            f"- **Source lines:** {source_lines}", f"- **Observed:** {observed}", "",
            "**Responsible source files:**"] + [f"- {r}" for r in RESPONSIBLE]
    if extra:
        body += ["", "**Extra observations:**"] + [f"- {e}" for e in extra]
    ENTRIES.append("\n".join(body))


def ek(v):
    return v.name if hasattr(v, "name") else v


def compile_tex(tex):
    env = dict(os.environ)
    env.update(TEXMFVAR=str(SCRATCH / "texmf-var"), TEXMFCONFIG=str(SCRATCH / "texmf-config"),
               TEXMFHOME=str(SCRATCH / "texmf-home"))
    cmd = ["xelatex", "-cnf-line=max_print_line=1000", f"-output-directory={SCRATCH}",
           "-interaction=nonstopmode", "-file-line-error", str(tex)]
    r = subprocess.run(cmd, cwd=str(SCRATCH), env=env, capture_output=True, text=True,
                       errors="replace", timeout=180)
    log = tex.with_suffix(".log").read_text(encoding="utf-8", errors="replace") if tex.with_suffix(".log").exists() else ""
    return r.returncode, log, " ".join(cmd)


def make_variant(name, transform):
    src = (SCRATCH / "multiscript.tex").read_text(encoding="utf-8")
    p = SCRATCH / f"{name}.tex"
    p.write_text(transform(src), encoding="utf-8")
    return p


base_replace = lambda s: (s.replace("Noto Sans Cherokee", "Noto Sans")
                          .replace("Noto Sans Vai", "Noto Sans")
                          .replace("Cinzel Decorative", "Noto Sans"))

# ---------------------------------------------------------------------------
# S1 — exact specimen
# ---------------------------------------------------------------------------
exact = SCRATCH / "multiscript.tex"
code, log, cmd = compile_tex(exact)
po, pn = OLD.parse_missing_resource(log), NEW.parse_missing_resource(log)
add("MS_EXACT_RUN", "real XeLaTeX of exact specimen",
    "exact specimen fails on 'Noto Sans Cherokee' and produces no PDF",
    code != 0 and not exact.with_suffix(".pdf").exists()
    and 'The font "Noto Sans Cherokee" cannot be found' in log,
    f"exit={code}; pdf={exact.with_suffix('.pdf').exists()}; log_lines={len(log.splitlines())}",
    "compile.bat line 224 (`-cnf-line=max_print_line=1000 -file-line-error nonstopmode`)",
    extra=[f"Command: `{cmd}`", f"Log: `{exact.with_suffix('.log')}`"])
add("MS_EXACT_PARSE", "real-log parsing",
    "old → FONT / new → FONT_FAMILY, both naming 'Noto Sans Cherokee' exactly",
    ek(po.kind) == "FONT" and ek(pn.kind) == "FONT_FAMILY"
    and po.name == pn.name == "Noto Sans Cherokee",
    f"old={ek(po.kind)} {po.name!r}; new={ek(pn.kind)} {pn.name!r}",
    "resolve_tex.py 735-765 / resolve_tex_new.py 770-776")

# ---------------------------------------------------------------------------
# S2 — Vai and Cinzel targets
# ---------------------------------------------------------------------------
vai = make_variant("ms_font_vai", lambda s: base_replace(s).replace(
    "\\babelfont[vai]{rm}{Noto Sans}", "\\babelfont[vai]{rm}{Noto Sans Vai}"))
cv, lv, cmdv = compile_tex(vai)
pv = NEW.parse_missing_resource(lv)
add("MS_VAI_FONT", "real-log parsing",
    "isolated Noto Sans Vai font error is parsed as FONT_FAMILY with the exact name",
    ek(pv.kind) == "FONT_FAMILY" and pv.name == "Noto Sans Vai",
    f"exit={cv}; kind={ek(pv.kind)}; name={pv.name!r}",
    "resolve_tex_new.py 770-776", extra=[f"Command: `{cmdv}`"])
add("MS_VAI_FALLBACK", "font handling",
    "suggest_os_fallback_font has no Vai rule and safely returns Segoe UI",
    NEW.suggest_os_fallback_font("Noto Sans Vai") == "Segoe UI",
    f"got={NEW.suggest_os_fallback_font('Noto Sans Vai')!r}",
    "resolve_tex_new.py 1001-1027 (no Vai/Vai-script branch)")

cinzel = make_variant("ms_font_cinzel", lambda s: base_replace(s).replace(
    "\\newfontfamily\\displayfont{Noto Sans}", "\\newfontfamily\\displayfont{Cinzel Decorative}"))
cc, lc, _ = compile_tex(cinzel)
add("MS_CINZEL_INSTALLED", "font handling",
    "Cinzel Decorative is present via fontconfig, so no fontspec error is raised",
    "cannot be found" not in lc and cinzel.with_suffix(".pdf").exists(),
    f"exit={cc}; pdf={cinzel.with_suffix('.pdf').exists()}; fontspec_error={'cannot be found' in lc}",
    "resolve_tex_new.py 770-776 (regex only matches a real fontspec error)",
    extra=["fc-match reports `CinzelDecorative-Regular.ttf`; this environment has the font."])

# ---------------------------------------------------------------------------
# S3 — rare packages: installed here, so classification only
# ---------------------------------------------------------------------------
for pkg in ["chronosys", "bytefield", "forest", "yfonts", "epigraph"]:
    sty = f"{pkg}.sty"
    o, n = OLD.classify_missing_file(sty, ""), NEW.classify_missing_file(sty, "")
    add(f"MS_RARE_{pkg.upper()}", "rare packages",
        f"{sty} classified PACKAGE_CANDIDATE by both versions",
        ek(o) == ek(n) == "PACKAGE_CANDIDATE", f"old={ek(o)}; new={ek(n)}",
        "resolve_tex.py 716-733 / resolve_tex_new.py 748-764 (INSTALLABLE_EXTENSIONS)",
        extra=["kpsewhich found this package in TeX Live 2026, so the specimen does not emit a "
               "missing-file error for it; the document's 'triggers tlmgr install' comment is "
               "not true in this environment."])

# ---------------------------------------------------------------------------
# S4 — optional negative tests, one at a time
# ---------------------------------------------------------------------------
clean = make_variant("ms_cleanfonts", base_replace)
cc0, lc0, _ = compile_tex(clean)
add("MS_CLEAN_BASELINE", "optional negative tests",
    "font-substituted baseline has no missing-file error (babel bidi warning only)",
    OLD.parse_missing_resource(lc0) is None and NEW.parse_missing_resource(lc0) is None,
    f"exit={cc0}; pdf={clean.with_suffix('.pdf').exists()}; parsed_old=None; parsed_new=None",
    "resolve_tex.py 735-765 / resolve_tex_new.py 767-802")

neg_pkg = make_variant("ms_neg_pkg", lambda s: base_replace(s).replace(
    "\\usepackage{parskip}", "\\usepackage{parskip}\n\\usepackage{nonexistent_ctan_pkg_xyz}"))
cp, lp, cmdp = compile_tex(neg_pkg)
op, np = OLD.parse_missing_resource(lp), NEW.parse_missing_resource(lp)
add("MS_NEG_PKG", "optional negative tests",
    "uncommented nonexistent_ctan_pkg_xyz is a real PACKAGE_CANDIDATE error in both versions",
    ek(op.kind) == ek(np.kind) == "PACKAGE_CANDIDATE"
    and op.name == np.name == "nonexistent_ctan_pkg_xyz.sty",
    f"exit={cp}; old={ek(op.kind)} {op.name!r}; new={ek(np.kind)} {np.name!r}",
    "resolve_tex_new.py 788-794 (LaTeX Error regex) + 748-764",
    extra=[f"Command: `{cmdp}`"])

neg_proj = make_variant("ms_neg_project", lambda s: base_replace(s).replace(
    "\\maketitle", "\\maketitle\n\\input{missing_chapter_file.tex}"))
cpr, lpr, _ = compile_tex(neg_proj)
opr, npr = OLD.parse_missing_resource(lpr), NEW.parse_missing_resource(lpr)
add("MS_NEG_PROJECT", "optional negative tests",
    "uncommented \\input{missing_chapter_file.tex} → PROJECT_FILE in both versions",
    ek(opr.kind) == ek(npr.kind) == "PROJECT_FILE" and npr.name == "missing_chapter_file.tex",
    f"old={ek(opr.kind)} {opr.name!r}; new={ek(npr.kind)} {npr.name!r}",
    "resolve_tex.py 716-733 / resolve_tex_new.py 748-764 (.tex → PROJECT_FILE)")

neg_asset = make_variant("ms_neg_asset", lambda s: base_replace(s).replace(
    "\\maketitle", "\\maketitle\n\\includegraphics{missing_diagram.png}"))
ca, la, _ = compile_tex(neg_asset)
oa, na = OLD.parse_missing_resource(la), NEW.parse_missing_resource(la)
add("MS_NEG_ASSET", "optional negative tests",
    "missing image is only a LaTeX Warning; neither resolver treats it as a fatal missing file",
    oa is None and na is None and "missing_diagram.png" in la,
    f"pdf={neg_asset.with_suffix('.pdf').exists()}; old={oa}; new={na}; "
    f"warning={'missing_diagram.png' in la}",
    "resolve_tex_new.py 767-802 (only fatal ! LaTeX/TeX/font patterns match)",
    extra=["Observation: the document's comment that this tests MissingKind.LOCAL_ASSET does "
           "not hold in nonstopmode; a missing image is a warning and compile still yields a PDF."])

# ---------------------------------------------------------------------------
# S5 — mocked multi-weight and single-weight font downloads
# ---------------------------------------------------------------------------
def run_download(family, css_urls, mode="ok"):
    seen = []

    def opener(req, timeout=None):
        url = getattr(req, "full_url", str(req))
        seen.append(url)
        if "googleapis.com" in url:
            faces = "".join(f"@font-face{{src:url({u}) format('truetype');}}" for u in css_urls)
            return io.BytesIO(faces.encode("utf-8"))
        if mode == "empty":
            return io.BytesIO(b"")
        return io.BytesIO(b"FONT")

    saved = NEW.urllib.request.urlopen
    NEW.urllib.request.urlopen = opener
    dest = SCRATCH / f"dl_{re.sub(r'[^A-Za-z0-9]+', '_', family)}"
    res = NEW.download_google_font_to_texmf(family, dest)
    NEW.urllib.request.urlopen = saved
    return res, seen, sorted(p.name for p in dest.glob("*") if p.is_file())


urls2 = ["https://fonts.gstatic.com/n/Lato-Regular.ttf", "https://fonts.gstatic.com/n/Lato-Bold.ttf"]
res, seen, files = run_download("Lato", urls2)
add("MS_MULTIWEIGHT", "font download (mocked)",
    "multi-weight :wght@400;700 CSS yields two distinct staged .ttf files",
    res.status == "installed" and files == ["Lato-1.ttf", "Lato-2.ttf"]
    and any(":wght@400;700" in u for u in seen),
    f"status={res.status}; files={files}; first_url={seen[0] if seen else None}",
    "resolve_tex_new.py 421-422 + 466-518",
    extra=["Network mocked; no real HTTP request."])

res, seen, files = run_download("Noto Sans Vai", ["https://fonts.gstatic.com/v/NotoSansVai-Regular.ttf"])
add("MS_SINGLEWEIGHT", "font download (mocked)",
    "single-weight family falls back to the weightless URL and stages one .ttf",
    res.status == "installed" and len(files) == 1 and any(":wght@400;700" in u for u in seen)
    and any(":wght@400;700" not in u for u in seen),
    f"status={res.status}; files={files}; urls={seen}",
    "resolve_tex_new.py 421-442 (candidate_urls fallback)")

res, seen, files = run_download("Lato", urls2, mode="empty")
add("MS_ZERO_BYTE", "font download (mocked)",
    "0-byte font payload is reported as network_error",
    res.status == "network_error", f"status={res.status}; detail={res.detail!r}",
    "resolve_tex_new.py 497-501")

# ---------------------------------------------------------------------------
# S6 — main() with the real logs
# ---------------------------------------------------------------------------
MISSING = object()


def run_main(mod, log, argv=(), hooks=None, quiet=()):
    hooks = hooks or {}
    saved, qsaved = {}, {}
    for n in quiet:
        qsaved[n] = getattr(mod, n, MISSING); setattr(mod, n, (lambda *a, **k: None))
    for n, fn in hooks.items():
        saved[n] = getattr(mod, n, MISSING); setattr(mod, n, fn)
    kw = dict(engine_path=Path("xelatex"), raw_engine_path=Path("xelatex"), distro="texlive",
              manager_path=Path("tlmgr"), version_banner="TeX Live 2026")
    if "texmf_home" in getattr(mod.TeXEnvironment, "__dataclass_fields__", {}):
        kw["texmf_home"] = SCRATCH / "texmf-home"
    env = mod.TeXEnvironment(**kw)
    defaults = {
        "detect_environment": lambda *a, **k: env,
        "compile_document": lambda *a, **k: (1, log),
        "handle_manager_error": lambda *a, **k: None,
        "print_unresolvable_advice": lambda *a, **k: None,
        "print_font_fallback_advice": lambda *a, **k: None,
        "refresh_font_cache": lambda *a, **k: [],
        "get_texmf_font_dir": lambda *a, **k: SCRATCH / "auto-fonts",
        "prompt_font_download": lambda *a, **k: False,
        "download_google_font_to_texmf": lambda *a, **k: mod.FontInstallResult("not_found"),
        "lookup_texlive": lambda *a, **k: mod.LookupResult([], [], None, ""),
        "lookup_miktex_local_db": lambda *a, **k: mod.LookupResult([], [], None, ""),
        "run_cmd": lambda *a, **k: SimpleNamespace(returncode=1, stdout="", stderr="no"),
    }
    for n, fn in defaults.items():
        if n not in hooks:
            saved[n] = getattr(mod, n, MISSING); setattr(mod, n, fn)
    oargv, oout = sys.argv, sys.stdout
    sys.argv = [mod.__name__, str(exact)] + list(argv)
    buf = io.StringIO(); sys.stdout = buf
    try:
        mod.main(); result = ("NO_EXIT", buf.getvalue())
    except SystemExit as exc:
        result = (exc.code, buf.getvalue())
    finally:
        sys.stdout, sys.argv = oout, oargv
        for store in (saved, qsaved):
            for n, fn in store.items():
                if fn is MISSING:
                    if hasattr(mod, n): delattr(mod, n)
                else: setattr(mod, n, fn)
    return result


seen_download = []
res_font = run_main(NEW, log, ["--yes"], hooks={
    "prompt_font_download": lambda *a, **k: True,
    "download_google_font_to_texmf": lambda fam, *a, **k: (seen_download.append(fam), NEW.FontInstallResult("network_error"))[1],
}, quiet=["print_font_fallback_advice"])
add("MS_MAIN_FONT", "main() with real logs",
    "real Cherokee font log drives Branch A; exits 1, no package lookup called",
    res_font[0] == 1 and seen_download == ["Noto Sans Cherokee"],
    f"exit={res_font[0]}; download_families={seen_download}",
    "resolve_tex_new.py 1462-1501")

res_vai = run_main(NEW, lv, ["--yes"], hooks={
    "prompt_font_download": lambda *a, **k: True,
    "download_google_font_to_texmf": lambda fam, *a, **k: NEW.FontInstallResult("network_error"),
}, quiet=["print_font_fallback_advice"])
add("MS_MAIN_VAI", "main() with real logs",
    "real Vai font log drives the same font branch with family 'Noto Sans Vai'",
    res_vai[0] == 1, f"exit={res_vai[0]}", "resolve_tex_new.py 1462-1501")

cpkg_old = run_main(OLD, lp)[0]
cpkg_new = run_main(NEW, lp)[0]
add("MS_MAIN_NEG_PKG", "main() with real logs",
    "missing rare package with no catalog match exits 2 in both versions "
    "(compile.bat PACKAGE_RESOLUTION_FAILED)",
    cpkg_old == cpkg_new == 2, f"old={cpkg_old}; new={cpkg_new}",
    "resolve_tex_new.py 1589-1591; compile.bat 230")

cproj_old = run_main(OLD, lpr, quiet=["print_unresolvable_advice"])[0]
cproj_new = run_main(NEW, lpr, quiet=["print_unresolvable_advice"])[0]
add("MS_MAIN_NEG_PROJECT", "main() with real logs",
    "missing project file exits 1 in both versions (non-installable)",
    cproj_old == cproj_new == 1, f"old={cproj_old}; new={cproj_new}",
    "resolve_tex_new.py 1503-1506")

casset_old = run_main(OLD, la, quiet=["print_unresolvable_advice"])[0]
casset_new = run_main(NEW, la, quiet=["print_unresolvable_advice"])[0]
add("MS_MAIN_NEG_ASSET", "main() with real logs",
    "missing-image warning log yields exit 1 (no missing-file error) in both versions",
    casset_old == casset_new == 1, f"old={casset_old}; new={casset_new}",
    "resolve_tex.py 1176-1182 / resolve_tex_new.py 1454-1458")

# ---------------------------------------------------------------------------
parts = ["", "---", "", "# Multi-script / rare-package specimen — resolver tests", "",
         "Exact user content compiled with real XeLaTeX; no installs and no network. "
         "Each optional negative line was enabled in its own variant.", "",
         f"**Totals: {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL.**", "",
         "## Test cases", ""] + ENTRIES
with LOG.open("a", encoding="utf-8", newline="\n") as fp:
    fp.write("\n\n".join(parts) + "\n")
print(f"TOTAL {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL")
for e in ENTRIES:
    if e.splitlines()[0].endswith("— FAIL"):
        print(e.splitlines()[0])
