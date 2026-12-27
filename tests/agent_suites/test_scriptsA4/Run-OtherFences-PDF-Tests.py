from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## REMAINING CODE-FENCE TESTS (A4 PDF ONLY) — C/C++/Java/Mermaid")

# ---- C / C++: compiler genuinely absent on this device ----
c_body = """```c trusted=true
#include <stdio.h>
int main(){ printf("C_MARKER\\n"); return 0; }
```
"""
cpp_body = """```cpp trusted=true
#include <iostream>
int main(){ std::cout << "CPP_MARKER\\n"; }
```
"""
pdf_case("OF_c_missing_compiler", "§11.2b c run_exec failure", c_body, "gcc absent -> C error block; no OUTPUT", pdf_checks=["C error - this block did not finish"], pdf_not_checks=["OUTPUT:"], log_checks=[r"C_COMPILER", r"not recognized"])
pdf_case("OF_cpp_missing_compiler", "§11.2b cpp run_exec failure", cpp_body, "g++ absent -> C++ error block; no OUTPUT", pdf_checks=["C++ error - this block did not finish"], pdf_not_checks=["OUTPUT:"], log_checks=[r"CPP_COMPILER", r"not recognized"])
pdf_case("OF_c_alias_nonexistent_compiler", "compile.bat C_COMPILER env", c_body, "C_COMPILER=zz_nocompiler_zz -> advice in log", env_extra={"C_COMPILER":"zz_nocompiler_zz"})
pdf_case("OF_cpp_alias_nonexistent_compiler", "compile.bat CPP_COMPILER env", cpp_body, "CPP_COMPILER=zz_nocompiler_zz -> advice in log", env_extra={"CPP_COMPILER":"zz_nocompiler_zz"})

# aliases dispatch through same cpp spec
for alias in ["c++", "cxx", "cc"]:
    pdf_case("OF_cpp_alias_" + alias.replace("+","p"), "§11.2b cpp aliases", ("```" + alias + " trusted=true\nint main(){return 0;}\n```\n"), "cpp alias " + alias + " dispatches to g++ (absent)")

# C/C++ wrapper vs main passthrough (still fails at compile, but prompt/source shows class)
pdf_case("OF_c_no_main_wrapper", "§11.2b c_template wrapper", """```c trusted=true
printf("NO_MAIN_BODY\\n");
```
""", "code without main gets stdio wrapper; still fails compiler absent")
pdf_case("OF_cpp_no_main_wrapper", "§11.2b cpp_template wrapper", """```cpp trusted=true
std::cout << "NO_MAIN_CPP\\n";
```
""", "code without main gets iostream wrapper; still fails compiler absent")
pdf_case("OF_c_show_output_error_false", "§11.2c show/output/error false", """```c trusted=true show=false output=false error=false
printf("HIDDEN_C\\n");
```
""", "no source/error/output in PDF; console still warns")

# ---- Java: javac absent, java 1.8 present ----
java_main = """```java trusted=true
public class Main { public static void main(String[] args){ System.out.println("JAVA_MARKER"); } }
```
"""
pdf_case("OF_java_no_javac", "§11.2b java run_exec failure", java_main, "javac absent -> java 1.8 cannot run .java directly; error block", pdf_checks=["Java error - this block did not finish"], pdf_not_checks=["OUTPUT:"], log_checks=[r"JAVA_RUNNER|java"])
pdf_case("OF_java_env_nonexistent_javac", "compile.bat JAVAC_COMPILER env", java_main, "JAVAC_COMPILER=zz_nojavac_zz forces JDK11 single-file branch; java 1.8 fails", env_extra={"JAVAC_COMPILER":"zz_nojavac_zz"})
pdf_case("OF_java_no_main_wrapper", "§11.2b java_template wrapper", """```java trusted=true
System.out.println("JAVA_NO_MAIN");
```
""", "code without main wrapped in Main; javac absent")
pdf_case("OF_java_custom_class", "§11.2b detect_java_class", """```java trusted=true
public class CustomName { public static void main(String[] args){ System.out.println("CUSTOM_CLASS"); } }
```
""", "detect_java_class(CustomName); javac absent")
pdf_case("OF_java_runner_override", "compile.bat JAVA_RUNNER env", java_main, "JAVA_RUNNER=zz_nojava_zz -> command-not-found path", env_extra={"JAVA_RUNNER":"zz_nojava_zz"})

# ---- Mermaid (mmdc available) ----
mermaid_ok = """```mermaid
flowchart TD
  A --> B
```
"""
pdf_case("OF_mermaid_mmd_alias", "§11.2b mermaid alias mmd", """```mmd
flowchart TD
  X --> Y
```
""", "mmd alias renders via mmdc")
pdf_case("OF_mermaid_show_true", "§11.2c is_diagram show default false", """```mermaid show=true
flowchart TD
  A --> B
```
""", "show=true emits source for diagram")
pdf_case("OF_mermaid_output_true", "§11.2c is_diagram output default false", """```mermaid output=true
flowchart TD
  A --> B
```
""", "output=true but mmdc stdout normally empty")
pdf_case("OF_mermaid_run_false", "§11.2a Q1", """```mermaid run=false
flowchart TD
  A --> B
```
""", "run=false -> source listing, no diagram")
pdf_case("OF_mermaid_invalid", "§11.2c error path", """```mermaid
this is not valid mermaid syntax %%%
```
""", "invalid diagram -> mmdc fails -> error block", pdf_checks=[r"Mermaid error - this block did not finish"], log_checks=[r"MERMAID_CLI|mmdc"])
pdf_case("OF_mermaid_invalid_error_false", "§11.2c error=false", """```mermaid error=false
this is not valid mermaid syntax %%%
```
""", "invalid diagram with error=false hides PDF error block")

# ---- source-grounded expansion: forced consent, javac-detection branch, diagram defaults ----
pdf_case("OF_c_run_new_yes", "§11.2c run=new forced consent", """```c trusted=true run=new
int main(){return 0;}
```
""", "forced fresh C run; gcc still absent", feed_yes=True, log_checks=[r"fresh run requested"])
pdf_case("OF_java_javac_detection_true", "§11.2b java_command has_javac", java_main, "JAVAC_COMPILER=java makes file_exists/where succeed -> javac -d branch fails", env_extra={"JAVAC_COMPILER": "java"}, pdf_checks=["Java error - this block did not finish"])
pdf_case("OF_mermaid_no_consent_feed_n", "§11.2b mermaid is_diagram", mermaid_ok, "mermaid never prompts; feed n must not block execution", feed_text="n\r\n\r\n", pdf_checks=["A", "B"], log_not_checks=[r"Do you trust this code"])
pdf_case("OF_mermaid_default_no_source", "§11.2c is_diagram show/output default false", mermaid_ok, "default mermaid shows diagram only, not source/output", pdf_checks=["A", "B"], pdf_not_checks=["flowchart TD"])
pdf_case("OF_mermaid_error_false_no_source", "§11.2a Q1 + §11.2c error=false", """```mermaid run=false
flowchart TD
  A --> B
```
""", "run=false mermaid listing", pdf_checks=["flowchart TD"])

print("other fence tests done.")
