r"""
Real-content + rare-package tests for the standalone resolver candidate.

Uses the exact user-supplied Cherokee LaTeX document, a real XeLaTeX run, real .log files,
and real missing rare packages (verified absent with kpsewhich). No package is installed;
all writes stay in this folder's local scratch directory.
Appends to Agent\resolvetexfolder\test_resolvetex.md per Agent\test_catalogue.md §6.
"""

from pathlib import Path
import builtins
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import urllib.error
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[3]
AGENT = REPO
CFG = AGENT / "config"
FOLDER = Path(__file__).resolve().parent
SCRATCH = FOLDER / "_scratch"
REAL = SCRATCH / "real_content"
LOG = FOLDER / "test_resolvetex.md"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


OLD = load("baseline_resolve_tex_real", CFG / "resolve_tex.py")
NEW = load("candidate_resolve_tex_real", CFG / "resolve_tex_new.py")

ENTRIES = []
COUNTS = {"PASS": 0, "FAIL": 0}

RESPONSIBLE = [
    "`Agent\\config\\resolve_tex_new.py` — direct implementer (parse_missing_resource, "
    "classify_missing_file, font branch, fallback advice, build_install_command).",
    "`Agent\\config\\resolve_tex.py` — previous version, behavioural baseline.",
    "`Agent\\workflow.md` §4.6 / §11.4 / §13.6 — resolver nodes and `exit 0/1/2` contract.",
    "`compile.bat` lines 228-237 — consumer of the resolver exit code.",
    "`Agent\\test_catalogue.md` §6 — mandatory procedure and report fields.",
]


def add(name, section, claim, ok, observed, source_lines, extra=None):
    status = "PASS" if ok else "FAIL"
    COUNTS[status] += 1
    body = [
        f"## TEST {name} — {status}",
        "",
        f"- **Section:** {section}",
        f"- **Claim:** {claim}",
        f"- **Source lines:** {source_lines}",
        f"- **Observed:** {observed}",
        "",
        "**Responsible source files:**",
    ] + [f"- {r}" for r in RESPONSIBLE]
    if extra:
        body += ["", "**Extra observations:**"] + [f"- {e}" for e in extra]
    ENTRIES.append("\n".join(body))


def quote(path, start, end, lang="python"):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    return (f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n"
            + f"```{lang}\n"
            + "\n".join(f"{i}: {lines[i-1]}" for i in range(lo, hi + 1))
            + "\n```")


def enum_key(v):
    return v.name if hasattr(v, "name") else v


def tex_env():
    e = dict(os.environ)
    e["TEXMFVAR"] = str(REAL / "texmf-var")
    e["TEXMFCONFIG"] = str(REAL / "texmf-config")
    e["TEXMFHOME"] = str(REAL / "texmf-home")
    return e


def run_xelatex(tex_path, out_name):
    log_path = tex_path.with_suffix(".log")
    cmd = ["xelatex", "-cnf-line=max_print_line=1000",
           f"-output-directory={tex_path.parent}",
           "-interaction=nonstopmode", "-file-line-error", str(tex_path)]
    res = subprocess.run(cmd, cwd=str(tex_path.parent), env=tex_env(),
                         capture_output=True, text=True, errors="replace", timeout=180)
    log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    return res.returncode, log_text, " ".join(cmd)


SOURCE = (CFG / "resolve_tex_new.py").read_text(encoding="utf-8")
BASE = (CFG / "resolve_tex.py").read_text(encoding="utf-8")

# ---------------------------------------------------------------------------
# S1 — exact supplied content, real XeLaTeX run
# ---------------------------------------------------------------------------
cherokee = REAL / "cherokee.tex"
code_real, log_real, cmd_real = run_xelatex(cherokee, "run1")
has_fontspec = 'Package fontspec Error:' in log_real and '"Noto Sans Cherokee" cannot be found' in log_real
add("REAL_RUN_EXACT", "S1 exact supplied content",
    "supplied content compiles with a reproducible fontspec 'Noto Sans Cherokee' error (no PDF)",
    code_real != 0 and not (REAL / "cherokee.pdf").exists() and has_fontspec,
    f"exit={code_real}; pdf={ (REAL/'cherokee.pdf').exists() }; fontspec_error={has_fontspec}; "
    f"log_lines={len(log_real.splitlines())}",
    "exact user content; `xelatex -cnf-line=max_print_line=1000 -interaction=nonstopmode "
    "-file-line-error` (compile.bat line 224)",
    extra=[f"Command: `{cmd_real}`", f"Fixture: `{cherokee}`", f"Log: `{cherokee.with_suffix('.log')}`"])

# ---------------------------------------------------------------------------
# S2 — parse the REAL log with both resolvers
# ---------------------------------------------------------------------------
po, pn = OLD.parse_missing_resource(log_real), NEW.parse_missing_resource(log_real)
add("REAL_PARSE_OLD", "S2 real-log parsing",
    "old resolver recognises the font error as MissingKind.FONT with the exact family name",
    po is not None and enum_key(po.kind) == "FONT" and po.name == "Noto Sans Cherokee",
    f"kind={enum_key(po.kind) if po else None}; name={getattr(po,'name',None)!r}",
    "resolve_tex.py 735-765 (fontspec regex, MissingKind.FONT)")

add("REAL_PARSE_NEW", "S2 real-log parsing",
    "new resolver recognises the same error as FONT_FAMILY with the exact family name",
    pn is not None and enum_key(pn.kind) == "FONT_FAMILY" and pn.name == "Noto Sans Cherokee",
    f"kind={enum_key(pn.kind) if pn else None}; name={getattr(pn,'name',None)!r}",
    "resolve_tex_new.py 767-776 (branch 1)",
    extra=["The regex tolerates the `(fontspec)` continuation line emitted by XeTeX 3.141592653."])

add("REAL_PARSE_NAME_PARITY", "S2 real-log parsing",
    "both versions extract byte-identical font family strings from the real log",
    po is not None and pn is not None and po.name == pn.name,
    f"old={getattr(po,'name',None)!r}; new={getattr(pn,'name',None)!r}",
    "resolve_tex.py 735-742 / resolve_tex_new.py 770-776")

babel_line = next((l for l in log_real.splitlines() if "Package babel Error" in l), "")
add("REAL_BABEL_FALSE_POSITIVE", "S2 real-log parsing",
    "non-file babel 'bidi method' error is NOT treated as a missing package by either version",
    "bidi method 'basic'" in babel_line
    and OLD.parse_missing_resource(babel_line) is None
    and NEW.parse_missing_resource(babel_line) is None,
    f"old={OLD.parse_missing_resource(babel_line)}; new={NEW.parse_missing_resource(babel_line)}",
    "resolve_tex.py 735-765 / resolve_tex_new.py 767-802 (only LaTeX/file/font patterns match)")

missing_char = next((l for l in log_real.splitlines() if l.startswith("Missing character:")), "")
add("REAL_MISSINGCHAR_FALSE_POSITIVE", "S2 real-log parsing",
    "'Missing character' warnings are not misclassified as missing files",
    missing_char.startswith("Missing character:")
    and OLD.parse_missing_resource(missing_char) is None
    and NEW.parse_missing_resource(missing_char) is None,
    f"old=None; new=None; warning_present={bool(missing_char)}",
    "resolve_tex.py 735-765 / resolve_tex_new.py 767-802")

# ---------------------------------------------------------------------------
# S3 — font handling driven by the real family name
# ---------------------------------------------------------------------------
fallback = NEW.suggest_os_fallback_font(pn.name if pn else "Noto Sans Cherokee")
add("REAL_FALLBACK_CHEROKEE", "S3 font handling",
    "suggest_os_fallback_font('Noto Sans Cherokee') returns the Windows Cherokee fallback Gadugi",
    fallback == "Gadugi", f"got={fallback!r}",
    "resolve_tex_new.py 1001-1016 (Cherokee branch)")

from pathlib import PurePosixPath
texmf = NEW.TeXEnvironment(engine_path=Path("xelatex"), raw_engine_path=Path("xelatex"),
                           distro="texlive", manager_path=Path("tlmgr"),
                           version_banner="TeX Live 2026",
                           texmf_home=REAL / "texmf-home")
fdir = NEW.get_texmf_font_dir(texmf)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    NEW.print_font_fallback_advice(texmf, "Noto Sans Cherokee", "not_found", "mocked offline")
advice = buf.getvalue()
add("REAL_FALLBACK_ADVICE", "S3 font handling",
    "fallback advice prints the TEXMFHOME font path and the Gadugi \\IfFontExistsTF guard",
    str(fdir) in advice and "Gadugi" in advice and r"\IfFontExistsTF" in advice,
    f"font_dir={fdir}; has_path={str(fdir) in advice}; has_gadugi={'Gadugi' in advice}",
    "resolve_tex_new.py 828-831 + 1028-1058")

saved_in, saved_input = sys.stdin, builtins.input
sys.stdin = SimpleNamespace(isatty=lambda: False)
with contextlib.redirect_stdout(io.StringIO()):
    declined = NEW.prompt_font_download(pn.name if pn else "Noto Sans Cherokee", fdir, False)
sys.stdin, builtins.input = saved_in, saved_input
add("REAL_PROMPT_NONTTY", "S3 font handling",
    "non-interactive resolver declines the real font download without --yes",
    declined is False, f"got={declined}",
    "resolve_tex_new.py 982-999 (isatty guard)")


def fake_urlopen(req, timeout=None):
    url = getattr(req, "full_url", str(req))
    if "googleapis.com" in url:
        css = ("@font-face{font-family:'Noto Sans Cherokee';"
               "src:url(https://fonts.gstatic.com/noto/NotoSansCherokee-Regular.ttf) "
               "format('truetype');}")
        return io.BytesIO(css.encode("utf-8"))
    return io.BytesIO(b"CHEROKEEFONT")


saved_urlopen = NEW.urllib.request.urlopen
NEW.urllib.request.urlopen = fake_urlopen
dl = NEW.download_google_font_to_texmf(pn.name if pn else "Noto Sans Cherokee", REAL / "fonts_cherokee")
NEW.urllib.request.urlopen = saved_urlopen
saved_files = [p.name for p in (REAL / "fonts_cherokee").glob("*") if p.is_file()]
add("REAL_FONT_DOWNLOAD_MOCKED", "S3 font handling",
    "mocked Google Fonts lookup for the real family stages a .ttf into TEXMFHOME",
    dl.status == "installed" and saved_files == ["NotoSansCherokee-1.ttf"],
    f"status={dl.status}; files={saved_files}; size={[p.stat().st_size for p in (REAL/'fonts_cherokee').glob('*') if p.is_file()]}",
    "resolve_tex_new.py 415-518",
    extra=["Network is mocked; no real HTTP request and no write outside the approved scratch path."])

# ---------------------------------------------------------------------------
# S4 — main() with the REAL log (font branch, no package install attempted)
# ---------------------------------------------------------------------------
MISSING = object()


def run_main(mod, argv, hooks, quiet_names=()):
    saved = {}
    quiet_saved = {}
    for n in quiet_names:
        quiet_saved[n] = getattr(mod, n, MISSING)
        setattr(mod, n, (lambda *a, **k: None))
    for n, fn in hooks.items():
        saved[n] = getattr(mod, n, MISSING)
        setattr(mod, n, fn)
    env_kwargs = dict(engine_path=Path("xelatex"), raw_engine_path=Path("xelatex"),
                      distro="texlive", manager_path=Path("tlmgr"),
                      version_banner="TeX Live 2026")
    if "texmf_home" in getattr(mod.TeXEnvironment, "__dataclass_fields__", {}):
        env_kwargs["texmf_home"] = REAL / "texmf-home"
    e = mod.TeXEnvironment(**env_kwargs)
    defaults = {
        "detect_environment": lambda *a, **k: e,
        "compile_document": lambda *a, **k: (1, log_real),
        "handle_manager_error": lambda *a, **k: None,
        "print_unresolvable_advice": lambda *a, **k: None,
        "print_font_fallback_advice": lambda *a, **k: None,
        "refresh_font_cache": lambda *a, **k: [],
        "get_texmf_font_dir": lambda *a, **k: REAL / "auto-fonts",
        "prompt_font_download": lambda *a, **k: False,
        "download_google_font_to_texmf": lambda *a, **k: mod.FontInstallResult("not_found"),
        "lookup_texlive": lambda *a, **k: (_ for _ in ()).throw(AssertionError("tlmgr called on font error")),
        "lookup_miktex_local_db": lambda *a, **k: (_ for _ in ()).throw(AssertionError("miktex called on font error")),
        "run_cmd": lambda *a, **k: (_ for _ in ()).throw(AssertionError("installer called on font error")),
    }
    for n, fn in defaults.items():
        if n not in hooks:
            saved[n] = getattr(mod, n, MISSING)
            setattr(mod, n, fn)
    old_argv, old_out = sys.argv, sys.stdout
    sys.argv = [mod.__name__, str(cherokee)] + argv
    buf = io.StringIO()
    sys.stdout = buf
    try:
        mod.main()
        result = ("NO_EXIT", buf.getvalue())
    except SystemExit as exc:
        result = (exc.code, buf.getvalue())
    finally:
        sys.stdout, sys.argv = old_out, old_argv
        for store, modref in ((saved, mod), (quiet_saved, mod)):
            for n, fn in store.items():
                if fn is MISSING:
                    if hasattr(modref, n):
                        delattr(modref, n)
                else:
                    setattr(modref, n, fn)
    return result


recorded = {}


def record_prompt(family, dest, auto_yes):
    recorded["family"] = family
    recorded["auto_yes"] = auto_yes
    return True


def record_download(family, dest, timeout=20):
    recorded["downloaded"] = family
    return NEW.FontInstallResult("network_error", detail="mocked offline")


code_new, out_new = run_main(NEW, ["--yes"], {
    "prompt_font_download": record_prompt,
    "download_google_font_to_texmf": record_download,
}, quiet_names=["print_font_fallback_advice"])
add("REAL_MAIN_FONT_BRANCH", "S4 main() with real log",
    "real fontspec log drives Branch A: prompts with the exact family, attempts download, "
    "exits 1 and never calls tlmgr/miktex/installer",
    code_new == 1 and recorded.get("family") == "Noto Sans Cherokee"
    and recorded.get("downloaded") == "Noto Sans Cherokee" and recorded.get("auto_yes") is True,
    f"exit={code_new}; prompt_family={recorded.get('family')!r}; "
    f"download_family={recorded.get('downloaded')!r}; auto_yes={recorded.get('auto_yes')}",
    "resolve_tex_new.py 1462-1501 (Branch A)",
    extra=["No real network request, no TeX package installation, no write outside scratch."])

disabled = {}
recorded.clear()


def record_disabled(env, family, status, detail):
    disabled["status"] = status
    disabled["family"] = family


code_disabled, _ = run_main(NEW, ["--no-font-download"], {
    "print_font_fallback_advice": record_disabled,
}, quiet_names=[])
add("REAL_MAIN_NO_FONT", "S4 main() with real log",
    "--no-font-download skips prompting and exits 1 with status 'disabled'",
    code_disabled == 1 and disabled.get("status") == "disabled"
    and disabled.get("family") == "Noto Sans Cherokee" and "family" not in recorded,
    f"exit={code_disabled}; advice_status={disabled.get('status')!r}; prompt_called={'family' in recorded}",
    "resolve_tex_new.py 1475-1482")

code_old, _ = run_main(OLD, [], {})
add("REAL_MAIN_OLD_FONT", "S4 main() with real log",
    "old resolver treats the same real font error as non-installable and exits 1 without any install",
    code_old == 1, f"old_exit={code_old}",
    "resolve_tex.py 1176-1300 (FONT -> unresolvable advice -> exit 1)")

# ---------------------------------------------------------------------------
# S5 — rare packages, real XeLaTeX failures from variants of the supplied content
# ---------------------------------------------------------------------------
base_text = cherokee.read_text(encoding="utf-8")
RARE = ["coffee", "tibetan", "ethiopic", "osage", "babelcherokee"]
for pkg in RARE:
    variant = REAL / f"rare_{pkg}.tex"
    variant.write_text(base_text.replace("\\usepackage{parskip}",
                                         f"\\usepackage{{parskip}}\n\\usepackage{{{pkg}}}"),
                       encoding="utf-8")
    code, log, cmd = run_xelatex(variant, f"rare_{pkg}")
    marker = f"! LaTeX Error: File `{pkg}.sty' not found."
    m = NEW.parse_missing_resource(log)
    o = OLD.parse_missing_resource(log)
    add(f"RARE_{pkg.upper()}", "S5 rare packages",
        f"real XeLaTeX failure for absent rare package {pkg}.sty is classified PACKAGE_CANDIDATE "
        f"with the exact filename by both versions",
        code != 0 and marker in log
        and m is not None and enum_key(m.kind) == "PACKAGE_CANDIDATE" and m.name == f"{pkg}.sty"
        and o is not None and enum_key(o.kind) == "PACKAGE_CANDIDATE" and o.name == f"{pkg}.sty",
        f"exit={code}; marker={marker in log}; old={enum_key(o.kind) if o else None}/"
        f"{getattr(o,'name',None)!r}; new={enum_key(m.kind) if m else None}/{getattr(m,'name',None)!r}",
        "resolve_tex.py 716-765 / resolve_tex_new.py 748-802 (classify_missing_file)",
        extra=[f"Command: `{cmd}`", f"Log: `{variant.with_suffix('.log')}`"])
    icmd = NEW.build_install_command(tex_env and NEW.TeXEnvironment(
        engine_path=Path("xelatex"), raw_engine_path=Path("xelatex"),
        distro="texlive", manager_path=Path("tlmgr"), version_banner="TeX Live 2026"),
        pkg, None, False, False)
    add(f"RARE_INSTALL_{pkg.upper()}", "S5 rare packages",
        f"build_install_command maps rare package {pkg} to a tlmgr install command",
        icmd[:2] == ["tlmgr", "install"] and pkg in icmd,
        f"cmd={icmd!r}", "resolve_tex_new.py 1257-1283 (build_install_command)")

# installed-but-different packages from the supplied document: classification only
for pkg in ["geometry", "fontspec", "babel", "booktabs", "xcolor", "parskip",
            "polyglossia", "tikzducks", "unicode-math"]:
    fname = f"{pkg}.sty"
    o, n = OLD.classify_missing_file(fname, ""), NEW.classify_missing_file(fname, "")
    add(f"PKGFAMILY_{pkg.upper().replace('-','_')}", "S5 different packages",
        f"{fname} classified PACKAGE_CANDIDATE by both versions (installed or not)",
        enum_key(o) == enum_key(n) == "PACKAGE_CANDIDATE",
        f"old={enum_key(o)}; new={enum_key(n)}",
        "resolve_tex.py 716-733 / resolve_tex_new.py 748-764 (INSTALLABLE_EXTENSIONS)")

# rare font families fall back sensibly
for i, (family, want) in enumerate([
    ("Noto Sans Cherokee", "Gadugi"),
    ("Noto Sans Devanagari", "Nirmala UI"),
    ("Noto Naskh Arabic", "Segoe UI"),
    ("Noto Sans Tibetan", "Segoe UI"),
    ("Noto Sans Osage", "Segoe UI"),
    ("Noto Sans Ethiopic", "Segoe UI"),
    ("Noto Sans Mono", "Consolas"),
    ("Noto Serif", "Times New Roman"),
], 1):
    got = NEW.suggest_os_fallback_font(family)
    add(f"RAREFONT_{i}", "S5 rare packages",
        f"suggest_os_fallback_font('{family}') == '{want}'",
        got == want, f"got={got!r}", "resolve_tex_new.py 1001-1027")

# rare TFM case from a real-style log line
tfm_log = "! Font \\OT1/rsfso/rsf/m/n/10=rsfs10 at 10.0pt not loadable: Metric (TFM) file not found"
o, n = OLD.parse_missing_resource(tfm_log), NEW.parse_missing_resource(tfm_log)
add("RARE_TFM", "S5 rare packages",
    "missing .tfm is non-installable FONT in old but installable PACKAGE_CANDIDATE in new",
    enum_key(o.kind) == "FONT" and enum_key(n.kind) == "PACKAGE_CANDIDATE"
    and n.name == "rsfs10.tfm",
    f"old={enum_key(o.kind) if o else None} {getattr(o,'name',None)!r}; "
    f"new={enum_key(n.kind) if n else None} {getattr(n,'name',None)!r}",
    "resolve_tex_new.py 778-786 (branch 2); .tfm in INSTALLABLE_EXTENSIONS line 83")

# ---------------------------------------------------------------------------
# Append report
# ---------------------------------------------------------------------------
parts = [
    "",
    "---",
    "",
    "# Real-content + rare-package resolver tests (user-supplied Cherokee specimen)",
    "",
    "Interpretation: the resolver is standalone, so this run exercises it with the exact "
    "supplied LaTeX content via a real XeLaTeX run and with real absent rare packages. "
    "No package was installed and no network request was made; all fixtures/logs are in the "
    "approved scratch path.",
    "",
    f"**Totals: {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL.**",
    "",
    "## Source evidence",
    "",
    quote(CFG / "resolve_tex_new.py", 767, 802),
    "",
    quote(CFG / "resolve_tex_new.py", 1462, 1501),
    "",
    quote(CFG / "resolve_tex_new.py", 1001, 1027),
    "",
    "Real log excerpt (fontspec):",
    "",
    "```text\n" + "\n".join(
        l for l in log_real.splitlines()
        if "fontspec Error" in l or "Noto Sans Cherokee" in l or l.strip().startswith("(fontspec)")
    )[:4000] + "\n```",
    "",
    "## Test cases",
    "",
] + ENTRIES

with LOG.open("a", encoding="utf-8", newline="\n") as fp:
    fp.write("\n\n".join(parts) + "\n")

print(f"TOTAL {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL (appended to {LOG.relative_to(REPO)})")
for e in ENTRIES:
    if e.splitlines()[0].endswith("— FAIL"):
        print(e.splitlines()[0])
