r"""
Standalone comparison harness for Agent\config\resolve_tex_new.py vs
Agent\config\resolve_tex.py (previous version).

Follows Agent\test_catalogue.md §6. Writes only to this folder and its local scratch path.
Protected root source (config\, compile.bat) is READ ONLY.
"""

from pathlib import Path
import builtins
import contextlib
import importlib.util
import io
import sys
import urllib.error
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[3]
AGENT = REPO
CFG = AGENT / "config"
FOLDER = Path(__file__).resolve().parent
SCRATCH = FOLDER / "_scratch"
SCRATCH.mkdir(parents=True, exist_ok=True)
LOG = FOLDER / "test_resolvetex.md"

OLD_PATH = CFG / "resolve_tex.py"
NEW_PATH = FOLDER / "fixtures" / "resolve_tex_new.py"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


OLD = load("baseline_resolve_tex", OLD_PATH)
NEW = load("candidate_resolve_tex", NEW_PATH)

ENTRIES = []
COUNTS = {"PASS": 0, "FAIL": 0}


RESPONSIBLE = [
    "`Agent\\config\\resolve_tex_new.py` — direct implementer of every new behaviour tested here "
    "(font classification/download, TEXMFHOME detection, main() exit codes).",
    "`Agent\\config\\resolve_tex.py` — previous version, behavioural baseline for every parity check.",
    "`Agent\\workflow.md` §4.6 / §11.4 / §13.6 — resolver flow and documented `exit 0/1/2` contract.",
    "`compile.bat` lines 228-237 — `errorlevel 2 → PACKAGE_RESOLUTION_FAILED`, "
    "`errorlevel 1 → AFTER_PACKAGE_RESOLUTION`, `0 → install counter / re-run XeLaTeX`.",
    "`Agent\\test_catalogue.md` §6 — mandatory test procedure and `Responsible source files:` rule.",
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
    ]
    body += [f"- {r}" for r in RESPONSIBLE]
    if extra:
        body += ["", "**Extra observations:**"] + [f"- {e}" for e in extra]
    ENTRIES.append("\n".join(body))


def quote(path, start, end, lang="python"):
    lines = path.read_text(encoding="utf-8").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    body = "\n".join(f"{i}: {lines[i-1]}" for i in range(lo, hi + 1))
    return f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n```{lang}\n{body}\n```"


def env_for(mod, distro="texlive", manager="tlmgr"):
    return mod.TeXEnvironment(
        engine_path=Path("xelatex"),
        raw_engine_path=Path("xelatex"),
        distro=distro,
        manager_path=Path(manager) if manager else None,
        version_banner="TeX Live 2026" if distro == "texlive" else "MiKTeX 24.1",
    )


MISSING = object()


def quiet(mod, names):
    """Return {name: original} and replace named functions with silent stubs."""
    saved = {}
    for name in names:
        saved[name] = getattr(mod, name, MISSING)
        setattr(mod, name, (lambda *a, **k: None))
    return saved


def restore(mod, saved):
    for name, fn in saved.items():
        if fn is MISSING:
            if hasattr(mod, name):
                delattr(mod, name)
        else:
            setattr(mod, name, fn)


TEX_FILE = SCRATCH / "resolver_fixture.tex"
TEX_FILE.write_text("\\documentclass{article}\n\\begin{document}x\\end{document}\n", encoding="utf-8")
MISS_STY = "! LaTeX Error: File `foo.sty' not found."
MISS_PNG = "! LaTeX Error: File `img/logo.png' not found."
FONT_LOG = 'Package fontspec Error: The font "Lato" cannot be found'
TFM_LOG = "Font \\OT1/lato/lat/m/n/10=lato at 10.0pt not loadable: Metric (TFM) file not found"


def run_main(mod, argv, *, hooks=None, log=MISS_STY, code=1,
             lookup=None, prompt_pkg=None, install_rc=0, quiet_names=None):
    """Run mod.main() in-process with patched collaborators; return (exit_code, stdout)."""
    hooks = hooks or {}
    quiet_names = quiet_names or []
    q = quiet(mod, quiet_names)
    saved_argv, saved_stdout = sys.argv, sys.stdout
    saved = {}
    for name, fn in hooks.items():
        saved[name] = getattr(mod, name, MISSING)
        setattr(mod, name, fn)
    e = env_for(mod)
    base = {
        "detect_environment": lambda *a, **k: e,
        "compile_document": lambda *a, **k: (code, log, SCRATCH / f"{TEX_FILE.stem}.log"),
        "lookup_texlive": lambda *a, **k: lookup if lookup is not None
                          else mod.LookupResult([], [], None, ""),
        "handle_manager_error": lambda *a, **k: None,
        "print_unresolvable_advice": lambda *a, **k: None,
        "print_font_fallback_advice": lambda *a, **k: None,
        "prompt_user_selection": lambda *a, **k: prompt_pkg,
        "prompt_font_download": lambda *a, **k: False,
        "download_google_font_to_texmf": lambda *a, **k: getattr(mod, "FontInstallResult")("not_found"),
        "get_texmf_font_dir": lambda *a, **k: SCRATCH / "auto-fonts",
        "refresh_font_cache": lambda *a, **k: [],
        "run_cmd": lambda *a, **k: SimpleNamespace(returncode=install_rc, stdout="", stderr="install failed"),
    }
    for name, fn in base.items():
        if name not in hooks:
            saved[name] = getattr(mod, name, MISSING)
            setattr(mod, name, fn)
    sys.argv = [mod.__name__, str(TEX_FILE)] + argv
    buf = io.StringIO()
    sys.stdout = buf
    try:
        mod.main()
        result = ("NO_EXIT", buf.getvalue())
    except SystemExit as exc:
        result = (exc.code, buf.getvalue())
    finally:
        sys.stdout = saved_stdout
        sys.argv = saved_argv
        restore(mod, saved)
        restore(mod, q)
    return result


# ---------------------------------------------------------------------------
# S1 — syntax, import, CLI
# ---------------------------------------------------------------------------
import py_compile
for label, path in [("OLD", OLD_PATH), ("NEW", NEW_PATH)]:
    try:
        py_compile.compile(str(path), cfile=str(SCRATCH / f"{label}.pyc"), doraise=True)
        add(f"IMPORT_{label}", "S1 syntax/import", f"{label} file byte-compiles",
            True, "py_compile doraise=True succeeded",
            f"{path.relative_to(REPO)} whole file")
    except Exception as exc:
        add(f"IMPORT_{label}", "S1 syntax/import", f"{label} file byte-compiles",
            False, f"py_compile error: {exc}",
            f"{path.relative_to(REPO)} whole file")

import subprocess
for label, path, flag, expect in [
    ("NEW", NEW_PATH, "--no-font-download", True),
    ("OLD", OLD_PATH, "--no-font-download", False),
]:
    res = subprocess.run([sys.executable, str(path), "--help"], capture_output=True, text=True)
    present = flag in res.stdout
    add(f"CLI_HELP_{label}", "S1 syntax/import",
        f"`{label} --help` exit 0 and --no-font-download present={expect}",
        res.returncode == 0 and present == expect,
        f"exit={res.returncode}, flag_present={present}",
        f"{path.relative_to(REPO)} argparse block (new 1392-1401, old 1125-1130)")

# ---------------------------------------------------------------------------
# S2 — pure-function parity (unchanged helpers)
# ---------------------------------------------------------------------------
parity_cases = [
    ("CLASS_STY", "classify_missing_file", lambda m: m.classify_missing_file("foo.sty", ""),
     "PACKAGE_CANDIDATE"),
    ("CLASS_TEX", "classify_missing_file", lambda m: m.classify_missing_file("chapters/intro.tex", ""),
     "PROJECT_FILE"),
    ("CLASS_PNG", "classify_missing_file", lambda m: m.classify_missing_file("img/logo.png", ""),
     "LOCAL_ASSET"),
    ("CLASS_BIB", "classify_missing_file", lambda m: m.classify_missing_file("refs.bib", ""),
     "LOCAL_ASSET"),
    ("MGR_NETWORK", "classify_manager_error", lambda m: m.classify_manager_error("connection timed out"),
     "network"),
    ("MGR_PERM", "classify_manager_error", lambda m: m.classify_manager_error("Permission denied"),
     "permission"),
    ("REL_MIKTEX", "parse_miktex_release", lambda m: m.parse_miktex_release("MiKTeX 24.1"), "24.1"),
    ("NORM", "normalize_path", lambda m: m.normalize_path(Path("C:/Work/./a.sty")), "case-normalized string"),
    ("WITHIN", "path_is_within", lambda m: m.path_is_within(Path("C:/tex/bin/xelatex.exe"), Path("C:/tex")), True),
    ("BROAD", "is_broad_system_dir", lambda m: m.is_broad_system_dir(Path("C:/Windows/System32")), True),
]
def enum_key(v):
    """Compare enum members by name across two independently loaded modules."""
    return v.name if hasattr(v, "name") else v


for name, fnname, call, expected in parity_cases:
    o, n = call(OLD), call(NEW)
    add(f"PARITY_{name}", "S2 pure-function parity",
        f"{fnname} unchanged: both versions return the same value ({expected})",
        enum_key(o) == enum_key(n), f"old={enum_key(o)!r}; new={enum_key(n)!r}",
        f"Agent\\config\\resolve_tex.py / resolve_tex_new.py :: {fnname} "
        "(identical in diff_old_vs_new.txt)")

wrapped = ("x" * 79 + "\n" + "y" * 5)
add("PARITY_UNWRAP", "S2 pure-function parity",
    "unwrap_tex_log rejoins 79-column wrapped lines identically",
    OLD.unwrap_tex_log(wrapped) == NEW.unwrap_tex_log(wrapped) and len(NEW.unwrap_tex_log(wrapped).splitlines()) == 1,
    f"old_lines={len(OLD.unwrap_tex_log(wrapped).splitlines())}, new_lines={len(NEW.unwrap_tex_log(wrapped).splitlines())}",
    "resolve_tex.py 696-715 / resolve_tex_new.py 728-745")

add("PARITY_BUILD_INSTALL", "S2 pure-function parity",
    "build_install_command produces identical tlmgr command in both versions",
    OLD.build_install_command(env_for(OLD), "foo", None, False, False)
    == NEW.build_install_command(env_for(NEW), "foo", None, False, False),
    f"old={OLD.build_install_command(env_for(OLD), 'foo', None, False, False)!r}; "
    f"new={NEW.build_install_command(env_for(NEW), 'foo', None, False, False)!r}",
    "resolve_tex.py 987-1013 / resolve_tex_new.py 1257-1283")

# ---------------------------------------------------------------------------
# S3 — intentional classification improvements
# ---------------------------------------------------------------------------
for name, fnname, log_text, new_kind, old_kind in [
    ("FONTSPEC", "parse_missing_resource", FONT_LOG, "FONT_FAMILY", "FONT"),
    ("TFM", "parse_missing_resource", TFM_LOG, "PACKAGE_CANDIDATE", "PACKAGE_CANDIDATE"),
]:
    o, n = OLD.parse_missing_resource(log_text), NEW.parse_missing_resource(log_text)
    ok = (n is not None and n.kind.name == new_kind
          and o is not None and o.kind.name == old_kind)
    add(f"CLASSIFY_{name}", "S3 intentional improvements",
        f"{fnname}: {name} error now classified {new_kind} (was {old_kind})",
        ok, f"old={getattr(o,'kind',None)} name={getattr(o,'name',None)!r}; "
             f"new={getattr(n,'kind',None)} name={getattr(n,'name',None)!r}",
        "resolve_tex_new.py 767-802 (parse_missing_resource branches 1 and 2)",
        extra=["TFM is now installable because .tfm is already in INSTALLABLE_EXTENSIONS (new line 83)."]
             if name == "TFM" else None)

# ---------------------------------------------------------------------------
# S4 — new font / TEXMFHOME helpers
# ---------------------------------------------------------------------------
fallback_cases = [
    ("Noto Sans Cherokee", "Gadugi"),
    ("Noto Sans Bengali", "Nirmala UI"),
    ("Noto Naskh Arabic", "Segoe UI"),
    ("Noto Sans CJK JP", "Yu Gothic"),
    ("Noto Sans CJK SC", "Microsoft YaHei"),
    ("Noto Sans CJK KR", "Malgun Gothic"),
    ("Noto Sans Symbols", "Segoe UI Symbol"),
    ("JetBrains Mono", "Consolas"),
    ("Noto Serif", "Times New Roman"),
    ("Lato", "Segoe UI"),
]
for i, (family, want) in enumerate(fallback_cases, 1):
    got = NEW.suggest_os_fallback_font(family)
    add(f"FALLBACK_{i}", "S4 new helpers",
        f"suggest_os_fallback_font('{family}') == '{want}'",
        got == want, f"got={got!r}",
        "resolve_tex_new.py 1001-1027 (suggest_os_fallback_font)")

e_home = env_for(NEW)
e_home.texmf_home = Path("C:/Usr/texmf")
add("FONTDIR_SET", "S4 new helpers",
    "get_texmf_font_dir uses env.texmf_home when set",
    NEW.get_texmf_font_dir(e_home) == Path("C:/Usr/texmf/fonts/truetype/auto-fonts"),
    f"got={NEW.get_texmf_font_dir(e_home)}",
    "resolve_tex_new.py 828-831 (get_texmf_font_dir)")

e_none = env_for(NEW)
e_none.texmf_home = None
e_mik = env_for(NEW, "miktex", "miktex")
add("FONTDIR_DEFAULT", "S4 new helpers",
    "get_texmf_font_dir falls back to ~/texmf",
    NEW.get_texmf_font_dir(e_none) == Path.home() / "texmf" / "fonts" / "truetype" / "auto-fonts",
    f"got={NEW.get_texmf_font_dir(e_none)}",
    "resolve_tex_new.py 828-831")

class FakeTTY:
    def isatty(self):
        return True


class FakeNoTTY:
    def isatty(self):
        return False


def prompt(argv_yes, stdin_obj, reply=None):
    saved_in, saved_input = sys.stdin, builtins.input
    sys.stdin = stdin_obj
    builtins.input = (lambda *a, **k: reply) if reply is not None else (lambda *a, **k: "n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        got = NEW.prompt_font_download("Lato", SCRATCH / "fonts", argv_yes)
    sys.stdin, builtins.input = saved_in, saved_input
    return got, buf.getvalue()


got, out = prompt(True, FakeNoTTY())
add("PROMPT_AUTOYES", "S4 new helpers", "prompt_font_download returns True with --yes even on non-TTY",
    got is True, f"got={got}; output_has_noninteractive={'Non-interactive' in out}",
    "resolve_tex_new.py 982-999 (prompt_font_download)")

got, out = prompt(False, FakeNoTTY())
add("PROMPT_NONTTY", "S4 new helpers", "non-TTY without --yes declines and prints the skip notice",
    got is False and "Non-interactive" in out, f"got={got}; notice={'Non-interactive' in out}",
    "resolve_tex_new.py 982-999")

got, out = prompt(False, FakeTTY(), "y")
add("PROMPT_YES", "S4 new helpers", "interactive 'y' accepts the font download",
    got is True, f"got={got}", "resolve_tex_new.py 982-999")

got, out = prompt(False, FakeTTY(), "n")
add("PROMPT_NO", "S4 new helpers", "interactive 'n' declines the font download",
    got is False, f"got={got}", "resolve_tex_new.py 982-999")


def fake_urlopen(mode):
    def opener(req, timeout=None):
        url = req.full_url if hasattr(req, "full_url") else str(req)
        if mode == "success":
            if "googleapis.com" in url:
                css = ("@font-face{font-family:'Lato';src:url(https://fonts.gstatic.com/lato/Lato-Regular.ttf)"
                       " format('truetype');}"
                       "@font-face{font-family:'Lato';src:url(https://fonts.gstatic.com/lato/Lato-Bold.ttf)"
                       " format('truetype');}")
                return io.BytesIO(css.encode("utf-8"))
            return io.BytesIO(b"FAKEFONTBYTES")
        if mode == "404":
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, io.BytesIO(b""))
        if mode == "400then200":
            if ":wght@400" in url:
                raise urllib.error.HTTPError(url, 400, "Bad Request", {}, io.BytesIO(b""))
            if "googleapis.com" in url:
                return io.BytesIO(b"@font-face{src:url(https://fonts.gstatic.com/lato/Lato-Regular.ttf)}")
            return io.BytesIO(b"FAKEFONTBYTES")
        if mode == "urlerror":
            raise urllib.error.URLError("offline")
        if mode == "zerobyte":
            if "googleapis.com" in url:
                return io.BytesIO(b"@font-face{src:url(https://fonts.gstatic.com/lato/Lato-Regular.ttf)}")
            return io.BytesIO(b"")
        raise AssertionError(f"unexpected mode {mode}")
    return opener


def with_urlopen(mode, fn):
    saved = NEW.urllib.request.urlopen
    NEW.urllib.request.urlopen = fake_urlopen(mode)
    try:
        return fn()
    finally:
        NEW.urllib.request.urlopen = saved


add("DL_EMPTY", "S4 new helpers", "empty font family is rejected before any network call",
    NEW.download_google_font_to_texmf("   ", SCRATCH / "fonts").status == "not_found",
    f"status={NEW.download_google_font_to_texmf('   ', SCRATCH / 'fonts').status}",
    "resolve_tex_new.py 415-418")

for mode, want in [("404", "not_found"), ("urlerror", "network_error")]:
    res = with_urlopen(mode, lambda: NEW.download_google_font_to_texmf("Lato", SCRATCH / f"fonts_{mode}"))
    add(f"DL_{mode.upper()}", "S4 new helpers", f"mocked {mode} maps to status '{want}'",
        res.status == want, f"status={res.status}; detail={res.detail!r}",
        "resolve_tex_new.py 431-464 (HTTP/URL error handling)")

dest_ok = SCRATCH / "fonts_success"
res = with_urlopen("success", lambda: NEW.download_google_font_to_texmf("Lato", dest_ok))
files_ok = sorted(p.name for p in dest_ok.glob("*") if p.is_file())
add("DL_SUCCESS", "S4 new helpers",
    "successful mocked download writes two uniquely named .ttf files atomically",
    res.status == "installed" and len(res.files) == 2
    and files_ok == ["Lato-1.ttf", "Lato-2.ttf"]
    and all(p.stat().st_size > 0 for p in res.files),
    f"status={res.status}; files={files_ok}; sizes={[p.stat().st_size for p in res.files]}",
    "resolve_tex_new.py 466-518 (URL extraction, staging, os.replace)")

res = with_urlopen("400then200", lambda: NEW.download_google_font_to_texmf("Lato", SCRATCH / "fonts_400"))
add("DL_400_FALLBACK", "S4 new helpers",
    "HTTP 400 on weighted CSS falls back to the weightless URL and succeeds",
    res.status == "installed" and len(res.files) == 1,
    f"status={res.status}; files={[p.name for p in res.files]}",
    "resolve_tex_new.py 421-442 (candidate_urls + HTTP 400 continue)")

res = with_urlopen("zerobyte", lambda: NEW.download_google_font_to_texmf("Lato", SCRATCH / "fonts_zero"))
add("DL_ZERO_BYTE", "S4 new helpers", "0-byte font download is reported as network_error",
    res.status == "network_error", f"status={res.status}; detail={res.detail!r}",
    "resolve_tex_new.py 497-501")

saved_run, saved_find = NEW.run_cmd, NEW.find_in_dirs
NEW.run_cmd = lambda *a, **k: SimpleNamespace(returncode=0, stdout="", stderr="")
NEW.find_in_dirs = lambda *a, **k: []
notes = NEW.refresh_font_cache(e_mik, use_admin=True)
NEW.run_cmd, NEW.find_in_dirs = saved_run, saved_find
add("REFRESH_MIKTEX", "S4 new helpers",
    "refresh_font_cache reports MiKTeX FNDB refresh and missing fc-cache note",
    any("MiKTeX file name database" in x for x in notes)
    and any("fc-cache" in x for x in notes),
    f"notes={notes!r}", "resolve_tex_new.py 833-865 (refresh_font_cache)")
saved_run, saved_find = NEW.run_cmd, NEW.find_in_dirs
NEW.run_cmd = lambda *a, **k: SimpleNamespace(returncode=0, stdout="", stderr="")
NEW.find_in_dirs = lambda *a, **k: [Path("fc-cache")]
notes_mik = NEW.refresh_font_cache(e_mik, use_admin=True)
NEW.run_cmd, NEW.find_in_dirs = saved_run, saved_find
add("REFRESH_FC", "S4 new helpers",
    "refresh_font_cache with miktex env + fc-cache present reports both refreshes",
    any("MiKTeX file name database" in x for x in notes_mik)
    and any("fontconfig cache" in x for x in notes_mik),
    f"notes={notes_mik!r}", "resolve_tex_new.py 833-865")

saved_q = NEW.query_verified_kpsewhich
NEW.query_verified_kpsewhich = lambda *a, **k: "{C:/Usr/texmf, C:/other}"
home1 = NEW.infer_texlive_home(Path("xelatex"), Path("xelatex"))
NEW.query_verified_kpsewhich = lambda *a, **k: None
home2 = NEW.infer_texlive_home(Path("xelatex"), Path("xelatex"))
NEW.query_verified_kpsewhich = saved_q
add("TEXMFHOME_QUERY", "S4 new helpers",
    "infer_texlive_home unwraps brace-list kpsewhich value, else falls back to ~/texmf",
    home1 == Path("C:/Usr/texmf") and home2 == Path.home() / "texmf",
    f"brace={home1}; none={home2}", "resolve_tex_new.py 275-283 (infer_texlive_home)")

saved_run = NEW.run_cmd
NEW.run_cmd = lambda *a, **k: SimpleNamespace(
    returncode=0,
    stdout="SharedSetup: yes\nMiKTeX: 24.1\nUserData: C:/Usr/AppData/MiKTeX\n"
           f"CommonInstall: {SCRATCH}\n", stderr="")
rep = NEW.parse_initexmf_report(Path("initexmf"))
NEW.run_cmd = saved_run
add("INITEXMF_USERDATA", "S4 new helpers",
    "parse_initexmf_report reads UserData into MiKTeXReport.user_data_root",
    rep is not None and rep.user_data_root == Path("C:/Usr/AppData/MiKTeX"),
    f"user_data_root={getattr(rep, 'user_data_root', None)}",
    "resolve_tex_new.py 415-417 (UserData key in parse_initexmf_report)")

# ---------------------------------------------------------------------------
# S5 — exit-code contract against compile.bat (the decisive comparison)
# ---------------------------------------------------------------------------
pad = "resolve_tex.py 1107-1299 / resolve_tex_new.py 1373-1613; compile.bat 228-237"

cases = [
    ("EXIT_NETWORK", "lookup reports network error", [], {},
     {"lookup_texlive": lambda *a, **k: NEW.LookupResult([], [], "network", "offline")}, 2),
    ("EXIT_NO_PACKAGES", "no package matches", [], {}, {}, 2),
    ("EXIT_CANCEL", "user cancels unique-package prompt", [], {"prompt_pkg": None},
     {"lookup_texlive": lambda *a, **k: NEW.LookupResult(["foo"], [], None, "")}, 2),
    ("EXIT_INSTALL_FAIL", "installer returns non-zero", [], {"install_rc": 1},
     {"lookup_texlive": lambda *a, **k: NEW.LookupResult(["foo"], [], None, "")}, 2),
    ("EXIT_REPEAT_FILE", "same file still missing after install", [], {},
     {"lookup_texlive": lambda *a, **k: NEW.LookupResult(["foo"], [], None, "")}, 2),
    ("EXIT_MAX_RETRIES", "retry cap reached", ["--max-retries", "1"], {},
     {"lookup_texlive": lambda *a, **k: NEW.LookupResult(["foo"], [], None, "")}, 2),
]
for name, label, argv, kw, hooks, want in cases:
    # OLD uses OLD.LookupResult; rewrite hook factories to the matching module.
    def hooks_for(mod, h):
        out = {}
        for k, fn in h.items():
            if k == "lookup_texlive":
                out[k] = lambda *a, fn=fn, mod=mod, **k2: mod.LookupResult(
                    list(fn(*a, **k2).packages), list(fn(*a, **k2).already_installed),
                    fn(*a, **k2).error_kind, fn(*a, **k2).error_detail)
            else:
                out[k] = fn
        return out

    # prompt_pkg None is already the run_main default; success installs use default prompt None ->
    # force a chosen package for the repeat/max cases via the hook.
    h_new = dict(hooks)
    h_old = hooks_for(OLD, hooks)
    if name in ("EXIT_REPEAT_FILE", "EXIT_MAX_RETRIES"):
        h_new["prompt_user_selection"] = lambda *a, **k: "foo"
        h_old["prompt_user_selection"] = lambda *a, **k: "foo"
    co, _ = run_main(OLD, argv, hooks=h_old, quiet_names=["print_unresolvable_advice"], **kw)
    cn, _ = run_main(NEW, argv, hooks=h_new, quiet_names=["print_unresolvable_advice"], **kw)
    add(name, "S5 exit-code contract",
        f"{label}: compile.bat must receive exit {want} (PACKAGE_RESOLUTION_FAILED)",
        co == want and cn == want,
        f"old_exit={co}; new_exit={cn}; expected={want}", pad,
        extra=["New version collapsed every failure exit to 1; compile.bat maps 1 to "
               "AFTER_PACKAGE_RESOLUTION, so PACKAGE_RESOLUTION_FAILED is never reached."]
        if cn != want else None)

for name, argv, kw, want in [
    ("EXIT_SUCCESS", [], {"code": 0, "log": ""}, 0),
    ("EXIT_NO_MISSING", [], {"log": "random failure, no missing file"}, 1),
    ("EXIT_NONPACKAGE", [], {"log": MISS_PNG}, 1),
]:
    co, _ = run_main(OLD, argv, quiet_names=["print_unresolvable_advice"], **kw)
    cn, _ = run_main(NEW, argv, quiet_names=["print_unresolvable_advice"], **kw)
    add(name, "S5 exit-code contract", f"non-resolution outcome keeps exit {want}",
        co == want and cn == want, f"old_exit={co}; new_exit={cn}; expected={want}", pad)

# Font-specific exits (new only; old had no FONT_FAMILY branch).
def font_main(argv, *, prompt=False, dl_status="not_found"):
    hooks = {
        "parse_missing_resource": lambda *a, **k: NEW.MissingResource("Lato", NEW.MissingKind.FONT_FAMILY, FONT_LOG),
        "prompt_font_download": lambda *a, **k: prompt,
        "download_google_font_to_texmf": lambda *a, **k: NEW.FontInstallResult(dl_status, detail="mocked"),
    }
    return run_main(NEW, argv, hooks=hooks, quiet_names=["print_font_fallback_advice"])[0]

for name, argv, kw, want in [
    ("EXIT_FONT_DISABLED", ["--no-font-download"], {}, 1),
    ("EXIT_FONT_CANCELLED", [], {}, 1),
    ("EXIT_FONT_NETWORK", [], {"dl_status": "network_error"}, 1),
]:
    got = font_main(argv, **kw)
    add(name, "S5 exit-code contract",
        f"fontspec failure exits {want} (non-installable, old FONT behaviour preserved)",
        got == want, f"new_exit={got}; expected={want}",
        "resolve_tex_new.py 1462-1501 (Branch A); old resolve_tex.py bracket B exit 1")

# ---------------------------------------------------------------------------
# Write report
# ---------------------------------------------------------------------------
parts = [
    "# resolve_tex_new.py vs resolve_tex.py — standalone comparison report",
    "",
    "Procedure: `Agent\\test_catalogue.md` §6. Pre-flight SHA-256 refresh: 28/28 identical; "
    "`resolve_tex_new.py` confirmed as an agent-only extra in `Agent\\config`.",
    "",
    f"**Totals: {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL.**",
    "",
    "## Source evidence (line-by-line, from refreshed `Agent\\config` copies)",
    "",
    quote(NEW_PATH, 26, 32),
    "",
    quote(NEW_PATH, 767, 802),
    "",
    quote(NEW_PATH, 1392, 1401),
    "",
    quote(NEW_PATH, 1462, 1501),
    "",
    quote(NEW_PATH, 1503, 1613),
    "",
    quote(REPO / "compile.bat", 228, 237, "bat"),
    "",
    "Full old-vs-new unified diff: `Agent\\resolvetexfolder\\diff_old_vs_new.txt`.",
    "",
    "## Test cases",
    "",
]
parts += ENTRIES
LOG.write_text("\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")
print(f"TOTAL {COUNTS['PASS']} PASS / {COUNTS['FAIL']} FAIL -> {LOG.relative_to(REPO)}")
for e in ENTRIES:
    if e.startswith("## TEST") and "— FAIL" in e.splitlines()[0]:
        print(e.splitlines()[0])
