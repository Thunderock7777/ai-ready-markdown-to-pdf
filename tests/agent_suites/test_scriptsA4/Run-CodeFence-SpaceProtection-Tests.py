from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

import re

append("## CODE FENCE SPACE PROTECTION — ALL LANGUAGES (no blank lines around fences)")

RESPONSIBLE = [
    "`config\\markdown-normalizer.lua` — `space_fences()` lines 1443-1496 inserts blank lines before/after every fence; `fence_mark()` / `pass_box_fences()` identify box fences",
    "`config\\code-fence-runner.lua` — `LANGS` registry and each `register{}` entry (python/py/python3/py3, c, cpp/c++/cxx/cc, java, mermaid/mmd, latex/tex, latex_unv/tex_unv, htmlsvg/svg, html/htm)",
    "`config\\custom.tex` — renders `marginbox`/`tcolorbox`/`htmlsvg` environments used by the box/svg fence cases",
    "`compile.bat` — reference full pipeline; filter-only cases exercise the same Pandoc first pass",
]


def quote(path, start, end, lang):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    body = "\n".join(f"{i}: {lines[i-1]}" for i in range(start, min(end, len(lines)) + 1))
    return f"**`{path.relative_to(REPO)}` lines {start}-{end}:**\n```{lang}\n{body}\n```"


agent_cfg = REPO / "Agent" / "config"
append("### Source evidence (line-by-line, from refreshed `Agent\\config` copies)\n")
append(quote(agent_cfg / "markdown-normalizer.lua", 1443, 1496, "lua"))
append(quote(agent_cfg / "code-fence-runner.lua", 527, 570, "lua"))
append(quote(agent_cfg / "code-fence-runner.lua", 2055, 2058, "lua"))
append(quote(agent_cfg / "markdown-normalizer.lua", 307, 389, "lua"))
append(quote(agent_cfg / "markdown-normalizer.lua", 1858, 1865, "lua"))


def esc_latex(s):
    return re.escape(s).replace("_", r"\\_")


def fence_case(name, lang, attrs, body, checks, not_checks=None):
    fixture = (
        f"Intro {name} text.\n"
        f"```{lang}{attrs}\n{body}\n```\n"
        f"After {name} text.\n"
    )
    expected = checks + [r"After " + esc_latex(name) + r" text\."]
    filter_case(
        "SPACE_" + name, "§11.1a space_fences protection + §11.2 LANGS dispatch",
        fixture,
        f"fence `{lang}{attrs}` touched by text on both sides is still parsed as a block",
        checks=expected,
        not_checks=not_checks or [r"```" + re.escape(lang)],
        responsible=RESPONSIBLE,
        report_extras=["No blank lines were authored before/after the fence; space_fences() must insert them."],
    )


# executable languages (run=false avoids child processes while exercising fence parsing)
for name, lang in [
    ("python", "python"), ("py3_alias", "py3"), ("c", "c"), ("cpp", "cpp"),
    ("cxx_alias", "cxx"), ("java", "java"), ("mermaid", "mermaid"), ("mmd_alias", "mmd"),
]:
    fence_case(name, lang, " run=false", f"SPACE_MARKER_{name.upper()}",
               [r"SPACE\\_MARKER\\_" + esc_latex(name.upper())])

# non-executable languages
fence_case("latex", "latex", "", r"\textbf{LATEXSPACE}",
           [r"LATEXSPACE"])
fence_case("tex_alias", "tex", "", r"\textbf{TEXSPACE}",
           [r"TEXSPACE"])

latex_unv_fixture = (
    "Intro unv text.\n"
    "```latex_unv\n"
    r"\newcommand{\wbspace}{UNVMARK}" + "\n"
    r"\begin{document}" + "\n"
    r"Body \wbspace." + "\n"
    r"\end{document}" + "\n"
    "```\n"
    "After unv text.\n"
)
filter_case(
    "SPACE_latex_unv", "§11.2b latex_unv with begin/end boundary",
    latex_unv_fixture, "latex_unv fence touched by text is still parsed as a block",
    checks=[r"Body \\wbspace\.", r"UNVMARK", r"After unv text\."],
    responsible=RESPONSIBLE,
)

fence_case("htmlsvg", "htmlsvg", "", r"\begin{tikzpicture}" + "\n" + r"\draw (0,0)--(1,1);" + "\n" + r"\end{tikzpicture}",
           [r"\\begin\{htmlsvg\}", r"draw"])
fence_case("svg_alias", "svg", "", r"\begin{tikzpicture}" + "\n" + r"\draw (0,0)--(1,1);" + "\n" + r"\end{tikzpicture}",
           [r"\\begin\{htmlsvg\}"])
fence_case("text", "text", "", "TEXTSPACE",
           [r"TEXTSPACE"])
fence_case("unknownlang", "unknownlang", "", "UNKNOWNSPACE",
           [r"UNKNOWNSPACE"])

# html fence -> A4 placeholder
filter_case(
    "SPACE_html", "§11.2d html fence placeholder",
    "Intro html text.\n```html title=SpaceHtml\n<p>HTMLSPACE</p>\n```\nAfter html text.\n",
    "html fence with adjacent text still becomes the Interactive HTML placeholder",
    checks=[r"Interactive HTML", r"SpaceHtml", r"After html text\."],
    not_checks=[r"<p>HTMLSPACE</p>", r"```html"],
    responsible=RESPONSIBLE,
)

# box fences (handled by normalizer pass_box_fences, not LANGS)
for name, lang, env in [("marginbox", "marginbox", "marginbox"),
                        ("tcolorbox", "tcolorbox", "tcolorbox"),
                        ("vbox", "vbox", "tcolorbox")]:
    fence_case(name, lang, " title=SpaceBox", f"BOXSPACE_{name.upper()}",
               [r"\\begin\{" + env + r"\}", r"BOXSPACE\\_" + re.escape(name.upper())])

# 4-tick fence with touching text
filter_case(
    "SPACE_four_tick", "§11.5a fence_mark 4-tick open/close",
    "Intro four tick.\n````text\nFOURTICKSPACE\n````\nAfter four tick.\n",
    "4-tick fence with adjacent text is parsed as one code block",
    checks=[r"FOURTICKSPACE", r"After four tick\."],
    not_checks=[r"````"],
    responsible=RESPONSIBLE,
)

# fenced div block (space_fences also pads ::: blocks)
filter_case(
    "SPACE_div", "§11.5b box div boundary padding",
    "Intro div.\n::: {.box title=\"SpaceDiv\"}\nDIVSPACE\n:::\nAfter div.\n",
    "fenced div touched by text still becomes a box environment",
    checks=[r"\\begin\{marginbox\}", r"DIVSPACE", r"After div\."],
    not_checks=[r":::"],
    responsible=RESPONSIBLE,
)

# ---------- YAML fences: why they behave differently ----------
# extract_yaml_fences runs BEFORE space_fences (clean() lines 1860-1862), so
# metadata YAML fences are consumed and never need padding. run=false YAML fences
# are explicitly preserved and therefore DO go through space_fences.
filter_case(
    "SPACE_yaml_meta", "§11.1a extract_yaml_fences before space_fences",
    "Intro yaml meta.\n```yaml\ntitle: SpaceMeta\n```\nAfter yaml meta.\n",
    "metadata yaml fence adjacent to text is extracted before padding and still sets metadata",
    checks=[r"SpaceMeta", r"After yaml meta\."],
    not_checks=[r"```yaml"],
    responsible=RESPONSIBLE,
    report_extras=[
        "Source reason: extract_yaml_fences() (markdown-normalizer.lua:337-389) removes metadata YAML fences from the text before space_fences() runs, so padding is not needed and not applied.",
    ],
)

filter_case(
    "SPACE_yaml_run_false", "§11.1a preserved yaml run=false + space_fences",
    "Intro yaml verbatim.\n```yaml run=false\nYAMLSPACE: true\n```\nAfter yaml verbatim.\n",
    "yaml run=false fence is preserved as a code block and still gets space protection",
    checks=[r"YAMLSPACE", r"After yaml verbatim\."],
    not_checks=[r"```yaml run=false"],
    responsible=RESPONSIBLE,
    report_extras=[
        "Source reason: is_yaml_metadata_opener() returns is_yaml=false when run=false is present (markdown-normalizer.lua:320-322), so the fence stays in text and space_fences() pads it.",
    ],
)

filter_case(
    "SPACE_yaml_tilde", "§11.1a ~~~yaml metadata fence",
    "Intro yaml tilde.\n~~~yaml\ntitle: SpaceTildeMeta\n~~~\nAfter yaml tilde.\n",
    "tilde yaml metadata fence adjacent to text is also extracted before spacing",
    checks=[r"SpaceTildeMeta", r"After yaml tilde\."],
    not_checks=[r"~~~yaml"],
    responsible=RESPONSIBLE,
)

filter_case(
    "SPACE_yaml_unclosed", "§11.1a unclosed yaml fence re-emitted to space_fences",
    "Intro yaml open.\n```yaml\ntitle: SpaceOpen\nAfter yaml open.\n",
    "unclosed yaml fence is re-emitted by extract_yaml_fences and then padded by space_fences",
    checks=[r"SpaceOpen", r"After yaml open\."],
    responsible=RESPONSIBLE,
    report_extras=[
        "Source reason: extract_yaml_fences() lines 381-386 re-emit opener + buffered YAML lines when no closer is found, so space_fences() sees them.",
    ],
)

print("code-fence space-protection tests done.")
