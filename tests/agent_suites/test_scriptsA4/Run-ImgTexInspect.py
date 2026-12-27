from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

PIC_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082"
)
IMG_ASSETS = {"img_valid.png": PIC_BYTES}
body = '```python trusted=true img=img_valid.png\nprint("VALID_IMG_WRITTEN")\n```\n'

append("## IMG FALLBACK / PANDOCBOUNDED INSPECTION (A4 PDF ONLY)")

filter_case(
    "RET_img_tex",
    "§11.2c img fallback generated TeX",
    body,
    "inspect \\pandocbounded wrapper around \\includegraphics",
    assets=IMG_ASSETS,
    checks=[r"\\pandocbounded", r"\\includegraphics", "img_valid\\.png"],
    report_extras=[
        "custom.tex line ~880 defines `\\providecommand{\\pandocbounded}[1]{#1}`.",
        "Full PDF run still required error recovery with `[!!!]` on the image line; generated TeX is preserved here for inspection.",
    ],
)

filter_case(
    "RET_img_tex_caption_width",
    "§11.2c img + caption/width",
    '```python trusted=true img=img_valid.png width=40% caption=Inspect* cap\nprint("CAPTION_IMG")\n```\n',
    "inspect Figure wrapper with img fallback",
    assets=IMG_ASSETS,
    checks=[r"\\pandocbounded", r"\\includegraphics", "Inspect", "40%"],
)

pdf_case(
    "RET_img_pdf_bug",
    "§11.2c img fallback full PDF",
    body,
    "valid PNG renders without [!!!] annotation",
    assets=IMG_ASSETS,
    pdf_checks=["VALID_IMG_WRITTEN"],
    pdf_not_checks=[r"\[!!!\]"],
)

print("img tex inspect done.")
