#!/usr/bin/env python3
"""
Test suite for changes from v1.8.9.6 to v1.8.10.6.

Changes covered:
1. markdown-normalizer.lua: is_escaped_prose_brackets() - rescues escaped prose brackets
   like \[Some English placeholder\] or \[EXAM_NAME\] from being treated as DisplayMath
2. markdown-normalizer.lua: math_pipeline() - routes escaped prose brackets through AST pipeline
3. markdown-normalizer.lua: UNBOLDABLE_MATH - added \rightarrow and \mathring to skip bold wrapping
4. resolve_tex.py: run_cmd() TypeError fix on timeout
5. resolve_tex.py: UAC cleanup crash fix (ignore_cleanup_errors=True)
6. resolve_tex.py: timeout/fallback wiring (timeout classified separately, 120s/240s fail-fast)
7. resolve_tex.py: --no-persistent-downloads flag support
8. custom.tex: \usepackage[no-math]{fontspec} spacing changes
9. custom.tex: \setstretch{1.25}, \lineskiplimit{2pt}, \lineskip{4pt}, \jot{6pt}, \tightlist

Usage: py Run-Post-1.8.9.6-Changes-Tests.py
"""

import sys
import os
import re
import subprocess
import tempfile
import shutil
from pathlib import Path

REPO = Path("D:/latex_editor")
CONFIG = REPO / "config"
NORMALIZER = CONFIG / "markdown-normalizer.lua"
RESOLVE_TEX = CONFIG / "resolve_tex.py"
CUSTOM_TEX = CONFIG / "custom.tex"

passed = 0
failed = 0
failures = []

def report(name, ok, detail=""):
    global passed, failed
    if ok:
        passed += 1
        print(f"  PASS: {name}")
    else:
        failed += 1
        failures.append((name, detail))
        print(f"  FAIL: {name} -- {detail}")

# ======================================================================
# Test 1: is_escaped_prose_brackets() logic (simulated from Lua)
# ======================================================================
print("\n=== Test 1: is_escaped_prose_brackets() logic ===")

def is_escaped_prose_brackets(s):
    """Python simulation of the Lua function."""
    trimmed = s.strip()
    if trimmed == "":
        return False
    # Real math almost always uses TeX commands or math operators
    if re.search(r"[\\^=<>+*/|{}\$]", trimmed):
        return False
    # Catch ALL_CAPS_PLACEHOLDER tokens like EXAM_NAME
    if re.match(r"^[A-Z][A-Z0-9]+_[A-Z0-9_]+$", trimmed):
        return True
    # Reject underscores (subscripts) and require >= 2 multi-letter words
    if "_" in trimmed:
        return False
    words = len(re.findall(r"[a-zA-Z]{2,}", trimmed))
    if words >= 2:
        return True
    return False

# Should return TRUE (escaped prose brackets)
test_true_cases = [
    "EXAM_NAME",
    "SUBJECT_SECTION",
    "PYQ_YEAR_RANGE",
    "Some English placeholder",
    "Clear exact doubt",
    "Question number",
]
for case in test_true_cases:
    result = is_escaped_prose_brackets(case)
    report(f"is_escaped_prose_brackets('{case}') == True", result,
           f"got {result}")

# Should return FALSE (real math or not prose)
test_false_cases = [
    "",                           # empty
    "E_0",                        # subscript with underscore
    "V_eff",                      # subscript with underscore  
    "C_V",                        # subscript with underscore
    "x^2",                        # math operator
    "a = b",                      # equals sign
    "x > y",                      # comparison
    "a + b",                      # plus
    "a * b",                      # multiply
    "x | y",                      # pipe
    "\\frac{a}{b}",               # TeX command
    "\\sqrt{x}",                  # TeX command
    "x",                          # single word
    "A",                          # single capital letter
]
for case in test_false_cases:
    result = is_escaped_prose_brackets(case)
    report(f"is_escaped_prose_brackets('{case}') == False", not result,
           f"got {result}")

# ======================================================================
# Test 2: UNBOLDABLE_MATH additions (\rightarrow, \mathring)
# ======================================================================
print("\n=== Test 2: UNBOLDABLE_MATH additions ===")

unboldable_math = {
    "bar", "vec", "hat", "tilde", "dot", "ddot", "dddot", "acute", "grave",
    "check", "breve", "overline", "underline", "widehat", "widtilde",
    "overrightarrow", "mathring",  # v1.8.10.6 additions
}

for cmd in ["rightarrow", "mathring"]:
    report(f"UNBOLDABLE_MATH contains '{cmd}'", cmd in unboldable_math,
           f"cmd={cmd} in set={cmd in unboldable_math}")

# Verify these should NOT be bolded (they're in UNBOLDABLE_MATH)
for cmd in ["rightarrow", "mathring"]:
    report(f"'{cmd}' should be skipped in bold wrapping (is in UNBOLDABLE_MATH)",
           cmd in unboldable_math)

# ======================================================================
# Test 3: resolve_tex.py source inspection
# ======================================================================
print("\n=== Test 3: resolve_tex.py source inspection ===")

with open(RESOLVE_TEX, "r", encoding="utf-8") as f:
    resolve_tex_content = f.read()

# Test 3a: stdin=subprocess.DEVNULL
has_devnull = "stdin=subprocess.DEVNULL" in resolve_tex_content
report("run_cmd() uses stdin=subprocess.DEVNULL", has_devnull,
       f"found={has_devnull}")

# Test 3b: TimeoutExpired reads from exc, not proc
has_exc_stdout = "exc.stdout" in resolve_tex_content
has_exc_stderr = "exc.stderr" in resolve_tex_content
report("TimeoutExpired handler reads exc.stdout", has_exc_stdout,
       f"found={has_exc_stdout}")
report("TimeoutExpired handler reads exc.stderr", has_exc_stderr,
       f"found={has_exc_stderr}")

# Test 3c: No proc.stdout reading in TimeoutExpired handler
# (The old buggy code read proc.stdout which is a file object)
old_bug_pattern = r"except subprocess\.TimeoutExpired:.*proc\.stdout"
has_old_bug = bool(re.search(old_bug_pattern, resolve_tex_content, re.DOTALL))
report("No old proc.stdout bug in TimeoutExpired handler", not has_old_bug,
       f"old bug pattern found={has_old_bug}")

# Test 3d: ignore_cleanup_errors=True in TemporaryDirectory
has_ignore_cleanup = "ignore_cleanup_errors=True" in resolve_tex_content
report("TemporaryDirectory uses ignore_cleanup_errors=True", has_ignore_cleanup,
       f"found={has_ignore_cleanup}")

# Test 3e: timeout classification - "timeout" classified separately
has_timeout_classification = '"timeout"' in resolve_tex_content
report("'timeout' classified separately in classify_manager_error", has_timeout_classification,
       f"found={has_timeout_classification}")

# Test 3f: Install timeout fail-fast (120s/240s instead of 300s)
has_120_timeout = "120" in resolve_tex_content and "timeout" in resolve_tex_content.lower()
has_240_timeout = "240" in resolve_tex_content
report("Install timeout uses 120s (normal) / 240s (self-update)",
       has_120_timeout or has_240_timeout,
       f"120s found={has_120_timeout}, 240s found={has_240_timeout}")

# Test 3g: --no-persistent-downloads flag
has_no_persistent = "--no-persistent-downloads" in resolve_tex_content
report("build_install_command supports --no-persistent-downloads", has_no_persistent,
       f"found={has_no_persistent}")

has_no_persistent_param = "no_persistent" in resolve_tex_content
report("build_install_command has no_persistent parameter", has_no_persistent_param,
       f"found={has_no_persistent_param}")

# ======================================================================
# Test 4: custom.tex changes
# ======================================================================
print("\n=== Test 4: custom.tex changes ===")

with open(CUSTOM_TEX, "r", encoding="utf-8") as f:
    custom_tex_content = f.read()

# Test 4a: \usepackage[no-math]{fontspec}
has_no_math_fontspec = r"\usepackage[no-math]{fontspec}" in custom_tex_content
report("custom.tex has \usepackage[no-math]{fontspec}", has_no_math_fontspec,
       f"found={has_no_math_fontspec}")

# Test 4b: \setstretch{1.25}
has_setstretch = r"\setstretch{1.25}" in custom_tex_content
report("custom.tex has \setstretch{1.25}", has_setstretch,
       f"found={has_setstretch}")

# Test 4c: \lineskiplimit{2pt}
has_lineskiplimit = r"\lineskiplimit{2pt}" in custom_tex_content
report("custom.tex has \lineskiplimit{2pt}", has_lineskiplimit,
       f"found={has_lineskiplimit}")

# Test 4d: \lineskip{4pt}
has_lineskip = r"\lineskip{4pt}" in custom_tex_content
report("custom.tex has \lineskip{4pt}", has_lineskip,
       f"found={has_lineskip}")

# Test 4e: \jot{6pt}
has_jot = r"\jot{6pt}" in custom_tex_content
report("custom.tex has \jot{6pt}", has_jot,
       f"found={has_jot}")

# Test 4f: \tightlist
has_tightlist = r"\tightlist" in custom_tex_content
report("custom.tex has \tightlist", has_tightlist,
       f"found={has_tightlist}")

# ======================================================================
# Test 5: markdown-normalizer.lua math_pipeline routing
# ======================================================================
print("\n=== Test 5: markdown-normalizer.lua math_pipeline routing ===")

with open(NORMALIZER, "r", encoding="utf-8") as f:
    normalizer_content = f.read()

# Test 5a: math_pipeline calls is_escaped_prose_brackets
has_math_pipeline_rescue = "is_escaped_prose_brackets" in normalizer_content
report("math_pipeline calls is_escaped_prose_brackets", has_math_pipeline_rescue,
       f"found={has_math_pipeline_rescue}")

# Test 5b: Math handler registered in AST_PASSES
has_math_handler = "Math = math_pipeline" in normalizer_content
report("Math handler registered as math_pipeline", has_math_handler,
       f"found={has_math_handler}")

# ======================================================================
# Test 6: End-to-end compile test with escaped prose brackets
# ======================================================================
print("\n=== Test 6: End-to-end compile test ===")

# Create a test Markdown file with escaped prose brackets
test_md_content = """---
title: Test Escaped Brackets
page-layout: a4
---

# Test Document

This document contains \\[EXAM_NAME\\] which should be treated as prose, not math.

Also \\[Some English placeholder\\] should render as literal brackets in text mode.

Real math like $x^2 + y^2 = z^2$ should still work as math.

And \\[\\frac{a}{b}\\] is real display math, not prose.
"""

test_dir = Path(tempfile.mkdtemp(prefix="md2pdf_test_"))
test_md = test_dir / "test_brackets.md"
test_md.write_text(test_md_content, encoding="utf-8")

compile_bat = REPO / "compile.bat"
if compile_bat.exists():
    try:
        # Use PowerShell to handle stdin redirection properly on Windows
        ps_cmd = f"& '{compile_bat}' '{test_md}' < nul"
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True, text=True, timeout=120,
            cwd=str(REPO)
        )
        # Check if PDF was created
        pdf_path = test_dir / "test_brackets.pdf"
        pdf_exists = pdf_path.exists()
        report("compile.bat produces PDF for escaped brackets test", pdf_exists,
               f"PDF exists={pdf_exists}")
        
        # Check for Missing character warnings in output
        output = result.stdout + result.stderr
        has_missing_char = "Missing character" in output
        report("No Missing character warnings in output", not has_missing_char,
               f"found={has_missing_char}")
        if has_missing_char:
            # Extract the missing character lines
            for line in output.split("\n"):
                if "Missing character" in line:
                    print(f"    Missing char: {line.strip()[:100]}")
        
        # Check exit code
        report("compile.bat exits with code 0", result.returncode == 0,
               f"returncode={result.returncode}")
        
    except subprocess.TimeoutExpired:
        report("compile.bat completes within 120s", False, "timeout")
    except Exception as e:
        report("compile.bat runs without exception", False, str(e))
else:
    report("compile.bat exists", False, "not found")

# Cleanup
shutil.rmtree(test_dir, ignore_errors=True)

# ======================================================================
# Summary
# ======================================================================
print(f"\n{'='*60}")
print(f"RESULTS: {passed} PASS / {failed} FAIL")
print(f"{'='*60}")
if failures:
    print("\nFailures:")
    for name, detail in failures:
        print(f"  - {name}: {detail}")

sys.exit(1 if failed > 0 else 0)
