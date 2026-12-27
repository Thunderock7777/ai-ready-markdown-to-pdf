"""Portable regression tests for resolve_tex.py exit-code contract (v1.8.10.7).

Derived from Agent\\resolvetexfolder\\Run-Resolver-Tests.py (S5 exit-code contract)
and compile.bat lines 228-237. Runs with `python -m unittest discover -s tests -v`
or `pytest -v` on a bare Python install (no Pandoc / TeX Live / Node required).
"""

import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESOLVER = ROOT / "config" / "resolve_tex.py"
COMPILE_BAT = ROOT / "compile.bat"
HARNESS = ROOT / "Agent" / "resolvetexfolder" / "Run-Resolver-Tests.py"
RESOLVER_NEW = ROOT / "Agent" / "config" / "resolve_tex_new.py"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def run_resolver_main(mod, log_text, compile_code=1):
    """Call mod.main() with all external collaborators mocked; return SystemExit.code."""
    saved = {}

    def patch(name, value):
        original = getattr(mod, name, None)
        saved[name] = original
        setattr(mod, name, value)

    tmpdir = tempfile.TemporaryDirectory()
    tex_file = Path(tmpdir.name) / "resolver_fixture.tex"
    tex_file.write_text("\\documentclass{article}\n\\begin{document}x\\end{document}\n", encoding="utf-8")
    env = mod.TeXEnvironment(
        engine_path=Path("xelatex"),
        raw_engine_path=Path("xelatex"),
        distro="texlive",
        manager_path=Path("tlmgr"),
        version_banner="TeX Live 2026",
    )
    patch("detect_environment", lambda *a, **k: env)
    patch("compile_document", lambda *a, **k: (compile_code, log_text, tex_file.with_suffix(".log")))
    patch("print_unresolvable_advice", lambda *a, **k: None)
    patch("print_font_fallback_advice", lambda *a, **k: None)
    argv = sys.argv
    stdout = sys.stdout
    sys.argv = [mod.__name__, str(tex_file)]
    sys.stdout = io.StringIO()
    try:
        mod.main()
        return "NO_EXIT"
    except SystemExit as exc:
        return exc.code
    finally:
        sys.argv = argv
        sys.stdout = stdout
        for name, value in saved.items():
            if value is None and not hasattr(mod, name):
                delattr(mod, name)
            else:
                setattr(mod, name, value)
        tmpdir.cleanup()


class ResolveTexExitCodeContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module("resolve_tex_under_test", RESOLVER)

    def test_generic_failure_exits_1_not_2(self):
        """Bug 1: no missing-file error -> exit 1 so compile.bat continues to error recovery."""
        code = run_resolver_main(self.mod, "random failure, no missing file", compile_code=1)
        self.assertEqual(code, 1)

    def test_nonpackage_missing_file_exits_1_not_2(self):
        """Bug 1: missing .png (non-package) -> exit 1, not fatal exit 2."""
        code = run_resolver_main(self.mod, "! LaTeX Error: File `img/logo.png' not found.", compile_code=1)
        self.assertEqual(code, 1)

    def test_compile_success_exits_0(self):
        code = run_resolver_main(self.mod, "", compile_code=0)
        self.assertEqual(code, 0)

    def test_compile_bat_consumer_contract(self):
        text = COMPILE_BAT.read_text(encoding="utf-8", errors="replace")
        self.assertIn("if errorlevel 2 goto PACKAGE_RESOLUTION_FAILED", text)
        self.assertIn("if errorlevel 1 goto AFTER_PACKAGE_RESOLUTION", text)


class ResolverTestMockContract(unittest.TestCase):
    """Bug 3: compile_document() returns 3 values; mock and unpack must agree."""

    def test_harness_mock_returns_three_values(self):
        if not HARNESS.is_file():
            self.skipTest("Agent-side harness not present in this checkout")
        text = HARNESS.read_text(encoding="utf-8")
        self.assertIn('"compile_document": lambda *a, **k: (code, log, SCRATCH / f"{TEX_FILE.stem}.log")', text)

    def test_agent_resolver_unpacks_three_values(self):
        if not RESOLVER_NEW.is_file():
            self.skipTest("Agent-side resolver copy not present in this checkout")
        text = RESOLVER_NEW.read_text(encoding="utf-8")
        self.assertIn("code, log_text, log_path = compile_document(", text)


if __name__ == "__main__":
    unittest.main()
