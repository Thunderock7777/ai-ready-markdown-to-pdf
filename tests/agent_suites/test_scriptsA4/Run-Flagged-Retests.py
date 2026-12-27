from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## FLAGGED PY RETESTS (source-grounded expansion)")

PIC_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)

pdf_case("RET_python_env_override_ok", "§11.2b PYTHON env (working interpreter)", """```python trusted=true
import sys
print("VALID_PY_ENV", sys.executable)
```
""", "PYTHON set to interpreter running this harness", env_extra={"PYTHON": sys.executable}, pdf_checks=["VALID_PY_ENV"])

img_body = '```python trusted=true img=img_valid.png\nprint("VALID_IMG_WRITTEN")\n```\n'
pdf_case("RET_img_fallback_valid_png", "§11.2c img fallback with valid PNG", img_body, "valid PNG supplied as isolated asset; no [!!!] around includegraphics", assets={"img_valid.png": PIC_BYTES}, pdf_checks=["VALID_IMG_WRITTEN"], pdf_not_checks=[r"\[!!!\]"])

filter_case("RET_img_fallback_tex", "§11.2c img fallback generated TeX", img_body, "inspect generated \\pandocbounded wrapper", assets={"img_valid.png": PIC_BYTES}, checks=[r"\\pandocbounded", r"\\includegraphics"], report_extras=["custom.tex defines `\\providecommand{\\pandocbounded}[1]{#1}`; LaTeX still errored in full PDF run."])

filter_case("RET_str_fix_bigskip_crash", "§11.1b B3 str_fix fix", r"See \bigskip{}.", "braced pb command renders cleanly", checks=[r"\\bigskip\{\}"], not_checks=[r"pb_brace"])

print("flagged retests done.")
