from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# The A4 harness defaults TEST_MD to the repo root; the catalogue requires the folder log.
TEST_MD = Path(__file__).resolve().parent / "test.md"

# Deep probes of the "permeable stripping" logic for latex / latex_unv in the
# standard (old) workflow: what is hard-coded and what is derived from custom.tex.
append("## PERMEABLE STRIPPING DEEP (latex / latex_unv vs custom.tex, standard workflow)")

BASE_RESP = [
    "`Agent\\workflow.md` §11.2d lines 690-709 and §11.4 line 723 (fence order)",
    "`config\\code-fence-runner.lua` `process_code_block` 2367-2395; `render_latex_unv` 1382-1427; `render_latex` 1429-1484; `add_latex_preamble` 2397-2412",
    "`config\\custom.tex` (registry source): geometry 156, math packages 167-171, newtheorems 189-197, htmlsvg env 200, NoCaptionTableBegin 567",
    "`config\\markdown-normalizer.lua` (upstream: YAML/header-includes merge)",
    "`compile.bat` line 33 (sets MD2PDF_TEMPLATE_PATH) and line 185 (pandoc + both filters + --template=custom.tex)",
]

EMPTY_TPL = ROOT / "ps_empty_template.tex"
write_utf8(EMPTY_TPL, "")

# ---- 1. documentclass: hard-coded regex strip ----
filter_case(
    "PS1_docclass_hardcoded",
    "§11.2d strip_documentclass (hard-coded)",
    "```latex_unv\n\\documentclass{letter}\n\\newcommand{\\psunvA}{PSVALUEA}\n"
    "\\begin{document}\nBody A.\n\\end{document}\n```\n",
    "latex_unv documentclass is removed by a hard-coded regex; user macro survives",
    checks=[r"\\newcommand\{\\psunvA\}\{PSVALUEA\}", r"\\documentclass\[a4paper,12pt\]\{article\}"],
    not_checks=[r"\\documentclass\{letter\}"],
    log_not_checks=[r"universal permeables require latex_unv"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `strip_documentclass` 1262-1266; call site `render_latex_unv` 1408",
    ],
)

# ---- 2. duplicate definitions vs custom.tex: template-registry logic ----
filter_case(
    "PS2_dup_defs_template_registry",
    "§11.2d strip_template_duplicate_definitions (template_registry)",
    "```latex_unv\n\\newenvironment{htmlsvg}{BEGINX}{ENDX}\n"
    "\\newtheorem{theorem}{UserTheorem}\n\\newcommand{\\NoCaptionTableBegin}{USERBEGIN}\n"
    "\\newcommand{\\psuniqueB}{PSVALUEB}\n\\begin{document}\nBody B.\n\\end{document}\n```\n",
    "definitions already provided by custom.tex are removed; unique user macro survives",
    checks=[r"\\newcommand\{\\psuniqueB\}\{PSVALUEB\}"],
    not_checks=[r"BEGINX", r"USERBEGIN", r"UserTheorem"],
    log_checks=[r"ignored preamble definitions already provided by custom\.tex in latex_unv block:"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `template_registry` 1127-1151 (reads $MD2PDF_TEMPLATE_PATH, strips comments, kpsewhich \\IfFileExists, scans usepackage/definitions 1074-1125); `strip_template_duplicate_definitions` 1153-1199; `warn_ignored_template_definitions` 1201-1206",
    ],
    report_extras=[
        "Expected removals: \\begin{htmlsvg} (custom.tex 200), \\begin{theorem} (custom.tex 189-197), "
        "\\NoCaptionTableBegin (custom.tex 567).",
    ],
)

# ---- 3. managed packages vs custom.tex: literal package-name registry ----
filter_case(
    "PS3_managed_package_literal_registry",
    "§11.2d filter_template_package_import / imports in place (template packages)",
    "```latex_unv\n\\usepackage{geometry}\n\\usepackage{psuniquepkg}\n"
    "\\usepackage{amsmath}\n\\begin{document}\nBody C.\n\\end{document}\n```\n",
    "package in custom.tex dropped; unmanaged kept; transitive-only amsmath kept",
    checks=[r"\\usepackage\{psuniquepkg\}", r"\\usepackage\{amsmath\}"],
    not_checks=[r"\\usepackage\{geometry\}"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `filter_template_package_import` 1210-1228; `filter_template_package_imports_in_place` 1242-1259; registry packages scan 1074-1113",
        "`config\\custom.tex` `\\usepackage{mathtools}` 167 (loads amsmath but the registry only records the literal `mathtools`)",
    ],
    report_extras=[
        "custom.tex emits geometry with options, so a plain `\\usepackage{geometry}` can only come from the fence; "
        "its absence proves the fence copy was dropped.",
        "amsmath is loaded transitively by mathtools but is NOT a literal custom.tex package, so the registry keeps it "
        "-> the check is literal-text based, not dependency-aware.",
    ],
)

# ---- 4. mixed import: managed name dropped, unmanaged name kept ----
filter_case(
    "PS4_mixed_import_split",
    "§11.2d extract_imports + add_latex_fence_imports (mixed package list)",
    "```latex\n\\usepackage{geometry,psmixedpkg}\n\\begin{document}\nBody D.\n\\end{document}\n```\n",
    "one \\usepackage list is split: managed geometry dropped, psmixedpkg hoisted",
    checks=[r"\\usepackage\{psmixedpkg\}"],
    not_checks=[r"\\usepackage\{geometry,psmixedpkg\}", r"\\usepackage\{geometry\}"],
    log_not_checks=[r"universal permeables require latex_unv"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `extract_imports` 1022-1041; `add_latex_fence_imports` 1230-1238; `filter_template_package_import` 1210-1228",
    ],
)

# ---- 5. scaffolding macros: hard-coded list ----
filter_case(
    "PS5_scaffolding_hardcoded",
    "§11.2d strip_template_protected_commands (hard-coded SCAFFOLDING/TEMPLATE_PROTECTED)",
    "```latex_unv\n\\title{My Title}\n\\author{Me}\n\\date{2026}\n\\maketitle\n"
    "\\tableofcontents\n\\newcommand{\\psscaffold}{PSVALUE}\n"
    "\\begin{document}\nBody E.\n\\end{document}\n```\n",
    "title/author/date/maketitle/tableofcontents are stripped and warned by a hard-coded list",
    checks=[r"\\newcommand\{\\psscaffold\}\{PSVALUE\}"],
    not_checks=[r"My Title"],
    log_checks=[r"ignored template-protected commands in latex_unv block:"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `SCAFFOLDING_MACROS` 711-720; `TEMPLATE_PROTECTED_MACROS` 736-739; `strip_template_protected_commands` 941-994; call site 2376-2382",
    ],
)

# ---- 6. scaffolding redefinition: strip runs first, so the fence still renders ----
filter_case(
    "PS6_scaffolding_redefinition_stripped_first",
    "§11.2d strip_template_protected_commands runs before has_scaffolding_redefinition",
    "```latex\n\\begin{document}\n\\renewcommand{\\title}{HACK}\nBody F.\n\\end{document}\n```\n",
    "plain \\renewcommand{\\title} is stripped first, so the fence still renders (strip order)",
    checks=[r"Body F\."],
    not_checks=[r"HACK"],
    log_checks=[r"ignored template-protected commands in latex block:", r"\\title"],
    log_not_checks=[r"redefines template scaffolding macro"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `strip_template_protected_commands` 941-994; call site 2376-2382; `has_scaffolding_redefinition` 722-734; call site 2384-2390",
    ],
    report_extras=[
        "The protected-command strip removes the \\renewcommand first, so has_scaffolding_redefinition finds nothing; "
        "the body still renders. The listing branch is reachable for htmlsvg (next case), where the strip is not applied.",
    ],
)

# ---- 6b. htmlsvg has no scaffolding strip, so redefinition -> listing ----
filter_case(
    "PS6b_htmlsvg_scaffolding_listing",
    "§11.2d has_scaffolding_redefinition -> code listing (htmlsvg path)",
    "```htmlsvg\n\\renewcommand{\\title}{HACK2}\n```\n",
    "htmlsvg redefining a scaffolding macro is downgraded to a code listing",
    checks=[r"HACK2"],
    log_checks=[r"htmlsvg block redefines template scaffolding macro", r"\\title",
                r"rendering as code listing \(run=false\)"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `has_scaffolding_redefinition` 722-734; call site 2384-2390 (strip 2376-2382 applies only to latex/latex_unv)",
    ],
)

# ---- 7. duplicate definition in a standard latex fence (pre-begin) ----
filter_case(
    "PS7_std_latex_dup_definition",
    "§11.2d render_latex duplicate strip before strict-gate evaluation",
    "```latex\n\\newenvironment{htmlsvg}{BEGINY}{ENDY}\n\\begin{document}\nBody G.\n\\end{document}\n```\n",
    "duplicate definition is removed before the strict gate, so the fence stays rendered",
    checks=[r"Body G\."],
    not_checks=[r"BEGINY"],
    log_checks=[r"ignored preamble definitions already provided by custom\.tex in latex block:"],
    log_not_checks=[r"universal permeables require latex_unv"],
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `render_latex` 1429-1484 (strip 1444-1447 then strict gate 1451-1454)",
    ],
)

# ---- 8. empty template: template-derived checks vanish, hard-coded checks stay ----
filter_case(
    "PS8_empty_template_proves_derivation",
    "§11.2d template_registry unavailable -> template checks disabled; hard-coded strips remain",
    "```latex_unv\n\\usepackage{geometry}\n\\newenvironment{htmlsvg}{BEGINZ}{ENDZ}\n"
    "\\title{NoTplTitle}\n\\newcommand{\\psuniqueH}{PSVALUEH}\n"
    "\\begin{document}\nBody H.\n\\end{document}\n```\n",
    "with MD2PDF_TEMPLATE_PATH empty: geometry + htmlsvg duplicate kept, scaffolding still stripped",
    checks=[r"\\usepackage\{geometry\}", r"BEGINZ", r"\\newcommand\{\\psuniqueH\}\{PSVALUEH\}"],
    not_checks=[r"NoTplTitle"],
    log_checks=[r"ignored template-protected commands in latex_unv block:"],
    log_not_checks=[r"ignored preamble definitions already provided by custom\.tex"],
    env_extra={"MD2PDF_TEMPLATE_PATH": str(EMPTY_TPL)},
    responsible=BASE_RESP + [
        "`config\\code-fence-runner.lua` `template_registry` 1127-1151 (empty path 1133-1138); hard-coded `strip_template_protected_commands` 941-994",
    ],
    report_extras=[
        "This isolates the split: duplicate-definition and managed-package checks disappear with the template, "
        "while documentclass and scaffolding strips still run -> template-derived vs hard-coded.",
    ],
)

print("permeable_strip_deep_tests done.")
