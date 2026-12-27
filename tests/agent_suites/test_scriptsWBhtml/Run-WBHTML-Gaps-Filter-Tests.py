import shutil
from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-WBHTML-Tests.py").read_text(encoding="utf-8"))

append("## WHITEBOARD_HTML EXTRA COVERAGE — FILTER-STAGE GAPS")

META = "```yaml\ntitle: Gap Test\npage-layout: whiteboard_html\n```\n\n"

# executable fences under whiteboard_html (same code-fence-runner as A4)
filter_case(
    "NG1_python_exec", "§14.5 code-fence-runner executables identical to A4",
    META + "```python trusted=true show=true output=true\nprint(\"PY_EXEC_MARKER\")\n```\n",
    "python executes under whiteboard_html; OUTPUT/SHOW rendered into HTML-bound .tex",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"PY\\_EXEC\\_MARKER", r"OUTPUT"],
)

C_HAS_GCC = shutil.which("gcc") is not None
filter_case(
    "NG1_c_exec_no_gcc" if not C_HAS_GCC else "NG1_c_exec_with_gcc",
    "§14.5 c fence dispatch (toolchain-aware)",
    META + "```c trusted=true\n#include <stdio.h>\nint main(){printf(\"C_MARKER\\n\");return 0;}\n```\n",
    "c fence dispatched; gcc present -> OUTPUT marker; gcc absent -> error block",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"C\\_MARKER" if C_HAS_GCC else r"C error - this block did not finish"],
)

C_HAS_GPP = shutil.which("g++") is not None
filter_case(
    "NG1_cpp_exec_no_gpp" if not C_HAS_GPP else "NG1_cpp_exec_with_gpp",
    "§14.5 cpp fence dispatch (toolchain-aware)",
    META + "```cpp trusted=true\n#include <iostream>\nint main(){std::cout << \"CPP_MARKER\";}\n```\n",
    "cpp fence dispatched; g++ present -> OUTPUT marker; g++ absent -> error block",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"CPP\\_MARKER" if C_HAS_GPP else r"C\+\+ error - this block did not finish"],
)

C_HAS_JAVAC = shutil.which("javac") is not None
filter_case(
    "NG1_java_exec_no_javac" if not C_HAS_JAVAC else "NG1_java_exec_with_javac",
    "§14.5 java fence dispatch (toolchain-aware)",
    META + "```java trusted=true\npublic class Main{public static void main(String[] a){System.out.println(\"JAVA_MARKER\");}}\n```\n",
    "java fence dispatched; javac present -> OUTPUT marker; javac absent -> error block",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"JAVA\\_MARKER" if C_HAS_JAVAC else r"Java error - this block did not finish"],
)

C_HAS_MMDC = shutil.which("mmdc") is not None
filter_case(
    "NG1_mermaid_exec", "§14.5 mermaid fence under whiteboard_html",
    META + "```mermaid\nflowchart TD\n  A --> B\n```\n",
    "mermaid rendered via mmdc when present; graceful error block otherwise",
    checks=[r"WHITEBOARD_HTML_LAYOUT", r"includegraphics|\.svg" if C_HAS_MMDC else r"Mermaid error - this block did not finish"],
)

# inline_html_assets missing-asset non-fatal path
filter_case(
    "NG1_html_missing_asset_warn", "§14.5 inline_html_assets missing local asset",
    META + "```html title=MissingAsset\n<link rel=\"stylesheet\" href=\"does-not-exist.css\">\n<p>Body</p>\n```\n",
    "missing asset warns but wbhtmlembed still emitted (inlined count 0)",
    checks=[r"\\begin\{wbhtmlembed\}", r"\|0\|"],
    log_checks=[r"\[html\] Missing local asset\(s\) for 'MissingAsset'"],
)

# source map (VS Code preview path, not compile.bat)
filter_case(
    "NG1_source_map", "§14.5 MD2PDF_SOURCE_MAP_JSON produced by normalizer",
    META + "```marginbox title=MapBox\nBody.\n```\n\n```python run=false\nprint('code')\n```\n",
    "source map contains anchors, boxes and codeSpans",
    checks=[r"\\begin\{marginbox\}", r"MapBox"],
    source_map=True,
    source_map_checks=[r'"anchors"', r'"boxes"', r'"codeSpans"'],
    report_extras=["compile.bat does not set MD2PDF_SOURCE_MAP_JSON; VS Code preview does. Harness sets it explicitly."],
)

print("WBHTML filter-gap tests done.")
