from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## FULL `compile.bat` A4 PDF TESTS")

pdf_case("REPDF_a4_basic_markdown", "§11.0 + §11.1 + §11.2 + §11.3 + §11.4", """# A4 Heading

Paragraph with **bold**, *italic*, `code`, [link](https://example.com/?utm_source=x), α + β ≤ γ.

- bullet one
- bullet two

1. first
2. second

| A | B |
|---|---|
| 1 | 2 |

$$x^2 + y^2 = z^2$$
""", "full A4 pipeline; custom.tex; XeLaTeX passes; PDF output",
    pdf_checks=["A4 Heading", "bullet one", "first", "2"], log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"])

pdf_case("REPDF_a4_fenced_yaml_title", "§11.1a C2 + §11.1b S4 + custom.tex", """```yaml
title: Fenced PDF Title
author: Agent
header-left: Custom Notes
fontsize: 11pt
title-rule: true
```

# Body

Fenced YAML title test.
""", "fenced yaml metadata; title-rule; header-left; fontsize", pdf_checks=["Fenced PDF Title", "Agent", "Custom Notes", "Body"])

pdf_case("REPDF_a4_invalid_page_layout", "§11.0 A4-INVALID", """```yaml
page-layout: not-a-layout
```

# Body

Invalid page-layout must remain A4.
""", "invalid page-layout warn+A4", pdf_checks=["Body", "Invalid page-layout"], log_checks=[r"unsupported page-layout 'not-a-layout'; using A4"])

pdf_case("REPDF_a4_classic_yaml_not_recognized", "§11.1a C2", """---
title: Classic Title
---

# Body

Classic YAML not recognized.
""", "classic YAML not recognized", pdf_checks=["title: Classic Title", "Classic YAML not recognized"])

pdf_case("REPDF_a4_scrub_markdown", "§11.1a SCRUB + Stage B", ("A\u00a0B\u2009C 😀 [cite_start] [source: 1] H<sub>2</sub>O x<sup>2</sup> line1<br>line2\n\n`x^2` `a_b`\n\n" + r"Eq.~\eqref{eq1} \ref*{fig1} \cite*{key}" + "\n"), "scrub rules; HTML leftovers; math; starred commands")

pdf_case("REPDF_a4_latex_fence", "§11.2a Q4/Q5 + §11.2d L1-L6", """```latex
\\usepackage{amssymb}
$x+1$
\\begin{center}
Centered LaTeX.
\\end{center}
```
""", "latex rendered not executed; imports hoisted; protected commands ignored")

pdf_case("REPDF_a4_latex_unv_fence", "§11.2b latex_unv + §11.2d LU", """```latex_unv
\\newcommand{\\foo}{bar}
\\usepackage{amssymb}
Body \\foo.
```
""", "latex_unv permeable preamble; header-includes")

pdf_case("REPDF_a4_htmlsvg_fence", "§11.2b htmlsvg + §11.2d HS + custom.tex htmlsvg", """```htmlsvg
\\begin{tikzpicture}
\\draw (0,0)--(1,1);
\\end{tikzpicture}
```
""", "htmlsvg PDF-native passthrough")

pdf_case("REPDF_a4_html_fence", "§11.2b html + §11.2d HT", """```{.html title="My Interactive"}
<p>hi</p>
```
""", "html A4 placeholder not raw HTML; quoted title", pdf_checks=["Interactive HTML", "My Interactive"], pdf_not_checks=["<p>hi</p>"])

pdf_case("REPDF_a4_html_unquoted_title_bug", "§11.5a normalize_fence_attributes fix", """```html title=My Interactive
<p>hi</p>
```
""", "unquoted multi-word title quoted; placeholder rendered", pdf_checks=[r"Interactive HTML: My Interactive"], pdf_not_checks=[r"\{.html title=My Interactive\}"])

pdf_case("REPDF_a4_run_false_unknown", "§11.2a Q1/Q2/Q3", """```latex run=false
\\textbf{raw}
```

```unknownlang
hello
```

```text
text hello
```
""", "run=false; unknown; text unchanged")

pdf_case("REPDF_a4_marginbox", "§11.0 A4-MARGINBOX + §11.5b + custom.tex marginbox", """```marginbox title=Test
Margin body.
```
""", "marginbox; extra XeLaTeX passes; A4 no whiteboard width")

pdf_case("REPDF_a4_marginbox_nested", "§11.5b marginbox LIFO", """```marginbox title=Outer
Outer.

```marginbox title=Inner
Inner.
```
```
""", "nested marginbox; LIFO; extra passes")

pdf_case("REPDF_a4_tcolorbox", "§11.5b tcolorbox->vbox + custom.tex tcolorbox", """```tcolorbox title=Test
T body.
```
""", "tcolorbox->vbox class->tcolorbox env")

pdf_case("REPDF_a4_vbox", "§11.5b vbox + custom.tex tcolorbox", """```vbox
V body.
```
""", "vbox class->tcolorbox env")

pdf_case("REPDF_a4_box_classes", "§11.1b B4 div_fix + custom.tex", """::: warning
Warn body.
:::

::: {.marginbox title="Note"}
Margin body.
:::
""", "div_fix classes; marginbox; no silent loss")

# ===================== executable fences on full A4 PDF =====================
pdf_case("REPDF_a4_python_pdf", "§11.2b python + §11.2c run_exec + §11.2d render + §11.5c PY_TEMPLATE", """```python trusted=true show=true output=true
print("PY_OUTPUT_MARKER")
```
""", "Python executable; OUTPUT; source shown; trusted skips normal consent; compile.bat confirm=1", feed_yes=True)

pdf_case("REPDF_a4_python_hide_output", "§11.2c render output=false show=false", """```python trusted=true show=false output=false
print("HIDDEN_MARKER")
```
""", "show=false output=false", feed_yes=True)

pdf_case("REPDF_a4_python_maxlines", "§11.2c render maxlines", """```python trusted=true maxlines=1
print("LINE1")
print("LINE2")
print("LINE3")
```
""", "maxlines=1 output truncation", feed_yes=True)

pdf_case("REPDF_a4_python_error", "§11.2c render error default", """```python trusted=true
raise ValueError("BOOM_MARKER")
```
""", "failed block error output; nothing cached; PDF still produced", feed_yes=True)

pdf_case("REPDF_a4_python_error_false", "§11.2c render error=false", """```python trusted=true error=false
raise ValueError("BOOM_MARKER")
```
""", "error=false hides error output", feed_yes=True)

pdf_case("REPDF_a4_c_pdf", "§11.2b c + run_exec", """```c trusted=true
#include <stdio.h>
int main(){ printf("C_OUTPUT_MARKER\\n"); return 0; }
```
""", "C fence dispatch; gcc present -> successful execution with output", feed_yes=True, pdf_checks=["C_OUTPUT_MARKER"], pdf_not_checks=["C error - this block did not finish"], log_checks=[r"C_COMPILER|gcc"])

pdf_case("REPDF_a4_cpp_pdf", "§11.2b cpp + run_exec", """```cpp trusted=true
#include <iostream>
int main(){ std::cout << "CPP_OUTPUT_MARKER\\n"; }
```
""", "C++ fence dispatch; g++ present -> successful execution with output", feed_yes=True, pdf_checks=["CPP_OUTPUT_MARKER"], pdf_not_checks=["C++ error - this block did not finish"], log_checks=[r"CPP_COMPILER|g\+\+"])

pdf_case("REPDF_a4_java_pdf", "§11.2b java + run_exec", """```java trusted=true
public class Main { public static void main(String[] args){ System.out.println("JAVA_OUTPUT_MARKER"); } }
```
""", "Java fence dispatch; javac absent on this device -> expected error block, not execution PASS", feed_yes=True, pdf_checks=["Java error - this block did not finish"], log_checks=[r"JAVA_RUNNER|java"])

pdf_case("REPDF_a4_mermaid_pdf", "§11.2b mermaid + run_exec", """```mermaid
flowchart TD
  A --> B
```
""", "Mermaid rendered via mmdc; no consent; PDF text should include diagram labels", pdf_checks=["A", "B"], log_checks=[r"PDF   :"])

# ===================== expanded PDF checks grounded in config/compile.bat =====================
pdf_case("REPDF_a4_error_recovery", "§11.3 + §11.4 error-annotator", """```latex
\\thiscommanddoesnotexist
Visible body.
```
""", "undefined command in body -> [!!!] recovery PDF", pdf_checks=[r"\[!!!\]", "Visible body"], log_checks=[r"XeLaTeX error recovery pass", r"LaTeX errors were mapped into the PDF"])

pdf_case("REPDF_a4_marginbox_extra_passes", "§11.0 A4-MARGINBOX / compile.bat findstr", """```marginbox title=ExtraPass
Body.
```
""", "marginbox triggers extra XeLaTeX passes", pdf_checks=["ExtraPass", "Body"], log_checks=[r"--- XeLaTeX pass 1 ---", r"--- XeLaTeX pass 2 ---"])

pdf_case("REPDF_a4_python_cache_hit", "§11.2c E2 cache reuse", """```python trusted=true
print("CACHE_REUSE_MARKER")
```
""", "second identical Python block should reuse cache", feed_yes=True, report_extras=["Run this file twice to observe cache-hit log; single run records baseline."])

pdf_case("REPDF_a4_multi_input_order", "§11.4 compile.bat PANDOC_INPUTS order", "# First\n\nFirst body.\n", "multi-input PDF order check requires companion file", assets={"second.md": "## Second\n\nSecond body.\n"}, report_extras=["Use Run-A4-Extra-Remainder.py for true multi-input invocation; here companion asset documents order source."])

print("A4 PDF tests done.")
