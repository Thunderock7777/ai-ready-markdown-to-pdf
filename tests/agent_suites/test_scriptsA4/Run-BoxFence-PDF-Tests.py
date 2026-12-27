from pathlib import Path
exec((Path(__file__).resolve().parent / "Run-A4-Tests.py").read_text(encoding="utf-8"))

append("## BOX FENCE / TICK-LENGTH / LIFO TESTS (A4 PDF ONLY)")

# basic 3-tick boxes
pdf_case("BF_marginbox_3tick", "§11.5b pass_box_fences 3-tick", """```marginbox title=Outer3
Outer 3-tick body.
```
""", "3-tick marginbox opener/closer -> .marginbox Div -> marginbox env")

pdf_case("BF_vbox_3tick", "§11.5b vbox 3-tick", """```vbox title=V3
Vbox body.
```
""", "3-tick vbox -> tcolorbox env")

pdf_case("BF_tcolorbox_3tick", "§11.5b tcolorbox -> vbox", """```tcolorbox title=T3
Tcolorbox body.
```
""", "tcolorbox fence maps to vbox class then tcolorbox env")
pdf_case("BF_tilde_marginbox", "§11.5a tilde fences", """~~~marginbox title=Tilde
Tilde box body.
~~~
""", "~~~marginbox recognized as box")

# 4-tick boxes
pdf_case("BF_marginbox_4tick", "§11.5a N-tick opener", """````marginbox title=Four
Four-tick body.
````
""", "4-tick box opened and closed by 4-tick bare")
pdf_case("BF_marginbox_4tick_closed_3", "§11.5b LIFO ignores tick length for box closer", """````marginbox title=FourClose3
Four opened, three closed.
```
""", "4-tick box closed by 3-tick bare; LIFO pop does not tick-match boxes", pdf_checks=["FourClose3", "Four opened, three closed"])
pdf_case("BF_marginbox_3tick_closed_4", "§11.5b LIFO ignores tick length for box closer", """```marginbox title=ThreeClose4
Three opened, four closed.
````
""", "3-tick box closed by 4-tick bare", pdf_checks=["ThreeClose4", "Three opened, four closed"], log_checks=[r"unclosed code fence \(opening fence uses 4 markers\)"], report_extras=["Known pitfall: stray quotes appeared in PDF text in observed run."])

# nested LIFO combinations
pdf_case("BF_nested_3_3", "§11.5b exact LIFO", """```marginbox title=Outer
Outer.

```marginbox title=Inner
Inner.
```
"""
, "3-tick nested boxes; inner closes first")

pdf_case("BF_nested_4_3_mixed", "§11.5b LIFO with mixed ticks", """````marginbox title=Outer4
Outer4.

```vbox title=Inner3
Inner3.
```
```
""", "outer 4-tick box + inner 3-tick vbox; bare closers pop innermost first")

pdf_case("BF_nested_3_4_mixed", "§11.5b LIFO with mixed ticks", """```marginbox title=Outer3
Outer3.

````vbox title=Inner4
Inner4.
````
```
""", "outer 3-tick box + inner 4-tick vbox; 4-tick closer pops inner, 3-tick pops outer")

pdf_case("BF_nested_three_deep", "§11.5b LIFO stack of 3", """```marginbox title=One
One.

```vbox title=Two
Two.

```tcolorbox title=Three
Three.
```
```
```
""", "three-deep LIFO: marginbox/vbox/tcolorbox", pdf_checks=["One", "Two", "Three"])

# code-opacity cases
pdf_case("BF_lang_code_in_box", "§11.5b step 2 terminal code leaf", """```marginbox title=WithCode
Box text.

```python run=false
print("inside code")
```

After code.
```
""", "language-tagged code block sealed; bare fences pair boxes correctly")
pdf_case("BF_higher_bare_in_box", "§11.5b is_higher_bare_code", """```marginbox title=HigherBare
Box text.

````
+---+
|ASCII|
+---+
````

After higher bare.
```
""", "4-tick bare inside 3-tick box is higher bare code, not box closer")
pdf_case("BF_excess_bare_2b", "§11.5b step 2b excess bare sealing", """```marginbox title=Ascii
Before.

```
+---+
| diagram |
+---+
```

After.
```
""", "excess bare ASCII diagram inside box sealed before LIFO pairing")
pdf_case("BF_four_tick_code_contains_three_box", "§11.5a N-tick code opacity", """````text
```marginbox
this is code
```
````
""", "4-tick code block contains 3-tick box literal; must not create box", pdf_checks=[r"\{.marginbox\}", "this is code"], pdf_not_checks=["this is code\n\n:::"])
pdf_case("BF_marginbox_literal_in_lang_code", "§11.5b code opaque", """```text
```marginbox title=Fake
fake
```
```
""", "box literal inside lang code must not count")

# attrs / variations
pdf_case("BF_marginbox_attr_quoted", "§11.5b normalize_box_attrs", """```marginbox title="Quoted Box" color=red bg=blue
Colored box.
```
""", "quoted title + color/bg attrs")
pdf_case("BF_box_attr_braced", "§11.5b {.marginbox …}", """```{.marginbox title="Braced Box" color=green}
Braced box body.
```
""", "braced marginbox attribute form")
pdf_case("BF_vbox_color_attr", "§11.5b vbox color", """```vbox color=blue
Blue vbox.
```
""", "vbox color attr")
pdf_case("BF_indented_boxes", "§11.5b indent preserved", "  ```marginbox title=Indented\n  Indented body.\n  ```\n", "indented box fences")

# unclosed / malformed
pdf_case("BF_unclosed_box", "§11.5a unclosed fence lint", """```marginbox title=Unclosed
Unclosed body.
""", "unclosed box opener emitted as Div; Pandoc closes at EOF")
pdf_case("BF_bare_closer_no_box", "§11.5b bare without active box", """```
Just a bare code block.
```
""", "bare fence with no active box stays code")

# ---- source-grounded expansion of pass_box_fences edge cases ----
pdf_case("BF_5tick_box", "§11.5a fence_mark N-tick", "`````marginbox title=Five\nFive-tick body.\n`````\n", "5-tick box opener/closer", pdf_checks=["Five-tick body"])
pdf_case("BF_4tick_closed_5", "§11.5b mixed LIFO", "````marginbox title=FourClose5\nFour opened, five closed.\n`````\n", "4-tick box closed by higher bare", pdf_checks=["FourClose5"], log_checks=[r"unclosed code fence"])
pdf_case("BF_tilde_vbox", "§11.5a tilde box", "~~~vbox\nTilde vbox body.\n~~~\n", "~~~vbox recognized", pdf_checks=["Tilde vbox body"])
pdf_case("BF_marginbox_color_title_attr", "§11.5b normalize_box_attrs", "```marginbox red \"Colored Title\"\nColored body.\n```\n", "color + quoted title shorthand", pdf_checks=["Colored Title", "Colored body"])
filter_case("BF_filter_source_map", "§11.5b step 3b", "```marginbox title=Map\nBody.\n```\n", "source map anchors/boxes for box fence", checks=[r"\\begin\{marginbox\}", "Body"], source_map=True, report_extras=["Source map is emitted only when MD2PDF_SOURCE_MAP_JSON is set."])
filter_case("BF_filter_lifo_order", "§11.5b LIFO", "```marginbox title=Outer\nOuter.\n\n```vbox title=Inner\nInner.\n```\n```\n", "LIFO nested box emission in generated TeX", checks=[r"\\begin\{marginbox\}", r"\\begin\{tcolorbox\}", "Outer", "Inner"])

print("box fence tests done.")
