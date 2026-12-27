from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# §6: append to the A4 folder log, not a stray root test.md.
TEST_MD = Path(__file__).resolve().parent / "test.md"
AGENT_CFG = REPO / "config"


def quote(path, start, end, lang="lua"):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = max(1, start), min(end, len(lines))
    body = "\n".join(f"{i}: {lines[i-1]}" for i in range(lo, hi + 1))
    return f"**`{path.relative_to(REPO)}` lines {lo}-{hi}:**\n```{lang}\n{body}\n```"


RESP = [
    "`config\\code-fence-runner.lua` lines 534-575 (C: has_c_main, c_template, c_command, register) and 621-686 (Java: detect_java_class, has_java_main, java_template, java_script_file, java_command, register) — direct implementers",
    "`config\\markdown-normalizer.lua` — upstream filter #1 (fence parsing / space_fences)",
    "`config\\custom.tex` — Pandoc template receiving the generated OUTPUT/error blocks",
    "`compile.bat` lines 93-94 / 122-129 — C_COMPILER=gcc, JAVA_RUNNER=java, JAVAC_COMPILER=javac defaults and MD2PDF_CONFIRM_* consent",
    "`config\\error-annotator.lua` — PDF recovery node (full compile cases only)",
    "`Agent\\workflow.md` §11.2 / nodes C1-C2 — A4 pipeline and language registry mapping",
    "`Agent\\test_catalogue.md` §6 — mandatory test procedure and report fields",
]

append("## C AND JAVA CODE FENCES — REAL SAMPLE EXECUTION (A4 PDF)")
append(
    "Environment evidence: `gcc` = GCC 15.1.0 (D:\\VS Code\\msys64\\usr\\bin\\gcc.exe); "
    "`java` = Java 1.8.0_401; `javac` NOT on PATH; JDK 11 single-file mode unavailable. "
    "Consent forced via MD2PDF_CONFIRM_EXEC/C/JAVA=1. Source evidence quoted below from "
    "refreshed Agent\\config copies (SHA-256 verified by pre-flight)."
)
append(quote(AGENT_CFG / "code-fence-runner.lua", 534, 575))
append(quote(AGENT_CFG / "code-fence-runner.lua", 621, 686))
append(quote(REPO / "compile.bat", 90, 100, "bat"))

# ---------------------------------------------------------------------------
# Filter-level: generated .tex (real code execution via gcc; java fails on 1.8)
# ---------------------------------------------------------------------------
c_main = """```c trusted=true
#include <stdio.h>
int main(void){ printf("C_MARKER\\n"); return 0; }
```
"""
filter_case("CJAVA_c_main_run", "§11.2b c run_exec / c_command", c_main,
            "C sample with main compiles and runs via gcc; OUTPUT captured in .tex",
            checks=[r"OUTPUT:", r"C.{0,4}MARKER"],
            not_checks=[r"C error - this block did not finish"],
            responsible=RESP,
            report_extras=["Real gcc execution; no mocked output."])

c_nomain = """```c trusted=true
printf("C_NOMAIN_MARKER\\n");
```
"""
filter_case("CJAVA_c_nomain_wrapper", "§11.2b c_template wrapper", c_nomain,
            "C body without main is wrapped by stdio scaffold and executes",
            checks=[r"OUTPUT:", r"C.{0,4}NOMAIN.{0,4}MARKER"],
            not_checks=[r"C error - this block did not finish"],
            responsible=RESP)

c_run_false = """```c run=false
#include <stdio.h>
int main(void){ printf("C_LISTING_MARKER\\n"); return 0; }
```
"""
filter_case("CJAVA_c_run_false", "§11.2a run=false short-circuit", c_run_false,
            "run=false keeps the C code as a source listing; no execution/OUTPUT",
            checks=[r"C.{0,4}LISTING.{0,4}MARKER", r"C\\_LISTING"],
            not_checks=[r"OUTPUT:", r"C error - this block did not finish"],
            responsible=RESP)

c_bad_compiler = """```c trusted=true
#include <stdio.h>
int main(void){ printf("C_BAD\\n"); return 0; }
```
"""
filter_case("CJAVA_c_bad_compiler", "§11.2b C_COMPILER env / run_exec error path", c_bad_compiler,
            "nonexistent C_COMPILER produces a C error block, no OUTPUT",
            env_extra={"C_COMPILER": "zz_no_c_compiler_zz"},
            checks=[r"C error - this block did not finish"],
            not_checks=[r"OUTPUT:"],
            log_checks=[r"zz_no_c_compiler_zz|not recognized|not found"],
            responsible=RESP)

c_show_true = """```c trusted=true show=true output=false
#include <stdio.h>
int main(void){ printf("C_SHOW_MARKER\\n"); return 0; }
```
"""
filter_case("CJAVA_c_show_true_output_false", "§11.2c show=true / output=false", c_show_true,
            "show=true keeps source; output=false hides captured C output",
            checks=[r"C.{0,4}SHOW.{0,4}MARKER"],
            not_checks=[r"OUTPUT:"],
            responsible=RESP)

java_main = """```java trusted=true
public class Main { public static void main(String[] args){ System.out.println("JAVA_MARKER"); } }
```
"""
filter_case("CJAVA_java_main", "§11.2b java run_exec / java_command", java_main,
            "Java sample with main: Java 8 + no javac cannot run .java directly -> error block",
            checks=[r"Java error - this block did not finish"],
            not_checks=[r"OUTPUT:"],
            log_checks=[r"Java exited with an error|Could not find or load main class"],
            responsible=RESP,
            report_extras=["JDK 11 single-file fallback unavailable: java is 1.8.0_401."])

java_nomain = """```java trusted=true
System.out.println("JAVA_NOMAIN_MARKER");
```
"""
filter_case("CJAVA_java_nomain_wrapper", "§11.2b java_template wrapper", java_nomain,
            "Java body without main is wrapped in public class Main; still fails on Java 8",
            checks=[r"Java error - this block did not finish"],
            not_checks=[r"JAVA_NOMAIN_MARKER"],
            responsible=RESP)

java_custom = """```java trusted=true
public class CustomName { public static void main(String[] args){ System.out.println("CUSTOM_CLASS_MARKER"); } }
```
"""
filter_case("CJAVA_java_custom_class", "§11.2b detect_java_class", java_custom,
            "detect_java_class picks CustomName; java 1.8 cannot execute the .java file",
            checks=[r"Java error - this block did not finish", r"CustomName"],
            not_checks=[r"OUTPUT:"],
            responsible=RESP)

java_run_false = """```java run=false
public class Main { public static void main(String[] args){ System.out.println("JAVA_LISTING_MARKER"); } }
```
"""
filter_case("CJAVA_java_run_false", "§11.2a run=false short-circuit", java_run_false,
            "run=false keeps the Java source listing; no execution attempt",
            checks=[r"JAVA.{0,4}LISTING.{0,4}MARKER"],
            not_checks=[r"Java error - this block did not finish", r"OUTPUT:"],
            responsible=RESP)

java_fake_javac = """```java trusted=true
public class Main { public static void main(String[] args){ System.out.println("JAVA_FAKE_MARKER"); } }
```
"""
filter_case("CJAVA_java_javac_detected", "§11.2b has_javac branch", java_fake_javac,
            "JAVAC_COMPILER=java makes `where` succeed -> javac -d branch is taken and fails",
            env_extra={"JAVAC_COMPILER": "java"},
            checks=[r"Java error - this block did not finish"],
            not_checks=[r"OUTPUT:"],
            responsible=RESP)

# ---------------------------------------------------------------------------
# Full compile.bat PDF cases: real execution visible in the PDF
# ---------------------------------------------------------------------------
pdf_case("CJAVA_pdf_c_main", "§11.2b c run_exec (full PDF)", c_main,
         "full compile.bat: gcc executes C sample and PDF contains C_MARKER",
         pdf_checks=[r"C.{0,4}MARKER"],
         pdf_not_checks=[r"C error - this block did not finish"],
         responsible=RESP)

pdf_case("CJAVA_pdf_c_nomain", "§11.2b c_template wrapper (full PDF)", c_nomain,
         "full compile.bat: wrapped C body executes and marker appears in PDF",
         pdf_checks=[r"C.{0,4}NOMAIN.{0,4}MARKER"],
         responsible=RESP)

pdf_case("CJAVA_pdf_c_run_false", "§11.2a run=false listing (full PDF)", c_run_false,
         "full compile.bat: C listing present, no OUTPUT section in PDF",
         pdf_checks=[r"C_LISTING_MARKER"],
         pdf_not_checks=[r"OUTPUT:"],
         responsible=RESP)

pdf_case("CJAVA_pdf_java_main", "§11.2b java error path (full PDF)", java_main,
         "full compile.bat: Java error block appears in PDF (no javac on this machine)",
         pdf_checks=[r"Java error - this block did not finish"],
         pdf_not_checks=[r"OUTPUT:"],
         responsible=RESP)

pdf_case("CJAVA_pdf_java_run_false", "§11.2a Java run=false listing (full PDF)", java_run_false,
         "full compile.bat: Java source listing present, no error/OUTPUT in PDF",
         pdf_checks=[r"JAVA_LISTING_MARKER"],
         pdf_not_checks=[r"Java error - this block did not finish", r"OUTPUT:"],
         responsible=RESP)

print("C/Java fence tests done.")
