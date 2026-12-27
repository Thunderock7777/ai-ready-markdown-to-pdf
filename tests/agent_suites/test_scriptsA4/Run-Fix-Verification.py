import struct
import zlib
from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

# Separate log: this re-runs only the four reported A4 bug reproductions.
TEST_MD = SCRIPTS_DIR / "fix_verification.md"
append("## A4 BUG FIX VERIFICATION — bugs 1, 2, 4, 6")

def _png_chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

# Valid 1x1 RGB PNG (the old hardcoded fixture had a bad IDAT CRC).
PIC_BYTES = (b"\x89PNG\r\n\x1a\n"
             + _png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
             + _png_chunk(b"IDAT", zlib.compress(b"\x00\xff\x00\x00"))
             + _png_chunk(b"IEND", b""))

# BUG 1: braced page-break/skip commands must not crash str_fix.
for name, body in [
    ("bigskip", r"See \bigskip{}."),
    ("medskip", r"See \medskip{}."),
    ("smallskip", r"See \smallskip{}."),
    ("newpage", r"See \newpage{}."),
    ("clearpage", r"See \clearpage{}."),
    ("pagebreak", r"See \pagebreak{}."),
]:
    filter_case(
        "FIX1_" + name, "BUG1 str_fix braced command fix",
        body, "no Lua pb_brace crash; .tex produced",
        checks=[r"bigskip|medskip|smallskip|newpage|clearpage|pagebreak"],
        log_not_checks=[r"pb_brace", r"attempt to concatenate"],
    )

# BUG 2: unquoted multi-word html fence attribute must be quoted/normalized.
filter_case(
    "FIX2_html_unquoted_title", "BUG2 normalize_fence_attributes fix",
    "```html title=My Interactive\n<p>hi</p>\n```\n",
    "unquoted multi-word title now recognized as html fence",
    checks=[r"Interactive HTML", r"My Interactive"],
    not_checks=[r"\{.html title=My Interactive\}"],
)

# BUG 4: valid img fallback PNG must not be marked [!!!].
pdf_case(
    "FIX4_img_valid_png", "BUG4 img fallback fix",
    '```python trusted=true img=img_valid.png\nprint("VALID_IMG_WRITTEN")\n```\n',
    "valid PNG included without error recovery",
    assets={"img_valid.png": PIC_BYTES},
    pdf_checks=[r"VALID_IMG_WRITTEN"],
    pdf_not_checks=[r"\[!!!\]"],
    log_not_checks=[r"XeLaTeX error recovery pass"],
    feed_yes=True,
)

# BUG 6: raw custom \newtheorem must be collected as a usable environment.
pdf_case(
    "FIX6_newtheorem_custom", "BUG6 newtheorem collection fix",
    "\\newtheorem{mythm}{My Theorem}\n\n\\begin{mythm}\nCustom theorem **body**.\n\\end{mythm}\n",
    "custom theorem declared and rendered as environment",
    pdf_checks=[r"My Theorem", r"Custom theorem", r"body"],
    pdf_not_checks=[r"\\newtheorem\{mythm\}"],
)

print("A4 bug-fix verification done.")
