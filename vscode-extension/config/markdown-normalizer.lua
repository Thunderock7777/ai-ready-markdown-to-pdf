-- ======================================================================
-- Rescue Markdown-escaped literal brackets
-- ======================================================================
-- Rescue Markdown-escaped literal brackets like \[Some English placeholder\]
-- or \[EXAM_NAME\] that Pandoc's tex_math_single_backslash parsed as DisplayMath.
local function is_escaped_prose_brackets(s)
  local trimmed = s:match("^%s*(.-)%s*$")
  if trimmed == "" then return false end
  -- Real math almost always uses TeX commands or math operators
  if trimmed:find("[\\^=<>+*/|{}%$]") then return false end
  -- Catch ALL_CAPS_PLACEHOLDER tokens like EXAM_NAME (never matches E_0, V_eff, C_V)
  if trimmed:match("^[A-Z][A-Z0-9]+_[A-Z0-9_]+$") then return true end
  -- Otherwise reject underscores (subscripts) and require >= 2 multi-letter words
  if trimmed:find("_") then return false end
  local words = 0
  for _ in trimmed:gmatch("%a%a+") do
    words = words + 1
    if words >= 2 then return true end
  end
  return false
end

-- ======================================================================
--  markdown-normalizer.lua  --  Markdown/LaTeX cleanup -> publication-quality LaTeX
--
--  One .md / .txt file may freely mix Markdown and LaTeX:
--      $x$   $$..$$   \( .. \)   \[ .. \]   \begin{align}..\end{align}
--      \section{..}   \begin{tikzpicture}..   \usepackage{..}  ...
--  Works for text pasted from ChatGPT, Gemini, Claude, NotebookLM, etc.
--
--  The input file is NEVER modified.
--  Anything the filter drops or cannot do is reported on stderr as [markdown-normalizer] ...
-- ======================================================================
--
--  ARCHITECTURE
--  ------------
--  The filter is the document-normalization stage in the compiler pipeline.
--  It re-reads every Markdown/TXT source listed by Pandoc, cleans and parses
--  each source, concatenates their blocks in argument order, then repairs the
--  combined AST while preserving YAML/CLI metadata.  Other input types are
--  not re-read; they receive AST fixes only.  Every transformation stage below
--  is a LIST of small, named, single-purpose steps; the list is the only place
--  that decides what runs and in which order.
--
--      ordered input files
--         |
--         v
--   STAGE A  TEXT PASSES   (each source string -> cleaned source string)
--         |                 literal masking -> scrub -> structure/math repair ->
--         |                 preamble hoisting -> Markdown normalization
--         v
--   pandoc.read(...)       (Markdown + raw TeX; CONFIG.reader)
--         |
--         v
--   ordered block concatenation + metadata merge
--         |
--         v
--   STAGE B  AST PASSES    (combined Pandoc AST -> Pandoc AST)
--         |                 tables -> inline fixes -> block fixes
--         v
--   STAGE C  FINALIZE      (metadata, header-includes, summary warnings)
--         |
--         v
--   citeproc (after reparsing/cleaning, when bibliography metadata exists)
--         |
--         v
--   code-fence-runner.lua executes/renders code blocks -> Pandoc writes LaTeX
--
--  Metadata merge: cleaned YAML maps are combined in input order (first value
--  retained; later sources fill missing keys), then Pandoc's aggregate metadata
--  overlays that map.  This preserves Pandoc's multi-input YAML precedence and
--  CLI overrides; conflicting YAML keys therefore follow Pandoc's aggregate
--  result, not necessarily the first cleaned value.  Text blocks retain input
--  argument order.
--
--  FILE LAYOUT  (search for the "§" marker to jump between sections)
--  ----------------------------------------------------------------
--   §1  CONFIG            user-facing switches and the reader string
--   §2  REGISTRY          every lookup table / list of names (pure data)
--   §3  STATE             all mutable run-time state, in ONE table
--   §4  UTILITIES         logging, line iteration, fences, small helpers
--   §5  STAGE A           text passes
--         5.1 scrub rules        5.4 hoisting of preamble commands
--         5.2 fence masking      5.5 structural rewrites
--         5.3 math repair        5.6 text pipeline (TEXT_PASSES)
--   §6  STAGE B           AST passes
--         6.1 math               6.4 images / links / raw html
--         6.2 unicode scripts    6.5 tables / divs
--         6.3 code characters    6.6 AST pipeline (AST_PASSES)
--   §7  STAGE C           finalize
--   §8  ENTRY POINT       Pandoc() and the filter return value
--
--  HOW TO CHANGE THINGS  (follow the recipe, touch nothing else)
--  --------------------------------------------------------------
--   Turn a behaviour on/off ........ edit its flag in §1 CONFIG.
--   Stop a package being re-loaded .. add its name to REGISTRY.SKIP_PACKAGES.
--   Hoist another body command ...... add it to REGISTRY.BODY_HOIST.
--   Drop another preamble command ... add it to REGISTRY.PREAMBLE_DROP.
--   Treat an environment as Markdown  add it to REGISTRY.DIV_ENVS.
--   New text-cleaning rule .......... write `local function rule_xxx(text)`
--                                     in §5.1 and add a row to SCRUB_RULES.
--   New whole-text pass ............. write `local function pass_xxx(text)`
--                                     (string in, string out) and add a row
--                                     to TEXT_PASSES in §5.6.
--   New AST fix ..................... write the handler in §6.x and add it
--                                     to the matching filter in AST_PASSES.
--   New counter / collected data .... declare it in §3 STATE, never as a
--                                     loose file-level variable.
--
--  RULES THAT KEEP IT SAFE
--  -----------------------
--   R1  Text passes are pure `string -> string` and never touch fenced
--       code (use fence_mark / fence_next from §4).
--   R2  Data lives in §2, state lives in §3, logic lives in §4-§7.
--   R3  Anything dropped or rewritten in a way the user could not predict
--       must call warn(); silent loss of content is a bug.
--   R4  A function is defined ABOVE the first function that uses it
--       (Lua locals are not hoisted); §-order already guarantees this.
--   R5  After any change run the regression check at the bottom of this file.
-- ======================================================================


-- ======================================================================
-- §1  CONFIG  --  the only section a casual user should edit
-- ======================================================================
local CONFIG = {
  strip_citations = true,   -- [cite_start], [cite: 3], ChatGPT's private-use cite markers, 【..】
  strip_emoji     = true,   -- emoji / dingbats the fonts cannot print
  keep_links      = true,   -- false = keep only the link text
  strip_utm       = true,   -- remove ?utm_source=chatgpt.com style tracking from URLs

  -- Input extensions that get the full text cleaning.  Any other input type
  -- only receives the AST fixes of Stage B.
  cleanable_extensions = { md = true, txt = true, markdown = true },

  -- Reader used for the real parse.  tex_math_single_backslash gives \( \) and \[ \]
  -- natively; lists_without_preceding_blankline fixes AI lists glued to a paragraph;
  -- subscript/superscript are OFF so a stray ~ or ^ in prose is never reinterpreted;
  -- simple_tables is OFF so horizontal rules touching text are never misparsed as narrow tables;
  -- raw_tex is OFF so stray unfenced TeX commands in prose never execute outside code fences.
  reader = "markdown+tex_math_dollars+tex_math_single_backslash-raw_tex"
        .. "+lists_without_preceding_blankline+pipe_tables-yaml_metadata_block"
        .. "+fenced_divs+autolink_bare_uris-subscript-superscript-simple_tables",
}


-- ======================================================================
-- §2  REGISTRY  --  lookup tables and name lists (pure data, no logic)
-- ======================================================================

-- Build a set from a whitespace-separated list of words.
local function word_set(words)
  local set = {}
  for w in words:gmatch("%S+") do set[w] = true end
  return set
end

local REGISTRY = {}

-- Packages already loaded (or deliberately controlled) by config/custom.tex.
-- A second \usepackage[options]{..} of these would cause "option clash" errors.
-- (mathrsfs is loaded by the template; braket is skipped because physics clashes
--  with it, the template defines \Bra \Ket \Braket \set \Set itself.)
REGISTRY.SKIP_PACKAGES = word_set([[
  inputenc fontenc fontspec geometry hyperref babel polyglossia lmodern microtype
  fancyhdr parskip graphicx xcolor amsmath amssymb amsfonts amsthm mathtools physics braket
  tikz pgf pgfplots booktabs longtable array float caption fvextra xurl soul etoolbox
  newunicodechar unicode-math bm cancel mhchem placeins multirow calc footnotehyper
  textcomp mathrsfs bookmark color siunitx circuitikz tcolorbox algorithm algpseudocode
  chemfig subcaption listings enumitem adjustbox pgfplotstable tikz-cd footnote zref xparse
]])

-- Theorem-like environments (defined by the template, so \newtheorem of them is dropped).
REGISTRY.THEOREMS = word_set("theorem lemma proposition corollary definition example remark")

-- Environments whose body should still be parsed as Markdown (**bold**, lists, $math$ ...).
-- A bare \begin{theorem}..\end{theorem} is otherwise passed through as one raw LaTeX block.
REGISTRY.DIV_ENVS = word_set("proof abstract quote tcolorbox marginbox")
for name in pairs(REGISTRY.THEOREMS) do REGISTRY.DIV_ENVS[name] = true end

-- Commands that are moved to the LaTeX preamble when found in the BODY.
REGISTRY.BODY_HOIST = word_set("newtheorem")

-- Commands of a pasted full document's preamble that are discarded (the template owns them).
REGISTRY.PREAMBLE_DROP = word_set([[
  documentclass geometry pagestyle thispagestyle setmainfont setsansfont setmonofont maketitle
]])

-- Metadata commands of a pasted preamble that are kept as pandoc metadata.
REGISTRY.PREAMBLE_META = word_set("title author date")

-- Environments whose emphasis marks are converted (see md_in_lists).
REGISTRY.LIST_ENVS = word_set("itemize enumerate description")

-- Math environments that must be emitted as themselves, not wrapped in \[ .. \].
REGISTRY.MATH_ENVS = word_set("align alignat flalign equation gather multline eqnarray")

-- Capital Greek letters that need protection inside \mathbf / \mathrm / \mathit.
REGISTRY.GREEK_CAPITALS = word_set("Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega")

-- Lowercase Greek letters and math commands that \mathbf fails to bold in XeLaTeX and MathJax.
REGISTRY.GREEK_LOWERS = word_set(
  "alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa varkappa " ..
  "lambda mu nu xi pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega"
)

REGISTRY.BOLD_MATH_COMMANDS = word_set(
  "hbar hslash ell partial nabla infty to rightarrow leftarrow leftrightarrow " ..
  "Rightarrow Leftarrow Leftrightarrow implies iff equiv sim simeq approx cong propto " ..
  "times cdot pm mp leq le geq ge neq ne ll gg langle rangle checkmark dagger star circ bullet setminus"
)

REGISTRY.BOLD_MATH_OPERATORS = word_set("cos sin tan cot sec csc ln log exp")

REGISTRY.SKIP_BOLD_COMMANDS = word_set(
  "text textrm textit textbf textsf texttt mbox hbox operatorname tag label " ..
  "boldsymbol bm mathnormal mathrm mathit mathcal mathbb mathfrak mathsf mathtt"
)

REGISTRY.DELIMITER_PREFIXES = word_set("left right middle big Big bigg Bigg bigl Bigl biggl Biggl bigr Bigr biggr Biggr bigm Bigm biggm Biggm")

-- Text-mode commands: Unicode scripts inside them become \textsuperscript / \textsubscript.
REGISTRY.TEXT_COMMANDS = word_set("text textrm textit textbf textsf texttt mbox hbox")

-- Image types LaTeX can include.
REGISTRY.IMAGE_EXTENSIONS = word_set("png jpg jpeg pdf")

-- Characters config/custom.tex already defines (no \newunicodechar needed for them).
REGISTRY.TEMPLATE_DEFINED_CHARS = { [utf8.char(0x207F)] = true }   -- ⁿ

-- Code points removed outright.
REGISTRY.INVISIBLE_CODEPOINTS = {
  0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0x00AD, 0x202A, 0x202C, 0x200E, 0x200F,
}

-- Code points replaced by an ordinary space.
REGISTRY.SPACE_CODEPOINTS = { 0x00A0, 0x202F, 0x2009, 0x2007, 0x2002, 0x2003 }

-- Emoji / dingbat code points outside the U+1F300..1FAFF block handled by a byte pattern.
REGISTRY.EMOJI_CODEPOINTS = {
  0xFE0F, 0x2705, 0x274C, 0x274E, 0x26A0, 0x2728, 0x2B50, 0x2B06, 0x2B07, 0x2757, 0x2753, 0x203C,
}

-- Unicode superscript LETTERS (pˢ  mⁿ  xʸ ...), missing from Latin Modern.  code point -> base letter
REGISTRY.SUPERSCRIPT_LETTERS = {
  [0x02B0]="h", [0x02B2]="j", [0x02B3]="r", [0x02B7]="w", [0x02B8]="y", [0x02E1]="l",
  [0x02E2]="s", [0x02E3]="x", [0x1D43]="a", [0x1D47]="b", [0x1D9C]="c", [0x1D48]="d",
  [0x1D49]="e", [0x1DA0]="f", [0x1D4D]="g", [0x2071]="i", [0x1D4F]="k", [0x1D50]="m",
  [0x207F]="n", [0x1D52]="o", [0x1D56]="p", [0x1D57]="t", [0x1D58]="u", [0x1D5B]="v",
  [0x1DBB]="z",
}

-- Unicode superscript digits / signs (math only).  code point -> replacement
REGISTRY.SUPERSCRIPT_SIGNS = {
  [0x2070]="0", [0x00B9]="1", [0x00B2]="2", [0x00B3]="3", [0x2074]="4",
  [0x2075]="5", [0x2076]="6", [0x2077]="7", [0x2078]="8", [0x2079]="9", [0x207A]="+",
  [0x207B]="-", [0x207C]="=", [0x207D]="(", [0x207E]=")",
}

-- Unicode subscript digits / signs / letters (math only).  code point -> replacement
REGISTRY.SUBSCRIPT_CHARS = {
  [0x2080]="0", [0x2081]="1", [0x2082]="2", [0x2083]="3", [0x2084]="4",
  [0x2085]="5", [0x2086]="6", [0x2087]="7", [0x2088]="8", [0x2089]="9", [0x208A]="+",
  [0x208B]="-", [0x208C]="=", [0x208D]="(", [0x208E]=")", [0x2090]="a", [0x2091]="e",
  [0x2092]="o", [0x2093]="x", [0x2095]="h", [0x2096]="k", [0x2097]="l", [0x2098]="m",
  [0x2099]="n", [0x209A]="p", [0x209B]="s", [0x209C]="t",
  [0x1D62]="i", [0x2C7C]="j", [0x1D63]="r", [0x1D64]="u", [0x1D65]="v",
  [0x1D66]="\\beta", [0x1D67]="\\gamma", [0x1D68]="\\rho", [0x1D69]="\\phi", [0x1D6A]="\\chi",
}


-- ======================================================================
-- §3  STATE  --  every piece of mutable run-time state lives here
-- ======================================================================
local State = {
  hoisted       = {},   -- lines that must live in the LaTeX preamble
  extra_meta    = {},   -- title / author / date taken from a pasted full document
  env_opts      = {},   -- optional [..] argument of environments that became Divs
  code_super    = {},   -- superscript letters that occur inside code (set of chars)
  super_fixes   = 0,    -- count: Unicode super/subscript conversions
  md_list_fixes = 0,    -- count: Markdown emphasis marks converted inside lists
  citation_strips = 0, -- count: AI citation markers removed
  emoji_strips   = 0,  -- count: unsupported emoji removed
}


-- ======================================================================
-- §4  UTILITIES
-- ======================================================================
local function U(codepoint) return utf8.char(codepoint) end

local function warn(msg) io.stderr:write("[markdown-normalizer] " .. msg .. "\n") end

-- Iterate over the lines of `text` (a trailing "\n" yields a final empty line).
local function each_line(text) return (text .. "\n"):gmatch("(.-)\n") end

local function split_lines(text)
  local lines = {}
  for line in each_line(text) do lines[#lines + 1] = line end
  return lines
end

-- Code fences ------------------------------------------------------------
-- When no fence is open, recognize a valid opener and retain its full length.
-- While inside a fence, recognize only a same-character closing run at least
-- as long as the opener, followed by whitespace only.
local function fence_mark(line, fence)
  local run, rest = line:match("^%s*(```+)(.*)$")
  local ch = "`"
  if not run then run, rest = line:match("^%s*(~~~+)(.*)$"); ch = "~" end
  if not run then return nil end
  if fence then
    if run:sub(1, 1) == fence:sub(1, 1) and #run >= #fence and not rest:match("%S") then
      return run
    end
    return nil
  end
  if ch == "`" and rest:find("`", 1, true) then return nil end
  return run
end

local function fence_next(fence, mark)
  if not mark then return fence end
  if not fence then return mark end
  if mark:sub(1, 1) == fence:sub(1, 1) and #mark >= #fence then return nil end
  return fence
end

-- YAML metadata fences ---------------------------------------------------
-- Recognise fenced YAML metadata blocks (```yaml ... ``` or ~~~yaml ... ~~~)
-- and extract document metadata (title, author, date, page-layout, title-rule,
-- header-includes, references, etc.). Traditional `--- ... ---` blocks are
-- intentionally NOT recognized as metadata.
-- Verbatim YAML code blocks marked with run=false (or run="false") are preserved.
local function is_yaml_metadata_opener(line)
  local run, rest = line:match("^%s*(```+)(.*)$")
  if not run then run, rest = line:match("^%s*(~~~+)(.*)$") end
  if not run then return nil, false end
  local info = rest:match("^%s*{(.-)}%s*$") or rest:match("^%s*(%S.*)$")
  if not info then return run, false end
  local lower = info:lower()
  if lower:find("run%s*=%s*['\"]?false") then
    return run, false
  end
  if lower == "yaml" or lower:match("^yaml%s") or lower == ".yaml" or lower:match("^%.yaml%s") then
    return run, true
  end
  local inside_brace = rest:match("^%s*{(.-)}%s*$")
  if inside_brace then
    for item in inside_brace:lower():gmatch("%S+") do
      if item == "yaml" or item == ".yaml" then
        return run, true
      end
    end
  end
  return run, false
end

local function extract_yaml_fences(text)
  local out = {}
  local line_map = {}
  local open_fence = nil
  local opener_line = nil
  local yaml_buf = {}
  local meta = {}
  local orig_idx = 0

  for line in each_line(text) do
    orig_idx = orig_idx + 1
    if open_fence then
      if fence_mark(line, open_fence) then
        open_fence = nil
        while #yaml_buf > 0 and (yaml_buf[1]:match("^%s*$") or yaml_buf[1]:match("^%s*%-%-%-%s*$")) do
          table.remove(yaml_buf, 1)
        end
        while #yaml_buf > 0 and yaml_buf[#yaml_buf]:match("^%s*%-%-%-%s*$") do
          table.remove(yaml_buf, #yaml_buf)
        end
        if #yaml_buf > 0 then
          local yaml_str = table.concat(yaml_buf, "\n")
          local meta_doc = pandoc.read("---\n" .. yaml_str .. "\n---", "markdown+yaml_metadata_block")
          for k, v in pairs(meta_doc.meta) do
            if meta[k] == nil then meta[k] = v end
          end
        end
        yaml_buf = {}
        if #out > 0 and out[#out]:match("%S") then
          out[#out + 1] = ""
          line_map[#out] = orig_idx
        end
      else
        yaml_buf[#yaml_buf + 1] = line
      end
    else
      local run, is_yaml = is_yaml_metadata_opener(line)
      if is_yaml then
        open_fence = run
        opener_line = line
        yaml_buf = {}
      else
        out[#out + 1] = line
        line_map[#out] = orig_idx
      end
    end
  end

  if open_fence then
    out[#out + 1] = opener_line
    for _, yline in ipairs(yaml_buf) do
      out[#out + 1] = yline
    end
  end

  return table.concat(out, "\n"), meta, line_map
end

-- Brace balance of one line.  Escaped characters (\{ \} \\ \%) and comments are ignored,
-- otherwise  \newcommand{\lb}{\{}  looks unbalanced and swallows the rest of the document.
local function brace_balance(s)
  s = s:gsub("\\.", "")
  s = s:gsub("%%.*$", "")
  local o = select(2, s:gsub("{", ""))
  local c = select(2, s:gsub("}", ""))
  return o - c
end

-- Delete every match of `pat` unless it is directly followed by "(" (i.e. it is the
-- text of a Markdown link such as [source code](url), which must stay intact).
local function drop_unless_link(src, pat)
  return (src:gsub(pat .. "()", function(pos)
    if src:sub(pos, pos) == "(" then return nil end
    return ""
  end))
end

-- index just after the "}" that closes the "{" at position b (nil if unbalanced)
local function group_end(s, b)
  local depth, i = 1, b + 1
  while i <= #s do
    local c = s:sub(i, i)
    if c == "\\" then
      i = i + 1
    elseif c == "%" then
      local slashes, j = 0, i - 1
      while j >= 1 and s:byte(j) == 92 do slashes = slashes + 1; j = j - 1 end
      if slashes % 2 == 0 then
        local nl = s:find("\n", i + 1, true)
        i = nl or #s
      end
    elseif c == "{" then
      depth = depth + 1
    elseif c == "}" then
      depth = depth - 1
      if depth == 0 then return i + 1 end
    end
    i = i + 1
  end
  return nil
end

-- [OS-IND 5.6] Same fix as code-fence-runner 4.5: on POSIX fopen(dir,"rb")
-- SUCCEEDS (only reads fail with EISDIR), so a bare open/close reported
-- directories as existing files. The 1-byte-read err==nil check fixes that
-- while keeping 0-byte files "existing" (read(1) on EOF: nil,nil). No lfs in
-- Pandoc's Lua -- do not "simplify" to lfs.attributes.
local function file_exists(path)
  local fh = io.open(path, "rb")
  if not fh then return false end
  local _, err = fh:read(1)   -- empty file: nil,nil -> still a file; POSIX dir: read fails -> false
  fh:close()
  return err == nil
end

-- Lookup tables derived from the REGISTRY (built once, read-only afterwards).
local SUPER_LETTERS = {}   -- char -> base letter     (text AND math)
for cp, base in pairs(REGISTRY.SUPERSCRIPT_LETTERS) do SUPER_LETTERS[U(cp)] = base end

local MATH_SUP, MATH_SUB = {}, {}   -- char -> replacement, used inside math
for ch, base in pairs(SUPER_LETTERS) do MATH_SUP[ch] = base end
for cp, base in pairs(REGISTRY.SUPERSCRIPT_SIGNS) do MATH_SUP[U(cp)] = base end
for cp, base in pairs(REGISTRY.SUBSCRIPT_CHARS)   do MATH_SUB[U(cp)] = base end


-- ======================================================================
-- §5  STAGE A  --  TEXT PASSES  (string -> string, before pandoc parses)
-- ======================================================================

-- ----------------------------------------------------------------------
-- §5.1  Scrub rules: invisible characters, emoji, AI citation markers ...
--       Each rule is `function(text) -> text`, applied to ONE chunk of
--       prose in the order of SCRUB_RULES.  Fenced code is never passed in.
-- ----------------------------------------------------------------------
local function rule_invisible_chars(text)
  for _, cp in ipairs(REGISTRY.INVISIBLE_CODEPOINTS) do text = text:gsub(U(cp), "") end
  return text
end

local function rule_space_lookalikes(text)
  for _, cp in ipairs(REGISTRY.SPACE_CODEPOINTS) do text = text:gsub(U(cp), " ") end
  text = text:gsub(U(0x2011), "-")                      -- non-breaking hyphen
  return text
end

local function rule_citations(text)
  local original_length = utf8.len(text) or #text
  text = text:gsub(U(0xE200) .. ".-" .. U(0xE201), "")  -- ChatGPT cite blocks
  text = text:gsub("\xEE[\x80-\xBF][\x80-\xBF]", "")    -- leftover private-use chars
  text = text:gsub("\xEF[\x80-\xA3][\x80-\xBF]", "")
  text = text:gsub(U(0x3010) .. ".-" .. U(0x3011), "")  -- 【12†source】
  text = text:gsub(":contentReference%[oaicite:%d+%]{index=%d+}", "")  -- older ChatGPT
  text = text:gsub("%[cite_start%]", "")                -- Gemini / NotebookLM
  text = text:gsub("%s?%[cite:%s*[%d,%s%-]+%]", "")
  text = drop_unless_link(text, "%s?%[source:[^%]]*%]")
  text = drop_unless_link(text, "%s?%[source%s+%d[%d,%s%-]*%]")
  State.citation_strips = State.citation_strips + original_length - (utf8.len(text) or #text)
  return text
end

local function rule_emoji(text)
  text = text:gsub("✅", "✓"):gsub("❌", "✗"):gsub("⚠️", "!"):gsub("⚠", "!")
  local removed, n = 0, 0
  text, n = text:gsub("\xF0\x9F[\x8C-\xAB][\x80-\xBF]", "")
  removed = removed + n
  for _, cp in ipairs(REGISTRY.EMOJI_CODEPOINTS) do
    text, n = text:gsub(U(cp), "")
    removed = removed + n
  end
  State.emoji_strips = State.emoji_strips + removed
  return text
end

local function rule_utm(text)
  -- keep the query string valid:  ?utm_a=1&b=2  ->  ?b=2     ?utm_a=1  ->  (nothing)
  text = text:gsub("&utm_[%w_]+=[^%s%)&>%]]*", "")
  text = text:gsub("%?utm_[%w_]+=[^%s%)&>%]]*&", "?")
  text = text:gsub("%?utm_[%w_]+=[^%s%)&>%]]*", "")
  return text
end

-- NotebookLM / JSON-escaped math:  \\( x \\)  and  \\[ .. \\]  ->  \( x \)  and  \[ .. \]
local function rule_json_escaped_math(text)
  text = text:gsub("\\\\([%(%)%]])", "\\%1")
  -- \\[ is also a real LaTeX line break with spacing: \\[2mm]  \\[-1ex]  \\[0.5\baselineskip]
  -- Those are kept; every other \\[ is a doubly-escaped display-math opener.
  local src = text
  text = src:gsub("\\\\%[()", function(pos)
    local tail = src:sub(pos, pos + 60)
    if tail:match("^%s*[%d%.%-]+%s*%a+%s*%]") then return nil end
    local name = tail:match("^%s*[%d%.%-]*%s*\\(%a+)%s*%]")
    if name and (name:find("skip") or name:find("amount") or name:find("width") or name:find("height")) then
      return nil
    end
    return "\\["
  end)
  return text
end

-- HTML leftovers that AI chat UIs like to emit
local function rule_html_leftovers(text)
  text = text:gsub("<sub>(.-)</sub>", "\\textsubscript{%1}")
  text = text:gsub("<sup>(.-)</sup>", "\\textsuperscript{%1}")
  -- Preserve <br> inside Markdown pipe-table rows so a single row is not split across lines;
  -- raw_html_fix converts the surviving <br> inline into pandoc.LineBreak() inside the cell.
  local out = {}
  for line in each_line(text) do
    if line:match("^%s*|") then
      out[#out + 1] = line
    else
      out[#out + 1] = line:gsub("<br%s*/?>%s*$", "  "):gsub("<br%s*/?>%s*", "  \n")
    end
  end
  return table.concat(out, "\n")
end

-- LaTeX habit "Eq.~\eqref{..}" : a bare ~ in Markdown prose is literal, so use a real tie (\u{00A0} -> ~ in LaTeX)
local function rule_latex_ties(text)
  text = text:gsub("~(\\%a*ref%f[%A])", "\u{00A0}%1"):gsub("~(\\%a*cite%f[%A])", "\u{00A0}%1")
  return text
end

-- Protect starred LaTeX macros (\ref*{..}, \cite*{..}) from being parsed as Markdown emphasis pairs
local function rule_starred_commands(text)
  text = text:gsub("(\\%a+)%*(%b{})", "%1\\*%2")
  text = text:gsub("(\\%a+)%*(%b[])", "%1\\*%2")
  return text
end

-- Ordered list of scrub rules.  `when` names a CONFIG flag; no `when` = always on.
local SCRUB_RULES = {
  { name = "invisible-chars",     apply = rule_invisible_chars },
  { name = "space-lookalikes",    apply = rule_space_lookalikes },
  { name = "citations",           apply = rule_citations,   when = "strip_citations" },
  { name = "emoji",               apply = rule_emoji,       when = "strip_emoji" },
  { name = "utm-tracking",        apply = rule_utm,         when = "strip_utm" },
  { name = "json-escaped-math",   apply = rule_json_escaped_math },
  { name = "html-leftovers",      apply = rule_html_leftovers },
  { name = "latex-ties",          apply = rule_latex_ties },
  { name = "starred-commands",    apply = rule_starred_commands },
}

local function scrub_chunk(text)
  for _, rule in ipairs(SCRUB_RULES) do
    if rule.when == nil or CONFIG[rule.when] then text = rule.apply(text) end
  end
  return text
end

-- Scrub everything EXCEPT fenced code blocks (``` or ~~~), so code samples are never altered.
local function scrub(text)
  text = text:gsub("^" .. U(0xFEFF), ""):gsub("\r\n?", "\n")
  local out, buf, fence = {}, {}, nil
  local function flush(is_code)
    if #buf == 0 then return end
    local s = table.concat(buf, "\n")
    out[#out+1] = is_code and s or scrub_chunk(s)
    buf = {}
  end
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark and not fence then
      flush(false); fence = mark; buf[#buf+1] = line
    elseif mark and fence then
      buf[#buf+1] = line; flush(true); fence = nil
    else
      buf[#buf+1] = line
    end
  end
  flush(fence ~= nil)
  return table.concat(out, "\n")
end

-- ----------------------------------------------------------------------
-- §5.2  Fence masking: lets plain-text searches ignore code samples
-- ----------------------------------------------------------------------
-- Same text, but every backslash inside a fenced block is replaced by \1, so a
-- "\begin{document}" shown as an example in a code block is never mistaken for a real one.
local function mask_fences(text)
  local out, fence = {}, nil
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark and not fence then
      fence = mark; out[#out+1] = (line:gsub("\\", "\1"))
    elseif mark and fence then
      fence = nil; out[#out+1] = (line:gsub("\\", "\1"))
    elseif fence then
      out[#out+1] = (line:gsub("\\", "\1"))
    else
      out[#out+1] = line
    end
  end
  return table.concat(out, "\n")
end

-- ----------------------------------------------------------------------
-- §5.3  Math repair
-- ----------------------------------------------------------------------

-- Fix $-math on ONE line: NotebookLM's \$..\$, "$ x $", and "|" inside table cells
local function fix_math_line(line)
  -- NotebookLM escapes its own math:  \$ \psi_0 \$   ->  $ \psi_0 $
  local function unescape(inner)
    if not inner:match("[\\^_{}=]") then return nil end      -- real currency, leave alone
    inner = inner:gsub("\\([_%^%*|])", "%1"):gsub("\\%$", "$")
    return inner
  end
  line = line:gsub("\\%$\\%$(.-)\\%$\\%$", function(i) local r = unescape(i); return r and ("$$" .. r .. "$$") or nil end)
  line = line:gsub("\\%$(.-)\\%$",           function(i) local r = unescape(i); return r and ("$"  .. r .. "$")  or nil end)

  local is_table = line:match("^%s*|") ~= nil
  local function is_escaped(str, pos)
    local slashes, j = 0, pos - 1
    while j >= 1 and str:sub(j, j) == "\\" do slashes = slashes + 1; j = j - 1 end
    return slashes % 2 == 1
  end
  local out, i, n = {}, 1, #line
  while i <= n do
    local s = line:find("%$", i)
    if not s then out[#out+1] = line:sub(i); break end
    if is_escaped(line, s) then                               -- escaped dollar = currency
      out[#out+1] = line:sub(i, s); i = s + 1
    elseif line:sub(s+1, s+1) == "$" then                     -- $$ .. $$ on the same line
      local e = line:find("%$%$", s + 2)
      if not e then out[#out+1] = line:sub(i); break end
      out[#out+1] = line:sub(i, e + 1); i = e + 2
    else                                                      -- inline $ .. $
      local e = line:find("%$", s + 1)
      while e do
        if is_escaped(line, e) or line:sub(e+1, e+1):match("%d") then
          e = line:find("%$", e + 1)
        else
          break
        end
      end
      if not e then
        out[#out+1] = line:sub(i, s); i = s + 1
      else
        local inner = line:sub(s + 1, e - 1)
        if inner:match("[\\^_{}=]") then
          inner = inner:gsub("^%s+", ""):gsub("%s+$", "")       -- "$ x $" is not math in pandoc
          if is_table then inner = inner:gsub("([^\\])|", "%1\\vert "):gsub("^|", "\\vert ") end
        end
        out[#out+1] = line:sub(i, s - 1) .. "$" .. inner .. "$"
        i = e + 1
      end
    end
  end
  return table.concat(out)
end

-- ---------------- inline $ .. $ that spans several lines ----------------------------
-- Pandoc accepts  $a +\n b$  but NOT  "$ a +\n b $"  (a space next to a $ means "currency").
-- fix_math_line already trims spaces for math on ONE line; here the same is done when the pair
-- crosses a line break, but only when it is clearly math:
--   * the text between the two $ contains a math marker  \ ^ _ { } =
--   * the closing $ is not glued to a word / command / bracket / digit that follows it,
--     and is not followed by a number ("$ 5 ... $ 7" is currency)
--   * the opening $ is not glued to a word before it
-- Never touched: code fences, indented code blocks, `code spans`, \$ , $$..$$, table rows,
-- headings, raw \begin/\end lines, and list items (a list item never continues into the next item).
local function fix_paragraph(s)
  if not s:find("\n", 1, true) or not s:find("$", 1, true) then return s end
  local out, i, n = {}, 1, #s
  while i <= n do
    local c = s:sub(i, i)
    if c == "\\" then                                         -- escaped char (\$ included)
      out[#out+1] = s:sub(i, i + 1); i = i + 2
    elseif c == "`" then                                      -- code span: copy verbatim
      local k = #s:match("^`+", i)
      local j, close = i + k, nil
      while true do
        local a, b = s:find("`+", j)
        if not a then break end
        if b - a + 1 == k then close = b; break end
        j = b + 1
      end
      if close then out[#out+1] = s:sub(i, close); i = close + 1
      else out[#out+1] = s:sub(i, i + k - 1); i = i + k end
    elseif c == "$" then
      if s:sub(i + 1, i + 1) == "$" then                      -- $$ .. $$ : copy verbatim
        local e = s:find("$$", i + 2, true)
        if e then out[#out+1] = s:sub(i, e + 1); i = e + 2
        else out[#out+1] = "$$"; i = i + 2 end
      else
        local e = i + 1                                       -- closing unescaped $
        while true do
          e = s:find("[$\\]", e)
          if not e then break end
          if s:sub(e, e) == "\\" then e = e + 2 else break end
        end
        if not e then
          out[#out+1] = "$"; i = i + 1
        else
          local inner = s:sub(i + 1, e - 1)
          local after, before = s:sub(e + 1, e + 1), (i > 1) and s:sub(i - 1, i - 1) or ""
          if not inner:find("\n", 1, true) then               -- same line: fix_math_line's job
            out[#out+1] = s:sub(i, e); i = e + 1
          elseif not inner:match("^%s") and not inner:match("%s$") and not after:match("%d") then
            out[#out+1] = s:sub(i, e); i = e + 1              -- already valid for pandoc
          elseif inner:find("[\\^_{}=]") and not after:match("[%w\\{(%[$]") and not before:match("%w")
              and not s:sub(e + 1):match("^%s*%d") then          -- "$ 5 .. $ 7" is currency, not math
            local t = inner:gsub("^%s+", ""):gsub("%s+$", "")
            out[#out+1] = "$" .. t .. "$"; i = e + 1          -- trim: now valid math
          else
            out[#out+1] = "$"; i = i + 1                      -- not clearly math: leave as is
          end
        end
      end
    else
      local j = s:find("[\\`$]", i + 1)
      out[#out+1] = s:sub(i, (j or n + 1) - 1); i = j or n + 1
    end
  end
  return table.concat(out)
end

-- ---------------- list-item continuation lines inside open inline math ----------------------
-- A formula that continues on a line starting with "- ", "+ ", "* " or "1." looks like a new
-- list item (to this filter and to pandoc), so the $ .. $ pair is cut in two:
--       - The energy is $E = a
--         + b + c$                    <- read as a NEW list item, math is broken
-- open_math(s) returns the closer ("$", "$$", "\)" or "\]") of a math formula that is still open
-- at the end of s, or nil when every formula is closed.  Handles  $..$  $$..$$  \(..\)  \[..\]
-- like LaTeX does: inside a formula only its own closer ends it.  Code spans and escaped
-- characters (\$ \\ \\[2mm] ...) are skipped.
local function open_math(s)
  local i, n, closer = 1, #s, nil
  while i <= n do
    local c = s:sub(i, i)
    if closer then
      if c == "\\" then
        if (closer == "\\)" or closer == "\\]") and s:sub(i, i + 1) == closer then
          closer = nil
        end
        i = i + 2
      elseif c == "$" and closer == "$$" then
        if s:sub(i + 1, i + 1) == "$" then closer = nil; i = i + 2 else i = i + 1 end
      elseif c == "$" and closer == "$" then
        closer = nil; i = i + 1
      else
        i = i + 1
      end
    elseif c == "\\" then
      local d = s:sub(i + 1, i + 1)
      if d == "(" then closer = "\\)"
      elseif d == "[" then closer = "\\]" end
      i = i + 2
    elseif c == "`" then
      local k = #s:match("^`+", i)
      local j, close = i + k, nil
      while true do
        local a, b = s:find("`+", j)
        if not a then break end
        if b - a + 1 == k then close = b; break end
        j = b + 1
      end
      i = close and (close + 1) or (i + k)
    elseif c == "$" then
      if s:sub(i + 1, i + 1) == "$" then closer = "$$"; i = i + 2 else closer = "$"; i = i + 1 end
    else
      i = i + 1
    end
  end
  return closer
end

local function single_dollar_positions(s)
  local positions, i = {}, 1
  while i <= #s do
    local c = s:sub(i, i)
    if c == "\\" then
      i = i + 2
    elseif c == "`" then
      local ticks = #s:match("^`+", i)
      local search, close = i + ticks, nil
      while true do
        local a, b = s:find("`+", search)
        if not a then break end
        if b - a + 1 == ticks then close = b; break end
        search = b + 1
      end
      i = close and close + 1 or i + ticks
    elseif c == "$" then
      if s:sub(i + 1, i + 1) == "$" then
        local close = s:find("$$", i + 2, true)
        i = close and close + 2 or i + 2
      else
        positions[#positions+1] = i
        i = i + 1
      end
    else
      i = i + 1
    end
  end
  return positions
end

-- A line that is never part of running paragraph text: blank, table row, heading, \begin / \end, horizontal rule / YAML boundary.
local function is_structural_line(line)
  return not line:match("%S") or line:match("^[%s>]*|") or line:match("^[%s>]*#+%s")
      or line:match("^[%s>]*\\begin%s*{") or line:match("^[%s>]*\\end%s*{")
      or line:match("^[%s>]*%-%-%-+%s*$")
      or line:match("^[%s>]*\\newpage%s*$") or line:match("^[%s>]*\\clearpage%s*$") or line:match("^[%s>]*\\pagebreak%s*$")
      or line:find("FIXGROUPS_LITERAL", 1, true) ~= nil
end

-- Same rule as a LaTeX compiler (Overleaf): once a single $ is open, the formula runs to the next
-- unescaped $ whatever the following lines start with.  So a list-looking line continues the
-- formula whenever the open $ is closed LATER IN THE SAME PARAGRAPH (a blank line, heading,
-- table row, \begin/\end line or code fence ends the paragraph; LaTeX would raise an error there,
-- so nothing is joined and the text is left as it is).
local function is_para_boundary(line)
  return is_structural_line(line) or fence_mark(line) ~= nil
end

local function continues_open_math(para_text, lines, idx)
  local closer = open_math(para_text)
  if not closer then return false end
  local pending
  if closer == "$" then
    local positions = single_dollar_positions(para_text)
    local opening = positions[#positions]
    if opening then pending = para_text:sub(opening + 1) end
  end
  local t = para_text
  for j = idx, #lines do
    if is_para_boundary(lines[j]) then return false end
    if pending then
      local continuation = pending .. "\n" .. lines[j]
      local positions = single_dollar_positions(continuation)
      if #positions > 0 then
        local formula = continuation:sub(1, positions[1] - 1)
        return formula:find("[\\^_{}=]") ~= nil
      end
    end
    t = t .. "\n" .. lines[j]
    if open_math(t) == nil then return true end
  end
  return false
end

local function fix_multiline_math(text)
  local out, para, list_para, fence = {}, {}, false, nil
  local joined_items = 0
  local function flush()
    if #para > 0 then out[#out+1] = fix_paragraph(table.concat(para, "\n")); para = {} end
  end
  local lines = split_lines(text)
  for idx, line in ipairs(lines) do
    local mark = fence_mark(line, fence)
    if mark then
      flush()
      fence = fence_next(fence, mark)
      out[#out+1] = line
    elseif fence or is_structural_line(line)
        or (#para == 0 and (line:match("^    ") or line:match("^\t"))) then
      flush(); out[#out+1] = line                              -- block boundary / not paragraph text
                                                               -- (incl. indented code blocks)
    else
      local is_item = line:match("^%s*[-*+]%s") or line:match("^%s*%d+[.)]%s")
      if is_item and #para > 0 and continues_open_math(table.concat(para, "\n"), lines, idx) then
        -- formula continues on a line that merely LOOKS like a list marker: glue it to the
        -- previous line so the marker is no longer at the start of a line
        para[#para] = para[#para] .. " " .. line:gsub("^%s+", "")
        joined_items = joined_items + 1
      else
        if #para > 0 and list_para and is_item then flush() end  -- next list item = new unit
        if #para == 0 then list_para = is_item ~= nil end
        para[#para+1] = line
      end
    end
  end
  flush()
  if joined_items > 0 then
    warn(string.format("joined %d formula continuation line(s) that started like a list item", joined_items))
  end
  return table.concat(out, "\n")
end

-- ----------------------------------------------------------------------
-- §5.4  Hoisting of preamble commands (\usepackage, \newcommand, ...)
-- ----------------------------------------------------------------------

-- Decide what to do with a (possibly multi-line) definition; returns true if it was consumed
-- (dropped or moved to State.hoisted), false if the caller must keep it in the body.
local function package_commands(block)
  local commands, pos = {}, 1
  while true do
    local start = block:find("\\usepackage", pos, true)
    if not start then break end
    local after = start + #"\\usepackage"
    if block:sub(after, after):match("[%a@]") then
      pos = after
    else
      local cursor = after
      while block:sub(cursor, cursor):match("%s") do cursor = cursor + 1 end
      local options = ""
      if block:sub(cursor, cursor) == "[" then
        options = block:sub(cursor):match("^%b[]") or ""
        if options == "" then return nil end
        cursor = cursor + #options
        while block:sub(cursor, cursor):match("%s") do cursor = cursor + 1 end
      end
      if block:sub(cursor, cursor) ~= "{" then return nil end
      local finish = group_end(block, cursor)
      if not finish then return nil end
      local names = block:sub(cursor + 1, finish - 2)
      local keep = {}
      for name in names:gmatch("[^,%s]+") do
        if not REGISTRY.SKIP_PACKAGES[name] then keep[#keep+1] = name end
      end
      if #keep > 0 then
        commands[#commands+1] = "\\usepackage" .. options .. "{" .. table.concat(keep, ",") .. "}"
      end
      pos = finish
    end
  end
  return commands
end

local function hoist(block, in_preamble)
  local cmd = block:match("^%s*\\(%a+)")
  if not cmd then return false end
  if in_preamble then
    if REGISTRY.PREAMBLE_DROP[cmd] then return true end
    local val = block:match("^%s*\\%a+%s*(%b{})")
    if REGISTRY.PREAMBLE_META[cmd] and val then
      State.extra_meta[cmd] = val:sub(2, -2); return true
    end
  elseif not REGISTRY.BODY_HOIST[cmd] then
    return false
  end
  if cmd == "usepackage" then
    local commands = package_commands(block:gsub("%%[^\n]*$", ""))
    if not commands then
      warn("could not parse pasted \\usepackage command; leaving it in the body")
      return false
    end
    for _, package in ipairs(commands) do State.hoisted[#State.hoisted+1] = package end
    return true
elseif cmd == "newtheorem" then
    block = block:gsub("\\newtheorem\\%*", "\\newtheorem*")
    local nm = block:match("\\newtheorem%*?%s*{([^}]*)}")
    if nm then nm = nm:match("^%s*(.-)%s*$") end
    if nm and REGISTRY.THEOREMS[nm] then return true end
    if nm then REGISTRY.DIV_ENVS[nm] = true end
  end
  if cmd == "DeclareMathOperator" or cmd:match("^DeclarePairedDelimiter") then
    local target = block:match("^%s*\\%a+%*?%s*(%b{})")
    if target then target = target:sub(2, -2):match("^%s*(.-)%s*$")
    else target = block:match("^%s*\\%a+%*?%s*(\\[%a@]+)") end
    if target and not target:match("^\\") then target = "\\" .. target end
    if target then block = "\\let" .. target .. "\\relax " .. block end
  end
  -- A pasted \newcommand must win over packages the template loads (physics defines
  -- \ket, \dd, ...): DeclareRobustCommand takes the same syntax and never raises
  -- "command already defined".
  block = block:gsub("^(%s*)\\newcommand%f[%A]", "%1\\DeclareRobustCommand")
  State.hoisted[#State.hoisted+1] = block
  return true
end

-- Walk the text line by line, outside code fences, collecting preamble-type commands.
-- Returns the text that stays in the body (and runs fix_math_line on it).
local function process_lines(text, in_preamble)
  local out, fence, tikz_depth = {}, nil, 0
  local pending, bal = nil, 0
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if pending then
      pending = pending .. "\n" .. line; bal = bal + brace_balance(line)
      if bal <= 0 then
        if not hoist(pending, in_preamble) then out[#out+1] = pending end
        pending = nil
      end
    elseif mark then
      fence = fence_next(fence, mark)
      out[#out+1] = line
    elseif fence then
      out[#out+1] = line
    else
      local begins = 0
      for _ in line:gmatch("\\begin%s*{tikzpicture}") do begins = begins + 1 end
      local ends = 0
      for _ in line:gmatch("\\end%s*{tikzpicture}") do ends = ends + 1 end
      if tikz_depth > 0 or begins > 0 then
        out[#out+1] = line
        tikz_depth = math.max(0, tikz_depth + begins - ends)
      else
      local cmd = line:match("^%s*\\(%a+)")
      if cmd and (in_preamble or REGISTRY.BODY_HOIST[cmd]) and not line:match("^%s*\\begin") then
        bal = brace_balance(line)
        if bal > 0 then pending = line
        elseif not hoist(line, in_preamble) then out[#out+1] = fix_math_line(line) end
      elseif in_preamble then
        if line:match("%S") and not line:match("^%s*%%") then State.hoisted[#State.hoisted+1] = line end
      else
        out[#out+1] = fix_math_line(line)
      end
      end
    end
  end
  if pending then out[#out+1] = pending end
  return table.concat(out, "\n")
end

-- ----------------------------------------------------------------------
-- §5.5  Structural rewrites
-- ----------------------------------------------------------------------
local function is_table_row(line) return line:match("^[%s>]*|.*|%s*$") ~= nil end

-- pandoc needs a blank line before a pipe table; AI output often omits it
local function space_tables(text)
  local out, fence, prev, display = {}, nil, "", nil
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      fence = fence_next(fence, mark)
    elseif not fence and is_table_row(line) and prev:match("%S") and not is_table_row(prev) then
      if not display then out[#out+1] = line:match("^([%s>]*>)") or "" end
    end
    out[#out+1] = line
    if not fence then
      if display == "$$" then
        local _, count = line:gsub("%$%$", "")
        if count % 2 == 1 then display = nil end
      elseif display == "\\]" then
        if line:find("\\]", 1, true) then display = nil end
      elseif line:find("$$", 1, true) then
        local _, count = line:gsub("%$%$", "")
        if count % 2 == 1 then display = "$$" end
      elseif line:find("\\[", 1, true) then
        display = "\\]"
        if line:find("\\]", 1, true) then display = nil end
      end
    end
    prev = line
  end
  return table.concat(out, "\n")
end

-- ---------------- Markdown emphasis inside itemize / enumerate / description ------------
-- Inside these three environments (and only there) **bold** -> \textbf{bold} and *italic* ->
-- \emph{italic}, done as plain text rewriting: pandoc never re-reads the list, so \item and the
-- list layout are untouched.  Skipped on purpose: math ($..$ $$..$$ \(..\) \[..\]), \* , the
-- optional [..] after \begin{..}, comments (% ..), fenced code, nested environments such as
-- tabular/tikzpicture (the innermost open environment must be the list), and a * that is
-- not a real emphasis marker (2*3*4, "5 * 3 and 2 * 4": needs non-space inside, not glued to a word).
local function md_emph(seg)
  local keep = {}
  local function stash(m) keep[#keep+1] = m; return "\2" .. #keep .. "\2" end
  seg = seg:gsub("\\%$", stash):gsub("\\%*", stash)
  seg = seg:gsub("%$%$.-%$%$", stash):gsub("%$[^%$]-%$", stash)
  seg = seg:gsub("\\%(.-\\%)", stash):gsub("\\%[.-\\%]", stash)
  local orig = seg
  seg = orig:gsub("()%*%*([^*]+)%*%*()", function(a, c, b)
    local pre, post = orig:sub(a - 1, a - 1), orig:sub(b, b)
    if c:match("^%s") or c:match("%s$") then return nil end
    if a > 1 and pre:match("[%w\\*]") then return nil end
    if post:match("[%w*]") then return nil end
    State.md_list_fixes = State.md_list_fixes + 1
    return "\\textbf{" .. c .. "}"
  end)
  orig = seg
  seg = orig:gsub("()%*([^*]+)%*()", function(a, c, b)
    local pre, post = orig:sub(a - 1, a - 1), orig:sub(b, b)
    if c:match("^%s") or c:match("%s$") then return nil end
    if a > 1 and pre:match("[%w\\*]") then return nil end
    if post:match("[%w*]") then return nil end
    State.md_list_fixes = State.md_list_fixes + 1
    return "\\emph{" .. c .. "}"
  end)
  return (seg:gsub("\2(%d+)\2", function(n) return keep[tonumber(n)] end))
end

local function md_in_lists(text)
  local out, fence, stack = {}, nil, {}
  local function conv(seg) return REGISTRY.LIST_ENVS[stack[#stack] or ""] and md_emph(seg) or seg end
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      fence = fence_next(fence, mark)
      out[#out+1] = line
    elseif fence or line:sub(1, 1) == "%" then
      out[#out+1] = line                                  -- fenced code / comment line
    else
      local cpos = nil
      local i = 1
      while i <= #line do
        if line:byte(i) == 37 then
          local slashes, j = 0, i - 1
          while j >= 1 and line:byte(j) == 92 do slashes = slashes + 1; j = j - 1 end
          if slashes % 2 == 0 then cpos = i; break end
        end
        i = i + 1
      end
      local body, tail = line, ""
      if cpos then body = line:sub(1, cpos - 1); tail = line:sub(cpos) end
      local res, pos = {}, 1
      for s, cmd, name, e in body:gmatch("()\\(%a+)%s*{(%a+)%*?}()") do
        if cmd == "begin" or cmd == "end" then
          res[#res+1] = conv(body:sub(pos, s - 1))
          res[#res+1] = body:sub(s, e - 1)
          pos = e
          if cmd == "begin" then
            stack[#stack+1] = name
            local opt = body:match("^%s*%b[]", e)            -- \begin{itemize}[leftmargin=*]
            if opt then res[#res+1] = body:sub(e, e + #opt - 1); pos = e + #opt end
          elseif stack[#stack] == name then
            stack[#stack] = nil
          end
        end
      end
      res[#res+1] = conv(body:sub(pos))
      out[#out+1] = table.concat(res) .. tail
    end
  end
  if State.md_list_fixes > 0 then
    warn(string.format("converted %d Markdown emphasis mark(s) inside itemize/enumerate/description", State.md_list_fixes))
  end
  return table.concat(out, "\n")
end

-- \begin{theorem}[Name] ... \end{theorem}  ->  fenced Div, so the body is parsed as Markdown.
-- div_fix() turns the Div back into \begin{theorem}[Name] ... \end{theorem}.
-- Only used when begin and end are on separate lines; everything else stays raw LaTeX.
-- Supports arbitrary nesting (e.g. quote or proof inside theorem) via an environment stack.
local function envs_to_divs(text)
  for nm in text:gmatch("\\newtheorem%*?%s*{([^}]*)}") do
    nm = nm:match("^%s*(.-)%s*$")
    REGISTRY.DIV_ENVS[nm] = true
  end
  local out, fence = {}, nil
  local env_stack = {}
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      fence = fence_next(fence, mark)
      out[#out+1] = line
    elseif fence then
      out[#out+1] = line
    else
      local env, rest = line:match("^%s*\\begin%s*{([%a*]+)}(.*)$")
      if env and REGISTRY.DIV_ENVS[env] and not rest:match("\\end%s*{" .. env:gsub("%*", "%%*") .. "}") then
        local opt, tail = rest:match("^%s*(%b[])(.*)$")
        if not opt then tail = rest end
        local title_group = nil
        if env == "marginbox" then
          title_group, tail = tail:match("^%s*(%b{})(.*)$")
        end
        State.env_opts[#State.env_opts + 1] = opt or ""
        env_stack[#env_stack + 1] = env
        out[#out+1] = ""
        local title_attr = title_group and string.format(' ltitle="%s"', title_group:sub(2, -2):gsub('"', '\\"')) or ""
        out[#out+1] = string.format('::: {.latexenv lenv="%s" lopt="%d"%s}', env, #State.env_opts, title_attr)
        if tail:match("%S") then out[#out+1] = (tail:gsub("^%s+", "")) end
      else
        local before, e, after = line:match("^(.-)\\end%s*{([%a*]+)}(.*)$")
        if #env_stack > 0 and e == env_stack[#env_stack] and (not after or after:match("^%s*$") or after:match("^%s*%%")) then
          if before:match("%S") then out[#out+1] = before end
          out[#out+1] = ":::"
          if after and after:match("%S") then out[#out+1] = after end
          out[#out+1] = ""
          env_stack[#env_stack] = nil
        else
          out[#out+1] = line
        end
      end
    end
  end
  while #env_stack > 0 do
    out[#out+1] = ":::"
    env_stack[#env_stack] = nil
  end
  return table.concat(out, "\n")
end

-- ----------------------------------------------------------------------
-- §5.6  Text pipeline.  Each pass is `function(text) -> text`; ORDER MATTERS
--       and is documented on every row.
-- ----------------------------------------------------------------------

-- A pasted full document: process its preamble (hoist / drop / collect metadata) and keep
-- only the text between \begin{document} and \end{document}.
local function pass_unwrap_document(text)
  local masked = mask_fences(text)
  local bs, be = masked:find("\\begin%s*{document}")
  local es, ee = masked:match("^.*()(\\end%s*{document})")
  local ds, de = masked:find("\\documentclass")
  if bs and es and es > be and ds and ds < bs then
    local finish = es + #ee - 1
    process_lines(text:sub(ds, bs - 1), true)
    local before_dc = text:sub(1, ds - 1)
    local doc_body = text:sub(be + 1, es - 1)
    local after_doc = finish and text:sub(finish + 1) or ""
    text = before_dc .. "\n" .. doc_body .. "\n" .. after_doc
  end
  return text
end

local function pass_drop_maketitle(text)
  return (text:gsub("\\maketitle%s*", ""))
end

local function pass_hoist_body_commands(text)
  return process_lines(text, false)
end

-- Bare AMS math environments (align, equation, gather, multline...) in Markdown prose
-- would otherwise be treated as plain text and escaped to \textbackslash begin under -raw_tex.
-- Wrap them in $$ ... $$ so Pandoc parses them as native DisplayMath, which math_fix unwraps cleanly.
local function pass_wrap_bare_math_envs(text)
  local out, fence, in_display = {}, nil, false
  local cur_env, env_lines, cur_bq = nil, nil, nil
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      fence = fence_next(fence, mark)
      out[#out+1] = line
    elseif fence then
      out[#out+1] = line
    else
      if not cur_env then
        local d1 = 0
        for _ in line:gmatch("%$%$") do d1 = d1 + 1 end
        if d1 % 2 == 1 then in_display = not in_display end

        local prefix, b_env = line:match("^(.-)(\\begin%s*{[%a*]+}.*)$")
        local env = not in_display and (b_env or line):match("\\begin%s*{([%a*]+)}")
        local base_env = env and env:gsub("%*$", "")
        if base_env and REGISTRY.MATH_ENVS[base_env] and not line:match("%$%$") and not line:match("\\%[") then
          local bq = prefix and prefix:match("^([%s>]*>)%s*")
          local prose = prefix
          if bq then
            if not bq:match("%s$") then bq = bq .. " " end
            prose = prefix:sub(#bq + 1)
          end
          if prose and prose:match("%S") then out[#out+1] = (bq or "") .. prose end
          cur_bq = bq
          cur_env = env
          local body_line = b_env or line
          local e_env, suffix = body_line:match("^(.*\\end%s*{" .. env:gsub("%*", "%%*") .. "})(.*)$")
          local bq_pfx = bq or ""
          if e_env then
            out[#out+1] = bq_pfx .. "$$\n" .. bq_pfx .. e_env .. "\n" .. bq_pfx .. "$$"
            if suffix and suffix:match("%S") then out[#out+1] = bq_pfx .. suffix:gsub("^%s*", "") end
            cur_env = nil; env_lines = nil; cur_bq = nil
          else
            env_lines = { body_line }
          end
        else
          out[#out+1] = line
        end
      else
        local stripped_line = line
        if cur_bq then
          local rest = line:match("^[%s>]*>(.*)$")
          if rest then stripped_line = rest:gsub("^%s", "") end
        end
        local e_env, suffix = stripped_line:match("^(.*\\end%s*{" .. cur_env:gsub("%*", "%%*") .. "})(.*)$")
        local bq_pfx = cur_bq or ""
        if e_env then
          env_lines[#env_lines+1] = e_env
          out[#out+1] = bq_pfx .. "$$\n" .. bq_pfx .. table.concat(env_lines, "\n" .. bq_pfx) .. "\n" .. bq_pfx .. "$$"
          if suffix and suffix:match("%S") then out[#out+1] = bq_pfx .. suffix:gsub("^%s*", "") end
          cur_env = nil; env_lines = nil; cur_bq = nil
        else
          env_lines[#env_lines+1] = stripped_line
        end
      end
    end
  end
  if cur_env and env_lines then
    for _, l in ipairs(env_lines) do out[#out+1] = l end
  end
  return table.concat(out, "\n")
end

local TEXT_PASSES = {
  { name = "scrub",               apply = scrub },                -- 1. normalise characters, strip AI debris
  { name = "unwrap-document",     apply = pass_unwrap_document }, -- 2. needs clean text to find \begin{document}
  { name = "drop-maketitle",      apply = pass_drop_maketitle },  -- 3. the template prints the title itself
  { name = "space-tables",        apply = space_tables },         -- 4. blank line before pipe tables
  { name = "multiline-math",      apply = fix_multiline_math },   -- 5. must see paragraphs BEFORE hoisting
  { name = "wrap-math-envs",      apply = pass_wrap_bare_math_envs }, -- 6. bare \begin{align} -> $$ for -raw_tex
  { name = "hoist-commands",      apply = pass_hoist_body_commands }, -- 7. also runs fix_math_line per line
  { name = "markdown-in-lists",   apply = md_in_lists },          -- 8. after hoisting: lists are final
  { name = "environments-to-divs",apply = envs_to_divs },         -- 9. last: output goes straight to pandoc
}

local function mask_inline_code(text, store)
  local out, pos = {}, 1
  while pos <= #text do
    local a, b = text:find("`+", pos)
    if not a then out[#out+1] = text:sub(pos); break end
    local slashes, j = 0, a - 1
    while j >= 1 and text:sub(j, j) == "\\" do slashes = slashes + 1; j = j - 1 end
    if slashes % 2 == 1 then
      out[#out+1] = text:sub(pos, b); pos = b + 1
    else
      local ticks = b - a + 1
      local close
      local search = b + 1
      while true do
        local x, y = text:find("`+", search)
        if not x then break end
        if y - x + 1 == ticks then
          close = y
          break
        end
        search = y + 1
      end
      if close then
        out[#out+1] = text:sub(pos, a - 1)
        store[#store+1] = text:sub(a, close)
        out[#out+1] = "\1FIXGROUPS_LITERAL_" .. #store .. "\2"
        pos = close + 1
      else
        out[#out+1] = text:sub(pos, b)
        pos = b + 1
      end
    end
  end
  return table.concat(out)
end

local function mask_literals(text)
  local store, out, prose, block = {}, {}, {}, {}
  local fence, verbatim = nil, nil
  local in_list = false
  local function stash(value)
    store[#store+1] = value
    return "\1FIXGROUPS_LITERAL_" .. #store .. "\2"
  end
  local function flush_prose()
    if #prose > 0 then
      out[#out+1] = mask_inline_code(table.concat(prose, "\n"), store)
      prose = {}
    end
  end
  local function flush_block()
    flush_prose()
    out[#out+1] = stash(table.concat(block, "\n"))
    block = {}
  end
  for line in each_line(text) do
    if fence then
      block[#block+1] = line
      if fence_mark(line, fence) then fence = nil; flush_block() end
    elseif verbatim then
      block[#block+1] = line
      if line:match("\\end%s*{" .. verbatim:gsub("%*", "%%*") .. "}") then verbatim = nil; flush_block() end
    else
      local mark = fence_mark(line)
      local env = line:match("^%s*\\begin%s*{(verbatim%*?)}")
          or line:match("^%s*\\begin%s*{(Verbatim%*?)}")
          or line:match("^%s*\\begin%s*{(lstlisting%*?)}")
          or line:match("^%s*\\begin%s*{(minted%*?)}")
      if mark then
        in_list = false
        flush_prose()
        fence = mark
        block = { line }
      elseif env then
        in_list = false
        flush_prose()
        block = { line }
        if line:match("\\end%s*{" .. env:gsub("%*", "%%*") .. "}") then flush_block()
        else verbatim = env end
      elseif line:match("^    ") or line:match("^\t") then
        local is_list_item = line:match("^%s*[%*%-%+]%s+")
            or line:match("^%s*%d+[%.%]%)]%s+")
            or line:match("^%s*%([%a%d]+%)%s+")
            or line:match("^%s*[%a][%.)]%s+")
        local is_math_or_env = line:match("^%s*\\%[")
            or line:match("^%s*\\\\%[")
            or line:match("^%s*\\%(")
            or line:match("^%s*\\\\%(")
            or line:match("^%s*%$%$")
            or line:match("^%s*\\begin%s*{")
            or line:match("^%s*\\end%s*{")
            or line:match("^%s*\\%a+")
        if is_list_item then
          in_list = true
          prose[#prose+1] = line
        elseif in_list or is_math_or_env then
          prose[#prose+1] = line
        else
          flush_prose()
          out[#out+1] = stash(line)
        end
      else
        local is_list_item = line:match("^%s*[%*%-%+]%s+")
            or line:match("^%s*%d+[%.%]%)]%s+")
            or line:match("^%s*%([%a%d]+%)%s+")
            or line:match("^%s*[%a][%.)]%s+")
        if is_list_item then
          in_list = true
        elseif not line:match("^%s*$") then
          in_list = false
        end
        prose[#prose+1] = line
      end
    end
  end
  if #block > 0 then flush_block() end
  flush_prose()
  local masked = table.concat(out, "\n")
  local function restore(value)
    return (value:gsub("\1FIXGROUPS_LITERAL_(%d+)\2", function(n)
      return store[tonumber(n)]
    end))
  end
  return masked, restore
end

-- Block elements (code fences and horizontal rules) require blank line boundaries.
-- AI responses and user notes often omit them (e.g. text directly touching ```python
-- or --- touching questions/headings). Ensure an empty line precedes and follows
-- every opening/closing code fence and every horizontal rule (---, ***, ___).
local function space_fences(text)
  local lines = {}
  for line in each_line(text) do lines[#lines + 1] = line end
  local out = {}
  local fence = nil
  for i, line in ipairs(lines) do
    if not fence then
      local mark = fence_mark(line, nil)
      if mark then
        if #out > 0 and out[#out]:match("%S") then
          out[#out + 1] = ""
        end
        out[#out + 1] = line
        fence = mark
      else
        local is_hr = line:match("^%s*%-%-%-+%s*$") or line:match("^%s*%*%*%*+%s*$") or line:match("^%s*___+%s*$")
        local is_div = line:match("^%s*:::+")
        local env_begin = line:match("^%s*\\begin%s*{([%a*]+)}")
        local is_env_begin = env_begin and (REGISTRY.DIV_ENVS[env_begin] or env_begin == "tcolorbox" or env_begin == "marginbox")
        local env_end = line:match("^%s*\\end%s*{([%a*]+)}")
        local is_env_end = env_end and (REGISTRY.DIV_ENVS[env_end] or env_end == "tcolorbox" or env_end == "marginbox")
        if is_hr or is_div or is_env_begin or is_env_end then
          if #out > 0 and out[#out]:match("%S") then
            out[#out + 1] = ""
          end
          out[#out + 1] = line
          local next_line = lines[i + 1]
          if next_line and next_line:match("%S") then
            out[#out + 1] = ""
          end
        else
          out[#out + 1] = line
        end
      end
    else
      local mark = fence_mark(line, fence)
      if mark then
        out[#out + 1] = line
        fence = nil
        local next_line = lines[i + 1]
        if next_line and next_line:match("%S") then
          out[#out + 1] = ""
        end
      else
        out[#out + 1] = line
      end
    end
  end
  return table.concat(out, "\n")
end

local function quote_unquoted_attr_values(rest)
  local parts, i, n = {}, 1, #rest
  while i <= n do
    i = rest:match("^%s*()", i)
    if i > n then break end
    local k, val_pos = rest:match("^([%a_][%w_%-]*)=()", i)
    if k then
      local q = rest:sub(val_pos, val_pos)
      if q == '"' or q == "'" then
        local j = val_pos + 1
        while j <= n do
          local c = rest:sub(j, j)
          if c == "\\" then j = j + 2
          elseif c == q then j = j + 1; break
          else j = j + 1 end
        end
        parts[#parts + 1] = rest:sub(i, j - 1)
        i = j
      else
        local next_k = rest:find("%s+[%a_][%w_%-]*=", val_pos)
        local val_end = next_k and (next_k - 1) or n
        local val = rest:sub(val_pos, val_end):match("^(.-)%s*$")
        if val:find("%s") then
          val = '"' .. val:gsub('"', '\\"') .. '"'
        end
        parts[#parts + 1] = k .. "=" .. val
        i = next_k or (n + 1)
      end
    else
      local tok, after = rest:match("^(%S+)()", i)
      parts[#parts + 1] = tok
      i = after
    end
  end
  return table.concat(parts, " ")
end

local function normalize_fence_attributes(text)
  local out, fence = {}, nil
  for line in each_line(text) do
    if not fence then
      local mark = fence_mark(line)
      if mark then
        local run, lang, rest = line:match("^(%s*[`~]+)%s*([%a_][%w_%+%-]*)%s+([^{%s].*)$")
        if run and lang and rest then
          line = run .. "{." .. lang .. " " .. quote_unquoted_attr_values(rest) .. "}"
        end
        fence = mark
      end
    else
      if fence_mark(line, fence) then fence = nil end
    end
    out[#out+1] = line
  end
  return table.concat(out, "\n")
end

-- Converts ```marginbox ... ``` and ```vbox ... ``` fences into Pandoc fenced Divs
-- (::: {.marginbox ...} and ::: {.vbox ...})
-- Resolves fences from the inside-out (from the center to the surface):
-- 1. Code blocks (language-tagged and bare ASCII/code snippets) form terminal leaves
--    at the center where parsing halts.
-- 2. Once the center code blocks are sealed, the parser ascends to the surface,
--    cleanly closing nested boxes in exact LIFO order.
local function pass_box_fences(text, line_map)
  local function normalize_box_attrs(a)
    if not a or not a:match("%S") then return "" end
    a = a:match("^%s*(.-)%s*$")
    if a:match("=") then return " " .. a end
    local q = a:match('^"([^"]+)"$') or a:match("^'([^']+)'$")
    if q then return string.format(' title="%s"', q) end
    local col, q2 = a:match('^(%a+)%s+"([^"]+)"$') or a:match("^(%a+)%s+'([^']+)'$")
    if col and q2 then return string.format(' color=%s title="%s"', col, q2) end
    return " " .. a
  end

  local lines = {}
  for line in each_line(text) do lines[#lines + 1] = line end
  local n = #lines

  -- 1. Scan all fence lines
  local fences = {}
  for i = 1, n do
    local line = lines[i]
    local indent, ticks, rest = line:match("^(%s*)([`~]+)%s*(.*)$")
    if ticks and #ticks >= 3 then
      local box_kind, attrs = nil, nil
      if rest:match("^marginbox%f[%A]") then
        box_kind = "marginbox"
        attrs = rest:match("^marginbox%s*(.*)$")
      elseif rest:match("^{%.marginbox") then
        box_kind = "marginbox"
        attrs = rest:match("^{%.marginbox%s*(.-)}%s*$")
      elseif rest:match("^vbox%f[%A]") then
        box_kind = "vbox"
        attrs = rest:match("^vbox%s*(.*)$")
      elseif rest:match("^{%.vbox") then
        box_kind = "vbox"
        attrs = rest:match("^{%.vbox%s*(.-)}%s*$")
      elseif rest:match("^tcolorbox%f[%A]") then
        box_kind = "vbox"
        attrs = rest:match("^tcolorbox%s*(.*)$")
      elseif rest:match("^{%.tcolorbox") then
        box_kind = "vbox"
        attrs = rest:match("^{%.tcolorbox%s*(.-)}%s*$")
      end

      local kind = "bare"
      if box_kind then
        kind = "box"
      elseif rest:match("%S") then
        kind = "lang"
      end

      fences[#fences + 1] = {
        line_idx = i,
        ticks = ticks,
        indent = indent,
        rest = rest,
        kind = kind,
        box_kind = box_kind,
        attrs = attrs,
      }
    end
  end

  -- 2. Identify and seal terminal code blocks at the center
  -- Per rendering-rules.md, code blocks (```text, ```python, ```yaml, etc.)
  -- are opaque terminal leaves at the very center where box parsing halts ("we won't go further").
  -- The 4-backtick rule is respected: a block of N backticks is closed only by >= N backticks.
  local is_code_open = {}
  local is_code_close = {}
  local is_box_closer = {}
  local is_box_opener = {}

  local i = 1
  local open_box_ticks = {}
  while i <= #fences do
    local f = fences[i]
    local top_box_ticks = open_box_ticks[#open_box_ticks] or 0
    local is_higher_bare_code = (f.kind == "bare" and #open_box_ticks > 0 and #f.ticks > top_box_ticks)
    if f.kind == "lang" or is_higher_bare_code then
      is_code_open[f.line_idx] = true
      local j = i + 1
      while j <= #fences do
        local f2 = fences[j]
        if f2.kind == "bare" and #f2.ticks >= #f.ticks then
          is_code_close[f2.line_idx] = true
          break
        end
        j = j + 1
      end
      i = j + 1
    else
      if f.kind == "box" then
        open_box_ticks[#open_box_ticks + 1] = #f.ticks
      elseif f.kind == "bare" and #open_box_ticks > 0 then
        open_box_ticks[#open_box_ticks] = nil
      end
      i = i + 1
    end
  end

  -- 2b. If excess bare fences remain beyond open box count, seal unadorned bare code blocks
  -- (e.g. ``` ... ``` ASCII diagrams inside a ```marginbox) before LIFO box pairing.
  local rem_fences = {}
  local rem_box_count, rem_bare_count = 0, 0
  for _, f in ipairs(fences) do
    if not is_code_open[f.line_idx] and not is_code_close[f.line_idx] then
      rem_fences[#rem_fences + 1] = f
      if f.kind == "box" then
        rem_box_count = rem_box_count + 1
      elseif f.kind == "bare" then
        rem_bare_count = rem_bare_count + 1
      end
    end
  end

  if rem_bare_count > rem_box_count then
    local extra_pairs = math.floor((rem_bare_count - rem_box_count) / 2)
    local candidates = {}
    for idx = 1, #rem_fences - 1 do
      local f1 = rem_fences[idx]
      local f2 = rem_fences[idx + 1]
      if f1.kind == "bare" and f2.kind == "bare" and #f2.ticks >= #f1.ticks and (f2.line_idx - f1.line_idx) >= 2 then
        local has_md_struct = false
        local blank_cnt = 0
        local nonblank_cnt = 0
        for ln = f1.line_idx + 1, f2.line_idx - 1 do
          local s = lines[ln] or ""
          if not s:match("%S") then
            blank_cnt = blank_cnt + 1
          else
            nonblank_cnt = nonblank_cnt + 1
            if s:match("^%s*#+%s") or s:match("^%s*%-%-%-+%s*$") or s:match("^%s*|.*|%s*$") then
              has_md_struct = true
            end
          end
        end
        if nonblank_cnt > 0 then
          local penalty = (has_md_struct and 100000 or 0) + blank_cnt * 100 + (f2.line_idx - f1.line_idx)
          candidates[#candidates + 1] = { idx1 = idx, idx2 = idx + 1, f1 = f1, f2 = f2, penalty = penalty }
        end
      end
    end
    table.sort(candidates, function(a, b)
      if a.penalty ~= b.penalty then return a.penalty < b.penalty end
      return a.f1.line_idx < b.f1.line_idx
    end)
    local used_rem = {}
    local sealed = 0
    for _, c in ipairs(candidates) do
      if sealed >= extra_pairs then break end
      if not used_rem[c.idx1] and not used_rem[c.idx2] then
        used_rem[c.idx1] = true
        used_rem[c.idx2] = true
        is_code_open[c.f1.line_idx] = true
        is_code_close[c.f2.line_idx] = true
        sealed = sealed + 1
      end
    end
  end

  -- 3. Ascend to the surface: pair remaining box openers and closers in exact LIFO order
  local active_boxes = {}
  for _, f in ipairs(fences) do
    if not is_code_open[f.line_idx] and not is_code_close[f.line_idx] then
      if f.kind == "box" then
        active_boxes[#active_boxes + 1] = f
        is_box_opener[f.line_idx] = f
      elseif f.kind == "bare" then
        if #active_boxes > 0 then
          active_boxes[#active_boxes] = nil
          is_box_closer[f.line_idx] = true
        end
      end
    end
  end

  -- 3b. Optional source-map export for VS Code Whiteboard HTML preview scroll sync.
  local source_map_path = os.getenv("MD2PDF_SOURCE_MAP_JSON")
  if source_map_path and source_map_path ~= "" and pandoc and pandoc.json and pandoc.json.encode then
    local function clean_anchor_label(raw)
      local s = tostring(raw or "")
      s = s:gsub("`([^`]*)`", "%1")
      s = s:gsub("\\%(.-\\%)", "")
      s = s:gsub("%$[^%$]+%$", "")
      s = s:gsub("[*_~]+", "")
      s = s:gsub("%s+", " "):match("^%s*(.-)%s*$") or ""
      return s:lower()
    end
    local anchors, boxes, bstack, code_spans = {}, {}, {}, {}
    local in_code = false
    local active_code = nil
    local active_latex = nil
    local last_orig0 = ((line_map and line_map[n]) or n) - 1
    for idx = 1, n do
      local line = lines[idx]
      local orig0 = ((line_map and line_map[idx]) or idx) - 1
      if is_code_open[idx] then
        in_code = true
        local lang = line:match("^%s*[`~]+%s*([%w_%-]+)")
        local lang_l = lang and lang:lower() or ""
        local show_true = line:lower():match("show%s*=%s*true")
        local run_false = line:lower():match("run%s*=%s*false")
        local is_latex = (lang_l == "latex" or lang_l == "tex" or lang_l == "latex_unv" or lang_l == "tex_unv")
        if is_latex and not run_false then
          active_code = nil
          active_latex = {
            startLine = orig0,
            endLine = last_orig0,
            boxIdx = #bstack > 0 and bstack[#bstack] or -1,
            isUnv = (lang_l == "latex_unv" or lang_l == "tex_unv"),
            bodyStartLine = nil,
          }
        elseif lang and not show_true then
          active_latex = nil
          active_code = { startLine = orig0, endLine = last_orig0 }
        else
          active_latex = nil
          active_code = nil
        end
      elseif is_code_close[idx] then
        in_code = false
        if active_code then
          active_code.endLine = orig0
          code_spans[#code_spans + 1] = active_code
          active_code = nil
        elseif active_latex then
          active_latex.endLine = orig0
          if active_latex.isUnv and not active_latex.bodyStartLine then
            code_spans[#code_spans + 1] = { startLine = active_latex.startLine, endLine = orig0 }
          else
            if active_latex.bodyStartLine and active_latex.bodyStartLine > active_latex.startLine then
              code_spans[#code_spans + 1] = { startLine = active_latex.startLine, endLine = active_latex.bodyStartLine - 1 }
            end
            local vis_start = active_latex.bodyStartLine or active_latex.startLine
            anchors[#anchors + 1] = {
              line = vis_start,
              endLine = orig0,
              kind = "latex",
              boxIdx = active_latex.boxIdx,
              text = "",
            }
          end
          active_latex = nil
        end
      elseif is_box_opener[idx] then
        local f = is_box_opener[idx]
        local box_idx = #boxes
        local parent_idx = #bstack > 0 and bstack[#bstack] or -1
        boxes[#boxes + 1] = { boxIdx = box_idx, startLine = orig0, endLine = last_orig0, parentIdx = parent_idx }
        bstack[#bstack + 1] = box_idx
        local t_attr = (f.attrs or ""):match('title%s*=%s*"([^"]+)"') or (f.attrs or ""):match("title%s*=%s*'([^']+)'") or (f.attrs or ""):match('"([^"]+)"')
        anchors[#anchors + 1] = { line = orig0, kind = "box", boxIdx = box_idx, text = clean_anchor_label(t_attr or "") }
      elseif is_box_closer[idx] then
        if #bstack > 0 then
          local popped = table.remove(bstack)
          if boxes[popped + 1] then boxes[popped + 1].endLine = orig0 end
        end
      elseif in_code then
        if active_latex and not active_latex.bodyStartLine and line:match("\\begin%s*{document}") then
          active_latex.bodyStartLine = orig0 + 1
        end
      else
        local h_text = line:match("^%s*#+%s+(.+)$")
        if h_text then
          h_text = h_text:gsub("%s*#+%s*$", "")
          local cur_box = #bstack > 0 and bstack[#bstack] or -1
          anchors[#anchors + 1] = { line = orig0, kind = "h", boxIdx = cur_box, text = clean_anchor_label(h_text) }
        end
      end
    end
    local fh = io.open(source_map_path, "wb")
    if fh then
      fh:write(pandoc.json.encode({ anchors = anchors, boxes = boxes, codeSpans = code_spans }))
      fh:close()
    end
  end

  -- 4. Emit the normalized text
  local out = {}
  for idx = 1, n do
    local line = lines[idx]
    if is_box_opener[idx] then
      local f = is_box_opener[idx]
      local attr_str = normalize_box_attrs(f.attrs)
      out[#out + 1] = f.indent .. "::: {." .. f.box_kind .. attr_str .. "}"
    elseif is_box_closer[idx] then
      local indent = line:match("^(%s*)") or ""
      out[#out + 1] = indent .. ":::"
    else
      out[#out + 1] = line
    end
  end

  return table.concat(out, "\n")
end

-- Unfenced Markdown content indented 4+ spaces (or a tab) is parsed by Pandoc
-- as an indented code block. Only fenced blocks are code in this workflow, so
-- strip whole indentation levels from such lines before the real parse.
-- Fenced code, box fences, and list continuations keep their indentation.
local function protect_unfenced_indent(text)
  local function is_list_line(s)
    return s:match("^%s*[%*%-%+]%s+") ~= nil
        or s:match("^%s*%d+[%.%]%)]%s+") ~= nil
        or s:match("^%s*%([%a%d]+%)%s+") ~= nil
        or s:match("^%s*[%a][%.)]%s+") ~= nil
  end
  local out, fence, box_depth, in_list, run_offset = {}, nil, 0, false, nil
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      run_offset = nil
      fence = fence_next(fence, mark)
      if not fence then in_list = false end
      out[#out + 1] = line
    elseif fence then
      out[#out + 1] = line
    elseif line:match("^%s*:::+%s*%b{}") then
      run_offset = nil
      box_depth = box_depth + 1
      in_list = false
      out[#out + 1] = line
    elseif line:match("^%s*:::+%s*$") then
      run_offset = nil
      if box_depth > 0 then box_depth = box_depth - 1 end
      in_list = false
      out[#out + 1] = line
    elseif box_depth > 0 then
      out[#out + 1] = line
    else
      local cur = line:gsub("^\t+", function(t) return string.rep("    ", #t) end)
      local leading = cur:match("^( +)")
      if leading and #leading >= 4 then
        if run_offset then
          local keep = #leading - run_offset
          if keep < 0 then keep = 0 end
          out[#out + 1] = string.rep(" ", keep) .. cur:sub(#leading + 1)
        elseif in_list then
          out[#out + 1] = line
        else
          run_offset = #leading
          local body = cur:sub(#leading + 1)
          in_list = is_list_line(body)
          out[#out + 1] = body
        end
      else
        run_offset = nil
        if is_list_line(cur) then in_list = true
        elseif not cur:match("^%s*$") then in_list = false end
        out[#out + 1] = line
      end
    end
  end
  return table.concat(out, "\n")
end

-- A fence delimiter is valid at any indentation in this workflow, but Pandoc
-- reads 4+ leading spaces as an indented code block. Strip leading whitespace
-- from fence lines only, before the box pass and the real parse; fence bodies
-- and every other line are left untouched.
local function unindent_fence_lines(text)
  local out, fence, div_depth = {}, nil, 0
  for line in each_line(text) do
    local mark = fence_mark(line, fence)
    if mark then
      fence = fence_next(fence, mark)
      out[#out + 1] = line:gsub("^%s+", "")
    elseif fence then
      out[#out + 1] = line
    elseif line:match("^%s*:::+%s*%b{}") then
      div_depth = div_depth + 1
      out[#out + 1] = line:gsub("^%s+", "")
    elseif line:match("^%s*:::+%s*$") then
      if div_depth > 0 then div_depth = div_depth - 1 end
      out[#out + 1] = line:gsub("^%s+", "")
    else
      out[#out + 1] = line
    end
  end
  return table.concat(out, "\n")
end

local function clean(text)
  text = text:gsub("^" .. U(0xFEFF), ""):gsub("\r\n?", "\n")
  local file_meta, line_map
  text, file_meta, line_map = extract_yaml_fences(text)
  text = unindent_fence_lines(text)
  text = pass_box_fences(text, line_map)
  text = space_fences(text)
  text = normalize_fence_attributes(text)
  for nm in text:gmatch("\\newtheorem%*?%s*{([^}]*)}") do
    nm = nm:match("^%s*(.-)%s*$")
    REGISTRY.DIV_ENVS[nm] = true
  end
  local fence, malformed = nil, 0
  for line in each_line(text) do
    if fence then
      if fence_mark(line, fence) then fence = nil end
    else
      local mark = fence_mark(line)
      if mark then
        fence = mark
      elseif line:match("^%s*```+.+```+%s*$") then
        malformed = malformed + 1
      end
    end
  end
  if fence then warn("unclosed code fence (opening fence uses " .. #fence .. " markers); remaining input is treated as code") end
  if malformed > 0 then warn(string.format("ignored %d malformed one-line code fence(s)", malformed)) end
  for _, pass in ipairs(TEXT_PASSES) do
    local masked, restore = mask_literals(text)
    text = restore(pass.apply(masked))
  end
  text = protect_unfenced_indent(text)
  return text, file_meta
end


-- ======================================================================
-- §6  STAGE B  --  AST PASSES  (pandoc AST -> pandoc AST)
-- ======================================================================

-- ----------------------------------------------------------------------
-- §6.1  Math
-- ----------------------------------------------------------------------
-- \mathbf{\Pi}, \mathrm{\Pi}, \mathit{\Pi} under xelatex ask the Bold/Regular/Italic TEXT font for
-- glyph U+0005 (blank + "Missing character" warning): capital Greek follows the font switch, but
-- those fonts have nothing in the old slots.  Inside such a group only the capital Greek command
-- itself is wrapped; the rest of the group is left exactly as written (nothing non-trivial ever
-- goes inside \boldsymbol, because bm breaks on e.g. \boldsymbol{E_+}):
--   \mathbf{..\Pi..} -> \boldsymbol{\Pi}  (bold)
--   \mathrm{..\Pi..} -> \mathnormal{\Pi}  (upright, same as a plain \Pi)
--   \mathit{..\Pi..} -> \mathnormal{\varPi} (italic)
local GREEK_WRAP = {
  bf = function(name) return "\\boldsymbol{\\" .. name .. "}" end,
  rm = function(name) return "\\mathnormal{\\" .. (name:gsub("^var", "")) .. "}" end,
  it = function(name) return "\\mathnormal{\\var" .. (name:gsub("^var", "")) .. "}" end,
}

local function wrap_greek(inner, kind)
  if kind ~= "bf" then
    local out, pos = {}, 1
    for p, name, e in inner:gmatch("()\\(%a+)()") do
      local base = name:gsub("^var", "")
      local before = inner:sub(math.max(1, p - 14), p - 1)
      if (REGISTRY.GREEK_CAPITALS[name] or REGISTRY.GREEK_CAPITALS[base])
         and not before:find("\\bo?l?d?s?y?m?b?o?l?%s*{%s*$")
         and not before:find("\\bm%s*{%s*$")
         and not before:find("\\mathnormal%s*{%s*$") then
        out[#out + 1] = inner:sub(pos, p - 1)
        out[#out + 1] = GREEK_WRAP[kind](name)
        pos = e
      end
    end
    out[#out + 1] = inner:sub(pos)
    return table.concat(out)
  end

  -- Inside \mathbf{...}, wrap Greek (capital + lowercase), unbolded math symbols/functions,
  -- and bare math operators/relations/delimiters in \boldsymbol{...} so every symbol renders bold
  -- in both XeLaTeX PDF and MathJax HTML without breaking layout primitives.
  local out = {}
  local pos, len = 1, #inner
  local prev_nonspace = ""

  local function last_nonspace_before(s, idx)
    local j = idx - 1
    while j >= 1 and s:sub(j, j):match("%s") do j = j - 1 end
    return j >= 1 and s:sub(j, j) or ""
  end

  while pos <= len do
    local ch = inner:sub(pos, pos)
    if ch == "\\" then
      local name_start, name_end, name = inner:find("^\\(%a+)", pos)
      if name_start then
        local base = name:gsub("^var", "")
        if REGISTRY.SKIP_BOLD_COMMANDS[name] then
          local open_pos = inner:find("^%s*{", name_end + 1)
          if open_pos then
            local close_pos = group_end(inner, open_pos)
            if close_pos then
              out[#out + 1] = inner:sub(pos, close_pos - 1)
              pos = close_pos
              prev_nonspace = "}"
            else
              out[#out + 1] = inner:sub(pos, name_end)
              pos = name_end + 1
              prev_nonspace = name:sub(-1)
            end
          else
            out[#out + 1] = inner:sub(pos, name_end)
            pos = name_end + 1
            prev_nonspace = name:sub(-1)
          end
        elseif REGISTRY.DELIMITER_PREFIXES[name] then
          -- Preserve sizing prefixes (\left(, \right), \big(, ...) and optional escaped/bare delimiter right after.
          local after = name_end + 1
          while after <= len and inner:sub(after, after):match("%s") do after = after + 1 end
          if after <= len then
            local dch = inner:sub(after, after)
            if dch == "\\" and after + 1 <= len then
              local _, cmd_end = inner:find("^\\[A-Za-z]+", after)
              after = cmd_end and (cmd_end + 1) or (after + 2)
            elseif dch:match("[%(%)%[%]|%.]") then
              after = after + 1
            end
          end
          out[#out + 1] = inner:sub(pos, after - 1)
          prev_nonspace = inner:sub(after - 1, after - 1)
          pos = after
        elseif REGISTRY.BOLD_MATH_OPERATORS[name] and prev_nonspace ~= "^" and prev_nonspace ~= "_" then
          out[#out + 1] = "\\mathop{\\mathbf{" .. name .. "}}\\nolimits"
          pos = name_end + 1
          prev_nonspace = name:sub(-1)
        elseif (REGISTRY.GREEK_CAPITALS[name] or REGISTRY.GREEK_CAPITALS[base]
                or REGISTRY.GREEK_LOWERS[name] or REGISTRY.BOLD_MATH_COMMANDS[name])
               and prev_nonspace ~= "^" and prev_nonspace ~= "_" then
          out[#out + 1] = "\\boldsymbol{\\" .. name .. "}"
          pos = name_end + 1
          prev_nonspace = "}"
        elseif name == "sqrt" then
          out[#out + 1] = "\\sqrt"
          local after = name_end + 1
          local ws_end, opt_start = inner:find("^%s*(%[)", after)
          if opt_start then
            local close_br = inner:find("%]", opt_start + 1)
            if close_br then
              out[#out + 1] = inner:sub(after, close_br)
              pos = close_br + 1
              prev_nonspace = "]"
            else
              pos = after
              prev_nonspace = "t"
            end
          else
            pos = after
            prev_nonspace = "t"
          end
        else
          out[#out + 1] = inner:sub(pos, name_end)
          pos = name_end + 1
          prev_nonspace = name:sub(-1)
        end
      else
        -- Escaped symbol like \{, \}, \|, \, , \;
        local esc = inner:sub(pos, math.min(len, pos + 1))
        out[#out + 1] = esc
        pos = pos + #esc
        prev_nonspace = esc:sub(-1)
      end
    elseif ch:match("^[%+%-=<>|%(%)%[%]]$") and prev_nonspace ~= "^" and prev_nonspace ~= "_" then
      -- Only wrap bare operators/delimiters when not immediately following a superscript/subscript token
      local pns = last_nonspace_before(inner, pos)
      if pns ~= "^" and pns ~= "_" then
        out[#out + 1] = "\\boldsymbol{" .. ch .. "}"
        prev_nonspace = "}"
      else
        out[#out + 1] = ch
        prev_nonspace = ch
      end
      pos = pos + 1
    else
      out[#out + 1] = ch
      if not ch:match("%s") then prev_nonspace = ch end
      pos = pos + 1
    end
  end
  return table.concat(out)
end

-- kind = font of the enclosing group (nil at top level); the innermost font group decides
local function convert(s, kind)
  local function seg(t) return kind and wrap_greek(t, kind) or t end
  local out, pos = {}, 1
  while true do
    local a, b, k = s:find("\\math(%a%a)%s*{", pos)
    if not a then break end
    local e = GREEK_WRAP[k] and group_end(s, b)
    out[#out + 1] = seg(s:sub(pos, a - 1))
    if e then
      out[#out + 1] = s:sub(a, b) .. convert(s:sub(b + 1, e - 2), k) .. "}"
      pos = e
    else                                            -- \mathcal, \mathbb, unbalanced ...: untouched
      out[#out + 1] = seg(s:sub(a, b))
      pos = b + 1
    end
  end
  out[#out + 1] = seg(s:sub(pos))
  return table.concat(out)
end

local GREEK_UPPER = {
  [0]="\\mathbf{A}", [1]="\\mathbf{B}", [2]="\\boldsymbol{\\Gamma}", [3]="\\boldsymbol{\\Delta}", [4]="\\mathbf{E}",
  [5]="\\mathbf{Z}", [6]="\\mathbf{H}", [7]="\\boldsymbol{\\Theta}", [8]="\\mathbf{I}", [9]="\\mathbf{K}",
  [10]="\\boldsymbol{\\Lambda}", [11]="\\mathbf{M}", [12]="\\mathbf{N}", [13]="\\boldsymbol{\\Xi}", [14]="\\mathbf{O}",
  [15]="\\boldsymbol{\\Pi}", [16]="\\mathbf{P}", [17]="\\boldsymbol{\\varTheta}", [18]="\\boldsymbol{\\Sigma}", [19]="\\mathbf{T}",
  [20]="\\boldsymbol{\\Upsilon}", [21]="\\boldsymbol{\\Phi}", [22]="\\mathbf{X}", [23]="\\boldsymbol{\\Psi}", [24]="\\boldsymbol{\\Omega}"
}
local GREEK_LOWER = {
  [0]="\\alpha", [1]="\\beta", [2]="\\gamma", [3]="\\delta", [4]="\\epsilon",
  [5]="\\zeta", [6]="\\eta", [7]="\\theta", [8]="\\iota", [9]="\\kappa",
  [10]="\\lambda", [11]="\\mu", [12]="\\nu", [13]="\\xi", [14]="o",
  [15]="\\pi", [16]="\\rho", [17]="\\varsigma", [18]="\\sigma", [19]="\\tau",
  [20]="\\upsilon", [21]="\\phi", [22]="\\chi", [23]="\\psi", [24]="\\omega",
  [25]="\\partial", [26]="\\varepsilon", [27]="\\vartheta",
  [28]="\\varkappa", [29]="\\varphi", [30]="\\varrho", [31]="\\varpi"
}

local function cleanup_boldsymbol(s)
  if not s:find("\\boldsymbol", 1, true) and not s:find("\\bm", 1, true) then return s end
  s = s:gsub("\\boldsymbol%s*\\boldsymbol", "\\boldsymbol")
  s = s:gsub("\\boldsymbol%s*\\bm", "\\bm")
  s = s:gsub("\\bm%s*\\boldsymbol", "\\bm")
  s = s:gsub("\\bm%s*\\bm", "\\bm")
  s = s:gsub("\\boldsymbol%s*(\\mathbf%b{})", "%1")
  s = s:gsub("\\boldsymbol%s*(\\bm%b{})", "%1")
  s = s:gsub("\\bm%s*(\\mathbf%b{})", "%1")
  s = s:gsub("\\boldsymbol%s*(\\[%a]+)", function(cmd)
    if cmd == "\\mathbf" or cmd == "\\bm" or cmd == "\\boldsymbol" then return cmd end
    return "\\boldsymbol{" .. cmd .. "}"
  end)
  s = s:gsub("\\boldsymbol%s*([^\n\r%s{%a\\])", "\\boldsymbol{%1}")
  return s
end

-- Algorithmic projection of Unicode Mathematical Alphanumerics (Plane 1, U+1D400..U+1D7FF)
-- into standard LaTeX math font commands (\mathbf, \mathit, \mathbb, \mathcal, \mathfrak).
local function normalize_math_unicode(s)
  if not s:find("[\240-\244]") then
    return cleanup_boldsymbol(s)
  end

  local chars = {}
  for ch in s:gmatch(utf8.charpattern) do
    local cp = utf8.codepoint(ch)
    local rep = nil

    -- Bold Latin Upper (0x1D400 - 0x1D419)
    if cp >= 0x1D400 and cp <= 0x1D419 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D400 + 65) .. "}"
    -- Bold Latin Lower (0x1D41A - 0x1D433)
    elseif cp >= 0x1D41A and cp <= 0x1D433 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D41A + 97) .. "}"
    -- Italic Latin Upper (0x1D434 - 0x1D44D)
    elseif cp >= 0x1D434 and cp <= 0x1D44D then
      rep = string.char(cp - 0x1D434 + 65)
    -- Italic Latin Lower (0x1D44E - 0x1D467)
    elseif cp >= 0x1D44E and cp <= 0x1D467 then
      rep = string.char(cp - 0x1D44E + 97)
    -- Bold Italic Latin Upper (0x1D468 - 0x1D481)
    elseif cp >= 0x1D468 and cp <= 0x1D481 then
      rep = "\\bm{" .. string.char(cp - 0x1D468 + 65) .. "}"
    -- Bold Italic Latin Lower (0x1D482 - 0x1D49B)
    elseif cp >= 0x1D482 and cp <= 0x1D49B then
      rep = "\\bm{" .. string.char(cp - 0x1D482 + 97) .. "}"
    -- Script Upper (0x1D49C - 0x1D4B5)
    elseif cp >= 0x1D49C and cp <= 0x1D4B5 then
      rep = "\\mathcal{" .. string.char(cp - 0x1D49C + 65) .. "}"
    -- Script Lower (0x1D4B6 - 0x1D4CF)
    elseif cp >= 0x1D4B6 and cp <= 0x1D4CF then
      rep = "\\mathcal{" .. string.char(cp - 0x1D4B6 + 97) .. "}"
    -- Bold Script Upper (0x1D4D0 - 0x1D4E9)
    elseif cp >= 0x1D4D0 and cp <= 0x1D4E9 then
      rep = "\\bm{\\mathcal{" .. string.char(cp - 0x1D4D0 + 65) .. "}}"
    -- Bold Script Lower (0x1D4EA - 0x1D503)
    elseif cp >= 0x1D4EA and cp <= 0x1D503 then
      rep = "\\bm{\\mathcal{" .. string.char(cp - 0x1D4EA + 97) .. "}}"
    -- Fraktur Upper (0x1D504 - 0x1D51D)
    elseif cp >= 0x1D504 and cp <= 0x1D51D then
      rep = "\\mathfrak{" .. string.char(cp - 0x1D504 + 65) .. "}"
    -- Fraktur Lower (0x1D51E - 0x1D537)
    elseif cp >= 0x1D51E and cp <= 0x1D537 then
      rep = "\\mathfrak{" .. string.char(cp - 0x1D51E + 97) .. "}"
    -- Blackboard Bold Upper (0x1D538 - 0x1D551)
    elseif cp >= 0x1D538 and cp <= 0x1D551 then
      rep = "\\mathbb{" .. string.char(cp - 0x1D538 + 65) .. "}"
    -- Blackboard Bold Lower (0x1D552 - 0x1D56B)
    elseif cp >= 0x1D552 and cp <= 0x1D56B then
      rep = "\\mathbb{" .. string.char(cp - 0x1D552 + 97) .. "}"
    -- Bold Fraktur Upper (0x1D56C - 0x1D585)
    elseif cp >= 0x1D56C and cp <= 0x1D585 then
      rep = "\\bm{\\mathfrak{" .. string.char(cp - 0x1D56C + 65) .. "}}"
    -- Bold Fraktur Lower (0x1D586 - 0x1D59F)
    elseif cp >= 0x1D586 and cp <= 0x1D59F then
      rep = "\\bm{\\mathfrak{" .. string.char(cp - 0x1D586 + 97) .. "}}"
    -- Sans-serif Upper (0x1D5A0 - 0x1D5B9)
    elseif cp >= 0x1D5A0 and cp <= 0x1D5B9 then
      rep = "\\mathsf{" .. string.char(cp - 0x1D5A0 + 65) .. "}"
    -- Sans-serif Lower (0x1D5BA - 0x1D5D3)
    elseif cp >= 0x1D5BA and cp <= 0x1D5D3 then
      rep = "\\mathsf{" .. string.char(cp - 0x1D5BA + 97) .. "}"
    -- Monospace Upper (0x1D670 - 0x1D689)
    elseif cp >= 0x1D670 and cp <= 0x1D689 then
      rep = "\\mathtt{" .. string.char(cp - 0x1D670 + 65) .. "}"
    -- Monospace Lower (0x1D68A - 0x1D6A3)
    elseif cp >= 0x1D68A and cp <= 0x1D6A3 then
      rep = "\\mathtt{" .. string.char(cp - 0x1D68A + 97) .. "}"
    -- Bold Greek Upper (0x1D6A8 - 0x1D6C0)
    elseif cp >= 0x1D6A8 and cp <= 0x1D6C0 then
      rep = GREEK_UPPER[cp - 0x1D6A8]
    -- Bold Greek Lower (0x1D6C2 - 0x1D6E1)
    elseif cp >= 0x1D6C2 and cp <= 0x1D6E1 then
      local g = GREEK_LOWER[cp - 0x1D6C2]
      if g then
        rep = "\\bm{" .. g .. "}"
      end
    -- Bold Digits (0x1D7CE - 0x1D7D7)
    elseif cp >= 0x1D7CE and cp <= 0x1D7D7 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D7CE + 48) .. "}"
    -- Double-struck Digits (0x1D7D8 - 0x1D7E1)
    elseif cp >= 0x1D7D8 and cp <= 0x1D7E1 then
      rep = "\\mathbb{" .. string.char(cp - 0x1D7D8 + 48) .. "}"
    -- Sans-serif Bold Upper (0x1D756 - 0x1D76F)
    elseif cp >= 0x1D756 and cp <= 0x1D76F then
      rep = "\\mathbf{\\mathsf{" .. string.char(cp - 0x1D756 + 65) .. "}}"
    -- Sans-serif Bold Lower (0x1D770 - 0x1D789)
    elseif cp >= 0x1D770 and cp <= 0x1D789 then
      rep = "\\mathbf{\\mathsf{" .. string.char(cp - 0x1D770 + 97) .. "}}"
    -- Monospace Digits (0x1D7F6 - 0x1D7FF)
    elseif cp >= 0x1D7F6 and cp <= 0x1D7FF then
      rep = "\\mathtt{" .. string.char(cp - 0x1D7F6 + 48) .. "}"
    end

    chars[#chars + 1] = rep or ch
  end

  return cleanup_boldsymbol(table.concat(chars))
end

local function bold_greek(s)
  if not s:find("\\math", 1, true) then return s end
  return convert(s, nil)
end

-- $$\begin{align}..\end{align}$$ would become \[\begin{align}..\] = LaTeX error.
-- Emit the environment itself instead (keeps numbering, \label and \eqref working).
-- Matches anywhere in display math to allow preceding/trailing text, spaces, or comments.
local function math_fix(el)
  local changed = false
  local text = normalize_math_unicode(el.text)
  if text ~= el.text then el = pandoc.Math(el.mathtype, text); changed = true end
  local fixed = bold_greek(el.text)
  if fixed ~= el.text then el = pandoc.Math(el.mathtype, fixed); changed = true end
  if el.mathtype ~= "DisplayMath" then return changed and el or nil end
  local env = el.text:match("\\begin%s*{(%a+)%*?}")
  if env and REGISTRY.MATH_ENVS[env] and el.text:match("\\end%s*{" .. env .. "%*?}") then
    return pandoc.RawInline("latex", "\n" .. el.text:gsub("^%s+", ""):gsub("%s+$", "") .. "\n")
  end
  return changed and el or nil
end

-- ----------------------------------------------------------------------
-- §6.2  Unicode super/subscripts
-- ----------------------------------------------------------------------

-- Unicode superscript LETTERS (pˢ  mⁿ  xʸ ...) are missing from Latin Modern, so XeLaTeX prints a
-- blank and "Missing character".  Each one becomes \textsuperscript{base letter}, which follows
-- the current font (bold in **..**, headings, ...).  Only ordinary text is touched: math, code
-- spans and code blocks are separate AST elements and are left alone.
local function script_of_char(cp)
  if not cp then return nil end
  if cp >= 0x0980 and cp <= 0x09FF then
    return "bengali"
  elseif cp >= 0x0900 and cp <= 0x097F then
    return "hindi"
  elseif (cp >= 0x4E00 and cp <= 0x9FFF) or (cp >= 0x3400 and cp <= 0x4DBF)
      or (cp >= 0x3000 and cp <= 0x303F) or (cp >= 0xFF00 and cp <= 0xFFEF) then
    return "chinese-simplified"
  end
  return nil
end

local function str_fix(el)
  local text = el.text
  local has_super = false
  local has_script = false
  for ch in text:gmatch(utf8.charpattern) do
    if SUPER_LETTERS[ch] then has_super = true end
    local cp = utf8.codepoint(ch)
    if script_of_char(cp) then has_script = true end
    if has_super and has_script then break end
  end
  local has_tex = text:find("\\", 1, true) ~= nil
  if not has_super and not has_tex and not has_script then return nil end

  local out, buf = {}, {}
  local function flush()
    if #buf > 0 then out[#out+1] = pandoc.Str(table.concat(buf)); buf = {} end
  end

  local pos = 1
  local hit = false
  while pos <= #text do
    if text:sub(pos, pos) == "\\" then
      local rest = text:sub(pos)
      local sub_arg = rest:match("^\\textsubscript(%b{})")
      local sup_arg = rest:match("^\\textsuperscript(%b{})")
      local ref_cmd, ref_opt, ref_arg = rest:match("^\\([%a@]*ref%*?)(%b[])(%b{})")
      if not ref_opt then
        ref_cmd, ref_arg = rest:match("^\\([%a@]*ref%*?)(%b{})")
        ref_opt = ""
      end
      local cite_cmd, cite_opt, cite_arg = rest:match("^\\([%a@]*cite%*?)(%b[])(%b{})")
      if not cite_cmd then
        cite_cmd, cite_arg = rest:match("^\\([%a@]*cite%*?)(%b{})")
        cite_opt = ""
      end
      local url_arg = rest:match("^\\url(%b{})")
      local href_opt, href_url, href_text = rest:match("^\\href(%b[])(%b{})(%b{})")
      if not href_opt then
        href_url, href_text = rest:match("^\\href(%b{})(%b{})")
        href_opt = ""
      end
      local fn_opt, fn_arg = rest:match("^\\footnote(%b[])(%b{})")
      if not fn_opt then
        fn_arg = rest:match("^\\footnote(%b{})")
        fn_opt = ""
      end
      local label_arg = rest:match("^\\label(%b{})")
      local is_nbsp = rest:match("^\\nobreakspace{}") or rest:match("^\\nobreakspace%f[%A]")
      local pb_cmd, pb_brace = rest:match("^\\(%a+)(%b{})")
      if pb_cmd and not ({ newpage = true, clearpage = true, pagebreak = true,
                           bigskip = true, medskip = true, smallskip = true })[pb_cmd] then
        pb_cmd, pb_brace = nil, nil
      end
      if not pb_cmd then
        pb_cmd = rest:match("^\\(newpage)%f[%A]")
              or rest:match("^\\(clearpage)%f[%A]")
              or rest:match("^\\(pagebreak)%f[%A]")
              or rest:match("^\\(bigskip)%f[%A]")
              or rest:match("^\\(medskip)%f[%A]")
              or rest:match("^\\(smallskip)%f[%A]")
              or rest:match("^\\(hfill)%f[%A]")
              or rest:match("^\\(noindent)%f[%A]")
        pb_brace = ""
      end
      local sp_cmd, sp_arg = rest:match("^\\([vh]space%*?)(%b{})")

      if sub_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\textsubscript" .. sub_arg)
        pos = pos + #("\\textsubscript" .. sub_arg)
        hit = true
      elseif sup_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\textsuperscript" .. sup_arg)
        pos = pos + #("\\textsuperscript" .. sup_arg)
        hit = true
      elseif is_nbsp then
        flush()
        local nb_len = text:match("^\\nobreakspace{}", pos) and #("\\nobreakspace{}") or #("\\nobreakspace")
        out[#out+1] = pandoc.RawInline("latex", "~")
        pos = pos + nb_len
        hit = true
      elseif ref_cmd and ref_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\" .. ref_cmd .. ref_opt .. ref_arg)
        pos = pos + 1 + #ref_cmd + #ref_opt + #ref_arg
        hit = true
      elseif cite_cmd and cite_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\" .. cite_cmd .. cite_opt .. cite_arg)
        pos = pos + 1 + #cite_cmd + #cite_opt + #cite_arg
        hit = true
      elseif url_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\url" .. url_arg)
        pos = pos + #("\\url" .. url_arg)
        hit = true
      elseif href_url and href_text then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\href" .. href_opt .. href_url .. href_text)
        pos = pos + #("\\href" .. href_opt .. href_url .. href_text)
        hit = true
      elseif fn_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\footnote" .. fn_opt .. fn_arg)
        pos = pos + #("\\footnote" .. fn_opt .. fn_arg)
        hit = true
      elseif label_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\label" .. label_arg)
        pos = pos + #("\\label" .. label_arg)
        hit = true
      elseif pb_cmd then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\" .. pb_cmd .. pb_brace)
        pos = pos + 1 + #pb_cmd + #pb_brace
        hit = true
      elseif sp_cmd and sp_arg then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\" .. sp_cmd .. sp_arg)
        pos = pos + 1 + #sp_cmd + #sp_arg
        hit = true
      else
        local ch = text:match(utf8.charpattern, pos) or text:sub(pos, pos)
        buf[#buf+1] = ch
        pos = pos + #ch
      end
    else
      local ch = text:match(utf8.charpattern, pos) or text:sub(pos, pos)
      local base = SUPER_LETTERS[ch]
      local cp = utf8.codepoint(ch)
      local sc = script_of_char(cp)
      if base then
        flush()
        out[#out+1] = pandoc.RawInline("latex", "\\textsuperscript{" .. base .. "}")
        State.super_fixes = State.super_fixes + 1
        hit = true
        pos = pos + #ch
      elseif sc then
        flush()
        local schars = { ch }
        local cur = pos + #ch
        while cur <= #text do
          local next_ch = text:match(utf8.charpattern, cur)
          if not next_ch then break end
          local next_cp = utf8.codepoint(next_ch)
          if next_cp and script_of_char(next_cp) == sc then
            schars[#schars+1] = next_ch
            cur = cur + #next_ch
          else
            break
          end
        end
        out[#out+1] = pandoc.RawInline("latex", "\\foreignlanguage{" .. sc .. "}{" .. table.concat(schars) .. "}")
        pos = cur
        hit = true
      else
        buf[#buf+1] = ch
        pos = pos + #ch
      end
    end
  end
  if not hit then return nil end
  flush()
  return out
end

-- ------------- Unicode super/subscripts INSIDE MATH ---------------------------------------
-- config/custom.tex defines ¹ ² ⁻ ₁ ... one by one as ^{..} / _{..}, so  $10⁻¹$  became
-- 10^{-}^{1}  ("Double superscript") and  $x₁₂$  became  x_{1}_{2}  ("Double subscript").
-- Here every unbroken run is merged into ONE group:  10⁻¹ -> 10^{-1},  x₁₂ -> x_{12},
-- and letters the math font lacks (mˢ, xⁿ, yᵗ, ₐ ₙ ...) work too.  Applied to parsed math
-- ($..$, \(..\), $$..$$) and to raw math environments (align, equation, ...).
-- A "{}" is put in front only when the same kind of script is already open (x^{2}²), so
-- \int_0¹ becomes \int_0^{1} with the limit attached to the integral.
-- Inside \text{..} / \mbox{..} the runs become \textsuperscript / \textsubscript instead.
local function to_scripts(s, textmode)
  local out, sup, sub, hit = {}, {}, {}, false
  local function flush()
    if #sup > 0 then
      local body = table.concat(sup); sup = {}; hit = true
      if textmode then
        out[#out+1] = "\\textsuperscript{" .. body .. "}"
      else
        local prev = table.concat(out)
        local lead = (prev:find("%^%b{}$") or prev:find("%^[^{}\\]$")) and "{}" or ""
        out[#out+1] = lead .. "^{" .. body .. "}"
      end
    end
    if #sub > 0 then
      local body = table.concat(sub); sub = {}; hit = true
      if textmode then
        out[#out+1] = "\\textsubscript{" .. body .. "}"
      else
        local prev = table.concat(out)
        local lead = (prev:find("_%b{}$") or prev:find("_[^{}\\]$")) and "{}" or ""
        out[#out+1] = lead .. "_{" .. body .. "}"
      end
    end
  end
  for ch in s:gmatch(utf8.charpattern) do
    if MATH_SUP[ch] then
      if #sub > 0 then flush() end
      sup[#sup+1] = MATH_SUP[ch]
    elseif MATH_SUB[ch] then
      if #sup > 0 then flush() end
      sub[#sub+1] = MATH_SUB[ch]
    else
      flush(); out[#out+1] = ch
    end
  end
  flush()
  return table.concat(out), hit
end

-- split off \text{..}-like groups, convert math parts and text parts differently
local function scripts_in_math(s)
  local res, last, pos, any = {}, 1, 1, false
  local function add(piece, textmode)
    local t, h = to_scripts(piece, textmode)
    res[#res+1] = t; any = any or h
  end
  while true do
    local a, b, name = s:find("\\(%a+)%s*{", pos)
    if not a then break end
    local e = REGISTRY.TEXT_COMMANDS[name] and group_end(s, b)
    if e then
      add(s:sub(last, a - 1), false)
      res[#res+1] = s:sub(a, b)
      add(s:sub(b + 1, e - 2), true)
      res[#res+1] = "}"
      last, pos = e, e
    else
      pos = b + 1
    end
  end
  add(s:sub(last), false)
  return table.concat(res), any
end

local function math_super(el)
  if el.t ~= "Math" and el.t ~= "RawInline" then return nil end
  local new, hit = scripts_in_math(el.text)
  if not hit then return nil end
  State.super_fixes = State.super_fixes + 1
  if el.t == "Math" then return pandoc.Math(el.mathtype, new) end
  return pandoc.RawInline(el.format, new)
end

-- \begin{align} ... \end{align} written directly (not inside $$) is a raw LaTeX block.
-- (pandoc usually reads it as a RawInline inside a paragraph; sometimes as a RawBlock.)
local function rawblock_super(el)
  if not el.format:match("^%a*tex$") then return nil end
  local changed = false
  local text = normalize_math_unicode(el.text)
  if text ~= el.text then changed = true end
  local env = text:match("^%s*\\begin%s*{(%a+)%*?}")
  if env and REGISTRY.MATH_ENVS[env] then
    local new, hit = scripts_in_math(text)
    if hit then
      text = new
      changed = true
      State.super_fixes = State.super_fixes + 1
    end
  end
  if changed then
    if el.t == "RawBlock" then return pandoc.RawBlock(el.format, text) end
    return pandoc.RawInline(el.format, text)
  end
  return nil
end

-- ----------------------------------------------------------------------
-- §6.3  Characters inside code
-- ----------------------------------------------------------------------
-- Code spans and code blocks must keep their text as it is, so nothing is rewritten there.
-- Instead the character is DEFINED in the preamble (\newunicodechar), which also works in the
-- monospace font.  Only the characters that really occur in code are defined.
local function note_code_super(el)
  for ch in el.text:gmatch(utf8.charpattern) do
    if SUPER_LETTERS[ch] and not REGISTRY.TEMPLATE_DEFINED_CHARS[ch] then State.code_super[ch] = true end
  end
  return nil
end

-- ----------------------------------------------------------------------
-- §6.4  Images, links, raw html
-- ----------------------------------------------------------------------
-- [OS-IND 5.1/5.2] Strip a file:// URL to a native-style path; nil if not a
-- file:// URL. Same helper as code-fence-runner.lua 4.3 (duplicated because
-- filters must stay self-contained): host parsed before any slash decision,
-- so file:/// keeps the POSIX root, file://localhost/C:/ becomes C:/, and
-- 2-/4-slash UNC survive as //host/path. Fixes image_fix dropping every
-- file:/// image on Linux and link_fix emitting \href{run:home/...}.
local function file_url_to_path(u)
  local host, path = u:match("^file://([^/]*)(.*)$")
  if not host then return nil end
  if host == "" or host:lower() == "localhost" then
    if path:match("^//[^/]") then return path end            -- 4-slash UNC: //server/share/...
    if path:match("^/%a:[/\\]") then return path:sub(2) end  -- /C:/... or /C:\... -> C:/... / C:\...
    if path:match("^%a:[/\\]") then return path end          -- file://C:\... (drive as first segment)
    return "/" .. path:gsub("^/+", "")                       -- POSIX root (file:/// -> /)
  end
  if host:match("^%a:$") then return host .. path end        -- file://C:/... (drive as host)
  return "//" .. host .. path                                -- UNC: //server/share/...
end

-- Drop images LaTeX cannot include, and say so (a missing file would be a LaTeX error).
local function image_fix(el)
  local src = el.src or ""
  local clean_src = src
  if clean_src:match("^file://") then
    local up = file_url_to_path(clean_src)
    if up then clean_src = up end
  end
  clean_src = clean_src:match("^([^?#]+)") or clean_src
  -- [OS-IND 5.4] Candidate order: literal -> %20-decoded -> backslash->slash ->
  -- both. Windows-authored notes use `images\fig.png` (and sometimes
  -- `images\my%20fig.png` -- hence the combined 4th candidate); on POSIX a
  -- literal backslash is a valid filename character, so the literal path wins
  -- whenever it exists. Supersedes the old %20-only fallback below.
  local decoded = clean_src:gsub("%%20", " ")
  local slashed = clean_src:gsub("\\", "/")
  for _, cand in ipairs({ clean_src, decoded, slashed, slashed:gsub("%%20", " ") }) do
    if file_exists(cand) then clean_src = cand; break end
  end
  local ext = clean_src:match("%.(%w+)$")
  local why
  if clean_src:match("^%a[%w+.%-]+:") and not clean_src:match("^%a:[/\\]") then   -- http: https: data: file: sandbox: blob: ... (not C:/ or C:\)
    why = "remote or sandbox image"
  elseif not (ext and REGISTRY.IMAGE_EXTENSIONS[ext:lower()]) then
    why = "unsupported type (png/jpg/pdf only)"
  elseif not file_exists(clean_src) then
    why = "file not found next to the input"
  end
  if why then
    warn("dropped image (" .. why .. "): " .. src)
    return {}
  end
  if clean_src ~= src then
    el.src = clean_src
    -- [OS-IND 5.1] pandoc 3.11 semantics (probe-verified during patching):
    -- element mutations only stick when the element is RETURNED. The old
    -- `el.src = clean_src; return nil` was dead code -- this is what makes
    -- the file:/// and backslash rewrites above actually reach the LaTeX
    -- writer (otherwise includegraphics gets the raw URL and XeLaTeX dies).
    return el
  end
  return nil
end

-- A Figure whose image was dropped would be empty: drop the Figure too.
local function figure_fix(el)
  local has = false
  el:walk({ Image = function() has = true end })
  if not has then return {} end
  return nil
end

local function raw_html_fix(el)
  if el.format:match("^html") then
    if el.text:match("^<br%s*/?>$") then return pandoc.LineBreak() end
    return {}
  end
  return nil
end

local function link_fix(el)
  if not CONFIG.keep_links then return el.content end
  local target = el.target or ""
  if target:match("^https?://") or target:match("^ftp://") or target:match("^mailto:") or target:match("^#") then
    return nil
  end

  local is_file_proto = target:match("^file:") ~= nil
  -- [OS-IND 5.2] file:// URL -> native path (drive-aware; localhost + UNC
  -- safe -- same helper as 4.3/5.1). Replaces the old pair of gsubs that ate
  -- the POSIX root slash and mishandled file://localhost/C:/.
  local clean = target
  if clean:match("^file://") then
    local up = file_url_to_path(clean)
    if up then clean = up end
  end
  -- [OS-IND 5.5] The \->/ rewrite stays unconditional ON PURPOSE: a
  -- Windows-authored `docs\a.pdf` target should work when the note is
  -- compiled on Linux (trade-off documented in report 5.5; image_fix uses the
  -- safer literal-first candidate sequence instead -- see 5.4).
  clean = clean:gsub("\\", "/")
  clean = clean:gsub("%%(%x%x)", function(hex)
    return string.char(tonumber(hex, 16))
  end)

  local is_drive = clean:match("^%a:[/\\]") ~= nil
  local is_local = is_file_proto or is_drive or file_exists(clean)

  if is_local then
    local inlines = { pandoc.RawInline("latex", "\\href{run:" .. clean .. "}{") }
    for _, c in ipairs(el.content) do
      inlines[#inlines + 1] = c
    end
    inlines[#inlines + 1] = pandoc.RawInline("latex", "}")
    return inlines
  end
  return nil
end

-- ----------------------------------------------------------------------
-- §6.5  Tables and environment Divs
-- ----------------------------------------------------------------------
-- Math that must not be wrapped in a bold font command.
-- \textbf{\(\begin{cases}..\end{cases}\)} crashes LaTeX INSIDE TABLE CELLS with
-- "Forbidden control sequence ... \check@nocorr@" (matrices, aligned, cases ... all do).
-- \mathbf{} over accented symbols (\bar, \vec, \tilde, ...) crashes XeTeX with
-- "Internal error: bad native font flag in map_char_to_glyph" (xdvipdfmx).
-- Formatting wrappers are dropped from such math while adjacent text stays bold.
local UNBOLDABLE_MATH = word_set([[
  bar vec hat tilde dot ddot dddot acute grave check breve overline underline widehat widetilde overrightarrow mathring
]])
local function bad_math(t)
  if t:find("\\begin%s*{") ~= nil or t:find("\\\\") ~= nil
     or t:find("^&") ~= nil or t:find("[^\\]&") ~= nil then     -- alignment &, not \&
    return true
  end
  for cmd in t:gmatch("\\([%a]+)") do
    if UNBOLDABLE_MATH[cmd] then
      return true
    end
  end
  return false
end

local function inline_with_content(inline, content)
  if inline.t == "Emph" then return pandoc.Emph(content) end
  if inline.t == "Underline" then return pandoc.Underline(content) end
  if inline.t == "Strong" then return pandoc.Strong(content) end
  if inline.t == "Strikeout" then return pandoc.Strikeout(content) end
  if inline.t == "Superscript" then return pandoc.Superscript(content) end
  if inline.t == "Subscript" then return pandoc.Subscript(content) end
  if inline.t == "SmallCaps" then return pandoc.SmallCaps(content) end
  if inline.t == "Quoted" then return pandoc.Quoted(inline.quotetype, content) end
  if inline.t == "Cite" then return pandoc.Cite(inline.citations, content) end
  if inline.t == "Link" then return pandoc.Link(content, inline.target, inline.title, inline.attr) end
  if inline.t == "Image" then return pandoc.Image(content, inline.src, inline.title, inline.attr) end
  if inline.t == "Span" then return pandoc.Span(content, inline.attr) end
  error("cannot preserve formatting for inline element " .. tostring(inline.t))
end

local function split_bad_math(inline)
  if inline.t == "Math" and bad_math(inline.text) then
    return { { bold = false, inline = inline } }
  end
  if inline.t == "Note" then
    local deep = false
    inline:walk({ Math = function(math) if bad_math(math.text) then deep = true end end })
    return { { bold = not deep, inline = inline } }
  end
  if not inline.content then return { { bold = true, inline = inline } } end

  local groups = {}
  for _, child in ipairs(inline.content) do
    for _, piece in ipairs(split_bad_math(child)) do
      local group = groups[#groups]
      if group and group.bold == piece.bold then
        group.content[#group.content + 1] = piece.inline
      else
        groups[#groups + 1] = { bold = piece.bold, content = { piece.inline } }
      end
    end
  end
  if #groups == 1 and groups[1].bold then
    return { { bold = true, inline = inline } }
  end
  local result = {}
  for _, group in ipairs(groups) do
    if group.bold then
      result[#result + 1] = {
        bold = true,
        inline = inline_with_content(inline, group.content),
      }
    else
      for _, child in ipairs(group.content) do
        result[#result + 1] = { bold = false, inline = child }
      end
    end
  end
  return result
end

local function strong_fix(el)
  local out, run, changed = {}, {}, false
  local function flush()
    if #run > 0 then out[#out + 1] = pandoc.Strong(run); run = {} end
  end
  for _, inline in ipairs(el.content) do
    for _, piece in ipairs(split_bad_math(inline)) do
      if piece.bold then
        run[#run + 1] = piece.inline
      else
        flush()
        out[#out + 1] = piece.inline
        changed = true
      end
    end
  end
  if changed then flush(); return out end
  return nil
end

local function table_fix(t)
  local cap = t.caption                                -- never touch the caption
  t = t:walk({ Strong = strong_fix })
  t.caption = cap
  return t
end

local BOX_CLASSES = word_set("tcolorbox vbox marginbox box callout note warning tip important danger info")
if not pcall(math.randomseed) then
  math.randomseed(os.time() + math.floor((os.clock() or 0) * 1000000))
end

local tree_counter = 0

-- Converts HSL (H in [0, 1), S in [0, 1], L in [0, 1]) to a 6-digit uppercase Hex RGB string
local function hsl_to_hex(h, s, l)
  local function hue2rgb(p, q, t)
    if t < 0 then t = t + 1 end
    if t > 1 then t = t - 1 end
    if t < 1/6 then return p + (q - p) * 6 * t end
    if t < 1/2 then return q end
    if t < 2/3 then return p + (q - p) * (2/3 - t) * 6 end
    return p
  end
  local q = l < 0.5 and l * (1 + s) or l + s - l * s
  local p = 2 * l - q
  local r = hue2rgb(p, q, h + 1/3)
  local g = hue2rgb(p, q, h)
  local b = hue2rgb(p, q, h - 1/3)
  return string.format("%02X%02X%02X", math.floor(r * 255 + 0.5), math.floor(g * 255 + 0.5), math.floor(b * 255 + 0.5))
end

local function is_box_div(el)
  if el.tag ~= "Div" then return false end
  if el.attributes["lenv"] == "tcolorbox" or el.attributes["lenv"] == "marginbox" then return true end
  for cls in pairs(BOX_CLASSES) do
    if el.classes:includes(cls) then return true end
  end
  return false
end

-- Generational box color assignment via dynamic random color code generation:
-- 1. Members of the same generation (depth) in a box tree share the exact same color.
-- 2. Strict tree-wide ancestor divergence: when generating a color for a generation,
--    it checks if any parent or grandfather contains the same or similar seed/hue;
--    if it does, it regenerates until a distinct color is produced.
local function assign_box_colors(blocks, tree_state, depth)
  if not blocks then return end
  for _, b in ipairs(blocks) do
    if is_box_div(b) then
      local current_tree = tree_state
      local current_depth = depth or 1
      if not current_tree then
        tree_counter = tree_counter + 1
        current_tree = {
          id = tree_counter,
          gen_colors = {},
          gen_hexes = {},
          ancestor_hues = {},
        }
        current_depth = 1
      end

      local col = b.attributes["color"]
      if not col or col == "" then
        for _, cls in ipairs(b.classes) do
          if cls == "note" or cls == "info" or cls == "blue" then col = "blue"; break
          elseif cls == "warning" or cls == "amber" or cls == "orange" then col = "amber"; break
          elseif cls == "tip" or cls == "success" or cls == "green" then col = "green"; break
          elseif cls == "danger" or cls == "important" or cls == "red" then col = "red"; break
          elseif cls == "purple" or cls == "deep" then col = "purple"; break
          elseif cls == "gray" or cls == "neutral" then col = "gray"; break
          end
        end
      end

      if current_tree.gen_colors[current_depth] then
        col = current_tree.gen_colors[current_depth]
        b.attributes["color"] = col
        b.attributes["hex"] = current_tree.gen_hexes[current_depth]
      elseif col and col ~= "" then
        current_tree.gen_colors[current_depth] = col
        b.attributes["color"] = col
      else
        -- Algorithmic random color generation with ancestor collision check:
        -- Minimum angular distance on the color wheel between child and any ancestor
        local min_dist = math.max(25, math.floor(360 / math.max(current_depth + 1, 6)))
        local chosen_hue = nil
        for attempt = 1, 200 do
          local candidate_hue = math.random(0, 359)
          local collision = false
          for anc_d = 1, current_depth - 1 do
            local anc_hue = current_tree.ancestor_hues[anc_d]
            if anc_hue then
              local diff = math.abs(candidate_hue - anc_hue)
              local circ = math.min(diff, 360 - diff)
              if circ < min_dist then
                collision = true
                break
              end
            end
          end
          if not collision then
            chosen_hue = candidate_hue
            break
          end
        end

        if not chosen_hue then
          local parent_hue = current_tree.ancestor_hues[current_depth - 1] or 0
          chosen_hue = math.floor((parent_hue + 137.5) % 360)
        end

        current_tree.ancestor_hues[current_depth] = chosen_hue
        local hex = hsl_to_hex(chosen_hue / 360, 0.72, 0.36)
        local col_name = string.format("genboxT%dD%d", current_tree.id, current_depth)

        State.hoisted[#State.hoisted + 1] = string.format("\\definecolor{%s}{HTML}{%s}", col_name, hex)
        current_tree.gen_colors[current_depth] = col_name
        current_tree.gen_hexes[current_depth] = hex
        b.attributes["color"] = col_name
        b.attributes["hex"] = hex
      end

      local child_tree = {
        id = current_tree.id,
        gen_colors = current_tree.gen_colors,
        gen_hexes = current_tree.gen_hexes,
        ancestor_hues = {},
      }
      for d = 1, current_depth do
        child_tree.ancestor_hues[d] = current_tree.ancestor_hues[d]
      end
      assign_box_colors(b.content, child_tree, current_depth + 1)
    elseif b.content then
      assign_box_colors(b.content, tree_state, depth)
    end
  end
end

-- Inverse of envs_to_divs: turn the marker Div back into \begin{env}[opt]{title} .. \end{env}.
-- Also supports Markdown fenced divs ::: {.marginbox ...}, ::: {.vbox ...}, ::: {.box ...}, etc.
local function div_fix(el)
  if el.classes:includes("pagebreak") then
    return { pandoc.HorizontalRule() }
  end
  local env = el.attributes["lenv"]
  local opt = ""
  local title_arg = ""
  local box_color = el.attributes["color"]
  if env then
    opt = State.env_opts[tonumber(el.attributes["lopt"] or "")] or ""
    if env == "marginbox" then
      local t = el.attributes["ltitle"] or ""
      if t ~= "" then
        title_arg = "{" .. t .. "}"
      end
    end
  elseif el.classes:includes("vbox") or el.classes:includes("tcolorbox") then
    env = "tcolorbox"
    local opts = {}
    if el.attributes["title"] then
      opts[#opts + 1] = "title={" .. el.attributes["title"] .. "}"
    end
    local color = el.attributes["color"] or el.classes[2]
    if not color then
      for _, cls in ipairs(el.classes) do
        if cls == "note" or cls == "info" or cls == "blue" then color = "blue"; break
        elseif cls == "warning" or cls == "amber" or cls == "orange" then color = "amber"; break
        elseif cls == "tip" or cls == "success" or cls == "green" then color = "green"; break
        elseif cls == "danger" or cls == "important" or cls == "red" then color = "red"; break
        elseif cls == "purple" or cls == "deep" then color = "purple"; break
        elseif cls == "gray" or cls == "neutral" then color = "gray"; break
        end
      end
    end
    if color then
      if color == "blue" or color == "info" or color == "note" then
        opts[#opts + 1] = "colback=blue!5!white,colframe=blue!75!black"
      elseif color == "red" or color == "danger" or color == "important" then
        opts[#opts + 1] = "colback=red!5!white,colframe=red!75!black"
      elseif color == "green" or color == "success" or color == "tip" then
        opts[#opts + 1] = "colback=green!5!white,colframe=green!60!black"
      elseif color == "amber" or color == "warning" or color == "orange" then
        opts[#opts + 1] = "colback=orange!10!white,colframe=orange!80!black"
      elseif color == "purple" or color == "deep" then
        opts[#opts + 1] = "colback=purple!5!white,colframe=purple!75!black"
      elseif color == "gray" or color == "neutral" then
        opts[#opts + 1] = "colback=gray!5!white,colframe=gray!60!black"
      elseif color == "teal" then
        opts[#opts + 1] = "colback=teal!5!white,colframe=teal!75!black"
      elseif color == "magenta" then
        opts[#opts + 1] = "colback=magenta!5!white,colframe=magenta!75!black"
      elseif color == "olive" then
        opts[#opts + 1] = "colback=olive!5!white,colframe=olive!75!black"
      elseif color == "cyan" then
        opts[#opts + 1] = "colback=cyan!5!white,colframe=cyan!75!black"
      elseif color == "violet" then
        opts[#opts + 1] = "colback=violet!5!white,colframe=violet!75!black"
      else
        opts[#opts + 1] = "colback=" .. color .. "!5!white,colframe=" .. color .. "!75!black"
      end
    end
    if el.attributes["colback"] then
      opts[#opts + 1] = "colback=" .. el.attributes["colback"]
    elseif el.attributes["bg"] then
      opts[#opts + 1] = "colback=" .. el.attributes["bg"]
    end
    if el.attributes["colframe"] then
      opts[#opts + 1] = "colframe=" .. el.attributes["colframe"]
    end
    if el.attributes["options"] then
      opts[#opts + 1] = el.attributes["options"]
    end
    if #opts > 0 then
      opt = "[" .. table.concat(opts, ",") .. "]"
    end
  elseif el.classes:includes("marginbox") or el.classes:includes("box") or el.classes:includes("callout")
      or el.classes:includes("note") or el.classes:includes("warning") or el.classes:includes("tip")
      or el.classes:includes("important") or el.classes:includes("danger") or el.classes:includes("info") then
    env = "marginbox"
    local opts = {}
    if el.attributes["title"] then
      title_arg = "{" .. el.attributes["title"] .. "}"
    end
    local color = el.attributes["color"] or el.classes[2]
    if not color then
      for _, cls in ipairs(el.classes) do
        if cls == "note" or cls == "info" or cls == "blue" then color = "blue"; break
        elseif cls == "warning" or cls == "amber" or cls == "orange" then color = "amber"; break
        elseif cls == "tip" or cls == "success" or cls == "green" then color = "green"; break
        elseif cls == "danger" or cls == "important" or cls == "red" then color = "red"; break
        elseif cls == "purple" or cls == "deep" then color = "purple"; break
        elseif cls == "gray" or cls == "neutral" then color = "gray"; break
        end
      end
    end
    if color then
      if color == "blue" or color == "info" or color == "note" then
        opts[#opts + 1] = "color=NavyBlue"
      elseif color == "red" or color == "danger" or color == "important" then
        opts[#opts + 1] = "color=RubineRed"
      elseif color == "green" or color == "success" or color == "tip" then
        opts[#opts + 1] = "color=ForestGreen"
      elseif color == "amber" or color == "warning" or color == "orange" then
        opts[#opts + 1] = "color=BurntOrange"
      elseif color == "purple" or color == "deep" then
        opts[#opts + 1] = "color=RoyalPurple"
      elseif color == "gray" or color == "neutral" then
        opts[#opts + 1] = "color=Gray"
      elseif color == "teal" then
        opts[#opts + 1] = "color=TealBlue"
      elseif color == "magenta" then
        opts[#opts + 1] = "color=Magenta"
      elseif color == "olive" then
        opts[#opts + 1] = "color=OliveGreen"
      elseif color == "cyan" then
        opts[#opts + 1] = "color=ProcessBlue"
      elseif color == "violet" then
        opts[#opts + 1] = "color=Violet"
      else
        opts[#opts + 1] = "color=" .. color
      end
    end
    if el.attributes["bg"] then
      opts[#opts + 1] = "bg=" .. el.attributes["bg"]
    end
    if el.attributes["radius"] then
      opts[#opts + 1] = "radius=" .. el.attributes["radius"]
    end
    if el.attributes["bar"] then
      opts[#opts + 1] = "bar=" .. el.attributes["bar"]
    end
    if el.attributes["shadow"] then
      opts[#opts + 1] = "shadow=" .. el.attributes["shadow"]
    end
    if el.attributes["options"] then
      opts[#opts + 1] = el.attributes["options"]
    end
    if #opts > 0 then
      opt = "[" .. table.concat(opts, ",") .. "]"
    end
  elseif el.classes:includes("htmlsvg") or el.classes:includes("svg") then
    env = "htmlsvg"
  else
    return nil
  end
  local safe_opt = (opt or ""):gsub("([^\\])&", "%1\\&"):gsub("^&", "\\&")
  local begin_str = "\\begin{" .. env .. "}" .. safe_opt
  if env == "marginbox" then
    if title_arg ~= "" then
      begin_str = begin_str .. title_arg
    else
      begin_str = begin_str .. "{}"
    end
  end
  local box_hex = el.attributes["hex"]
  if box_hex and box_hex ~= "" then
    begin_str = begin_str .. "\\hypertarget{boxcol:" .. box_hex .. "}{}"
  elseif box_color and box_color ~= "" then
    begin_str = begin_str .. "\\hypertarget{boxcol:" .. box_color .. "}{}"
  end
  local out = { pandoc.RawBlock("latex", begin_str) }
  for _, b in ipairs(el.content) do out[#out + 1] = b end
  out[#out + 1] = pandoc.RawBlock("latex", "\\end{" .. env .. "}")
  return out
end

-- ----------------------------------------------------------------------
-- §6.6  AST pipeline.  Each row is one `doc:walk(filter)`; ORDER MATTERS.
-- ----------------------------------------------------------------------
-- Math handler: repair bold Greek / math environments first, then Unicode scripts on the result.
local function math_pipeline(el)
  if el.mathtype == "DisplayMath" and is_escaped_prose_brackets(el.text) then
    -- Cleanable inputs are reparsed here, so rescue must run in this AST walk.
    return pandoc.Str("[" .. el.text .. "]")
  end
  local r = math_fix(el)
  return math_super(r or el) or r
end

local function bold_inline_math_in_strong(el)
  local changed = false
  local out = {}
  for _, inline in ipairs(el.content) do
    if inline.t == "Math" and inline.mathtype == "InlineMath" and not bad_math(inline.text) then
      local t = inline.text:match("^%s*(.-)%s*$")
      if t ~= "" and not t:match("^\\mathbf%s*%b{}$") and not t:match("^\\boldsymbol%s*%b{}$") and not t:match("^\\bm%s*%b{}$") then
        out[#out + 1] = pandoc.Math("InlineMath", "\\mathbf{" .. t .. "}")
        changed = true
      else
        out[#out + 1] = inline
      end
    elseif inline.content then
      local sub = inline:walk({
        Math = function(m)
          if m.mathtype == "InlineMath" and not bad_math(m.text) then
            local t = m.text:match("^%s*(.-)%s*$")
            if t ~= "" and not t:match("^\\mathbf%s*%b{}$") and not t:match("^\\boldsymbol%s*%b{}$") and not t:match("^\\bm%s*%b{}$") then
              changed = true
              return pandoc.Math("InlineMath", "\\mathbf{" .. t .. "}")
            end
          end
          return nil
        end
      })
      out[#out + 1] = sub
    else
      out[#out + 1] = inline
    end
  end
  if changed then return pandoc.Strong(out) end
  return nil
end

local AST_PASSES = {
  { name = "tables",  filter = { Table = table_fix } },
  { name = "strong_math", filter = { Strong = bold_inline_math_in_strong } },
  { name = "inlines", filter = {
      Math      = math_pipeline,
      Image     = image_fix,
      Link      = link_fix,
      RawInline = function(el) return raw_html_fix(el) or rawblock_super(el) end,
      Str       = str_fix,
      Code      = note_code_super,
      CodeBlock = note_code_super,
  } },
  { name = "blocks",  filter = {
      Figure    = figure_fix,
      RawBlock  = function(el) return raw_html_fix(el) or rawblock_super(el) end,
      Div       = div_fix,
  } },
}


-- ======================================================================
-- §7  STAGE C  --  FINALIZE  (metadata, header-includes, summary warnings)
-- ======================================================================

-- Define, in the preamble, the superscript letters that occur inside code.
local function define_code_superscripts()
  local chars = {}
  for ch in pairs(State.code_super) do chars[#chars+1] = ch end
  if #chars == 0 then return end
  table.sort(chars)
  State.hoisted[#State.hoisted+1] = "\\usepackage{newunicodechar}"
  for _, ch in ipairs(chars) do
    State.hoisted[#State.hoisted+1] = "\\newunicodechar{" .. ch .. "}{\\textsuperscript{" .. SUPER_LETTERS[ch] .. "}}"
  end
  warn(string.format("defined %d superscript letter(s) for code text in the preamble", #chars))
end

local function report_super_fixes()
  if State.super_fixes > 0 then
    warn(string.format("converted %d text/formula piece(s) with Unicode super/subscripts (U+02E2, x\xC2\xB2, x\xE2\x82\x81 ...)", State.super_fixes))
  end
end

local function report_scrub_counts()
  if State.citation_strips > 0 then
    warn(string.format("removed %d citation-marker character(s)", State.citation_strips))
  end
  if State.emoji_strips > 0 then
    warn(string.format("removed %d unsupported emoji character(s); check/cross/warning symbols were preserved", State.emoji_strips))
  end
end

-- title / author / date taken from a pasted preamble (never overrides real metadata)
local function apply_extra_meta(doc)
  for k, v in pairs(State.extra_meta) do
    if doc.meta[k] == nil then doc.meta[k] = pandoc.MetaInlines({ pandoc.RawInline("latex", v) }) end
  end
end

local function parse_dimension_in_inches(val)
  if not val then return nil end
  local str = pandoc.utils.stringify(val)
  local num, unit = str:match("^%s*([%d%.]+)%s*([%a]*)%s*$")
  num = tonumber(num)
  if not num then return nil end
  unit = (unit or ""):lower()
  if unit == "in" or unit == "inch" or unit == "inches" or unit == "" then
    return num
  elseif unit == "cm" then
    return num / 2.54
  elseif unit == "mm" then
    return num / 25.4
  elseif unit == "pt" then
    return num / 72.27
  end
  return nil
end

local function calculate_whiteboard_width(doc)
  local floor_width = 11.0 -- minimum floor (little less than presentation's 13.33in)
  local user_width = parse_dimension_in_inches(doc.meta["whiteboard-width"] or doc.meta["page-width"])
  local max_needed = floor_width
  if user_width and user_width > max_needed then
    max_needed = user_width
  end

  local max_cols = 0
  local max_depth = 0
  local table_expanded = false
  local box_expanded = false
  local content_expanded = false

  local function scan_blocks(blocks, depth)
    if not blocks then return end
    for _, b in ipairs(blocks) do
      if b.tag == "RawBlock" and b.format == "latex" then
        if b.text:match("\\begin%s*{tcolorbox") or b.text:match("\\begin%s*{marginbox") or b.text:match("\\begin%s*{quote") then
          local current_depth = depth + 1
          if current_depth > max_depth then max_depth = current_depth end
          local box_needed = floor_width + math.max(0, current_depth - 1) * 1.5
          if box_needed > max_needed then
            max_needed = box_needed
            box_expanded = true
          end
          depth = current_depth
        elseif b.text:match("\\end%s*{tcolorbox") or b.text:match("\\end%s*{marginbox") or b.text:match("\\end%s*{quote") then
          depth = math.max(0, depth - 1)
        end
      elseif is_box_div(b) then
        local current_depth = depth + 1
        if current_depth > max_depth then max_depth = current_depth end
        local box_needed = floor_width + math.max(0, current_depth - 1) * 1.5
        if box_needed > max_needed then
          max_needed = box_needed
          box_expanded = true
        end
        scan_blocks(b.content, current_depth)
      elseif b.tag == "Div" then
        scan_blocks(b.content, depth)
      elseif b.tag == "BlockQuote" then
        local current_depth = depth + 1
        if current_depth > max_depth then max_depth = current_depth end
        scan_blocks(b.content, current_depth)
      elseif b.tag == "CodeBlock" then
        local max_line_len = 0
        for line in b.text:gmatch("[^\r\n]+") do
          if #line > max_line_len then max_line_len = #line end
        end
        if max_line_len > 70 then
          local code_needed = 1.0 + (depth * 0.60) + (max_line_len * 0.11)
          if code_needed > max_needed then
            max_needed = code_needed
            content_expanded = true
          end
        end
      elseif b.tag == "Table" then
        local num_cols = #(b.colspecs or {})
        if num_cols == 0 and b.head and b.head.rows and #b.head.rows > 0 then
          num_cols = #(b.head.rows[1].cells or {})
        end
        if num_cols > 0 then
          local col_max_len = {}
          for c = 1, num_cols do col_max_len[c] = 0 end

          local function inspect_row(row)
            if not row or not row.cells then return end
            for c, cell in ipairs(row.cells) do
              if c <= num_cols then
                local txt = pandoc.utils.stringify(cell.contents or {})
                local len = #txt
                if len > col_max_len[c] then col_max_len[c] = len end
              end
            end
          end

          if b.head and b.head.rows then
            for _, r in ipairs(b.head.rows) do inspect_row(r) end
          end
          if b.bodies then
            for _, body in ipairs(b.bodies) do
              if body.body then
                for _, r in ipairs(body.body) do inspect_row(r) end
              end
              if body.head then
                for _, r in ipairs(body.head) do inspect_row(r) end
              end
            end
          end
          if b.foot and b.foot.rows then
            for _, r in ipairs(b.foot.rows) do inspect_row(r) end
          end

          local col_total = 0
          for c = 1, num_cols do
            local l = col_max_len[c] or 0
            local cw = 1.6
            if l > 40 then cw = 3.2
            elseif l > 25 then cw = 2.5
            elseif l > 12 then cw = 2.0
            elseif l > 5 then cw = 1.6
            else cw = 1.3
            end
            col_total = col_total + cw
          end

          -- tabcolsep: 2 per col = 12pt ≈ 0.17in
          local cell_padding = num_cols * 0.17
          -- nesting indent: ~0.60in per level (padding + frame rules)
          local nesting_indent = depth * 0.60
          -- page margins: 0.5in * 2 = 1.0in
          local page_margins = 1.0

          local needed = page_margins + nesting_indent + cell_padding + col_total
          if needed > max_needed then
            max_needed = needed
            max_cols = num_cols
            max_depth = math.max(max_depth, depth)
            table_expanded = true
          end
        end
      end
    end
  end

  scan_blocks(doc.blocks, 0)

  -- Round up to nearest 0.25in for clean paper geometry
  local final_width = math.ceil(max_needed * 4) / 4
  if final_width < floor_width then final_width = floor_width end
  local ceiling_width = 100.0 -- safe upper ceiling matching height limit (8.33 ft wide)
  if final_width >= ceiling_width then
    final_width = ceiling_width
    doc.meta.whiteboard_width_max = pandoc.MetaBool(true)
    warn("whiteboard width reached 100in ceiling; clamped to 100in")
  end

  doc.meta.whiteboard_width = pandoc.MetaString(string.format("%.2fin", final_width))
  if table_expanded then
    warn(string.format("whiteboard width expanded to %.2fin to accommodate %d-column table at box nesting depth %d", final_width, max_cols, max_depth))
  elseif box_expanded then
    warn(string.format("whiteboard width expanded to %.2fin to accommodate box nesting depth %d", final_width, max_depth))
  elseif content_expanded or final_width > floor_width then
    warn(string.format("whiteboard width expanded to %.2fin to accommodate content width", final_width))
  end
end

-- Map only the supported YAML preset to the template flag; invalid values warn and keep A4.
local function apply_page_layout(doc)
  local value = doc.meta["page-layout"]
  if not value then return end
  local layout = pandoc.utils.stringify(value):match("^%s*(.-)%s*$"):lower()
  if layout == "presentation" then
    doc.meta.presentation_layout = pandoc.MetaBool(true)
  elseif layout == "whiteboard" then
    doc.meta.whiteboard_layout = pandoc.MetaBool(true)
    calculate_whiteboard_width(doc)
  elseif layout == "whiteboard_html" then
    doc.meta.whiteboard_layout = pandoc.MetaBool(true)
    doc.meta.whiteboard_html = pandoc.MetaBool(true)
    local box_val = doc.meta["html-box-mode"]
    local box_mode = box_val and pandoc.utils.stringify(box_val):match("^%s*(.-)%s*$"):lower() or "popup"
    if box_mode ~= "popup" and box_mode ~= "inline" then
      warn("unsupported html-box-mode '" .. box_mode .. "'; using popup (supported: popup, inline)")
      box_mode = "popup"
    end
    doc.meta.html_box_mode = pandoc.MetaString(box_mode)
    if box_mode == "inline" or doc.meta["page-width"] or doc.meta["whiteboard-width"] then
      calculate_whiteboard_width(doc)
    end
    local assets_val = doc.meta["html-assets"]
    local assets_mode = assets_val and pandoc.utils.stringify(assets_val):match("^%s*(.-)%s*$"):lower() or "offline"
    if assets_mode ~= "cdn" and assets_mode ~= "offline" then
      warn("unsupported html-assets '" .. assets_mode .. "'; using offline (supported: offline, cdn)")
      assets_mode = "offline"
    end
    doc.meta.html_assets = pandoc.MetaString(assets_mode)
    local cdn_val = doc.meta["html-cdn-base"]
    if cdn_val then
      local base = pandoc.utils.stringify(cdn_val):match("^%s*(.-)%s*$"):gsub("/+$", "")
      if base ~= "" then
        doc.meta.html_cdn_base = pandoc.MetaString(base)
      end
    end
  else
    warn("unsupported page-layout '" .. layout .. "'; using A4 (supported values: presentation, whiteboard, whiteboard_html)")
  end
end

-- Preserve the visible title rule by default; only a YAML boolean false disables it.
local function apply_title_rule(doc)
  local value = doc.meta["title-rule"]
  if value == nil then
    doc.meta.title_rule = pandoc.MetaBool(true)
  elseif type(value) == "boolean" then
    doc.meta.title_rule = pandoc.MetaBool(value)
  elseif type(value) == "table" and value.t == "MetaBool" then
    doc.meta.title_rule = pandoc.MetaBool(value.c)
  else
    warn("title-rule must be a YAML boolean; using true")
    doc.meta.title_rule = pandoc.MetaBool(true)
  end
end

-- everything collected in State.hoisted goes into pandoc's header-includes
local function inject_header_includes(doc)
  if #State.hoisted == 0 then return end
  local hi = doc.meta["header-includes"]
  local list = {}
  if hi then
    if hi.t == "MetaList" then for _, x in ipairs(hi) do list[#list+1] = x end else list[1] = hi end
  end
  list[#list+1] = pandoc.MetaBlocks({ pandoc.RawBlock("latex", table.concat(State.hoisted, "\n")) })
  doc.meta["header-includes"] = pandoc.MetaList(list)
  warn(string.format("moved %d preamble line(s) out of the body", #State.hoisted))
end

-- Ordered: later steps may read what earlier ones append to State.hoisted.
local FINALIZE_STEPS = {
  { name = "code-superscripts", apply = define_code_superscripts },
  { name = "report-scripts",    apply = report_super_fixes },
  { name = "report-scrubs",     apply = report_scrub_counts },
  { name = "page-layout",      apply = apply_page_layout },
  { name = "title-rule",       apply = apply_title_rule },
  { name = "extra-meta",        apply = apply_extra_meta },
  { name = "header-includes",   apply = inject_header_includes },
}


-- ======================================================================
-- §8  ENTRY POINT
-- ======================================================================

-- Stage A + parse: replace pandoc's initial parse with the combined cleaned text for supported
-- inputs.  All input files must be cleanable; otherwise preserve Pandoc's original parse.
local function copy_state_value(value)
  if type(value) ~= "table" then return value end
  local copy = {}
  for key, item in pairs(value) do copy[key] = copy_state_value(item) end
  return copy
end

local function load_cleaned_input(doc)
  local files = PANDOC_STATE and PANDOC_STATE.input_files or {}
  if #files == 0 then
    warn("stdin input cannot be re-read for text cleaning; applying AST fixes only")
    return doc
  end
  local initial_state = copy_state_value(State)
  local function fallback()
    for key in pairs(State) do State[key] = nil end
    for key, value in pairs(initial_state) do State[key] = value end
    return doc
  end
  local blocks, cleaned_meta = {}, nil
  for _, file in ipairs(files) do
    if file == "-" then
      warn("stdin input cannot be re-read for text cleaning; applying AST fixes only")
      return fallback()
    end
    local ext = file:match("%.(%w+)$")
    if not (ext and CONFIG.cleanable_extensions[ext:lower()]) then
      return fallback()                                   -- other input: just apply AST fixes
    end
    local fh, err = io.open(file, "rb")
    if not fh then
      fallback()
      warn("cannot open '" .. file .. "' (" .. tostring(err) .. ") -- input was NOT cleaned!")
      return doc
    end
    local raw = fh:read("a"); fh:close()
    local cleaned_text, file_meta = clean(raw)
    local parsed = pandoc.read(cleaned_text, CONFIG.reader)
    if not cleaned_meta then cleaned_meta = file_meta
    else
      for key, value in pairs(file_meta) do
        if cleaned_meta[key] == nil then cleaned_meta[key] = value end
      end
    end
    for _, block in ipairs(parsed.blocks) do blocks[#blocks+1] = block end
  end
  cleaned_meta = cleaned_meta or {}
  if doc and doc.meta then
    for key, value in pairs(doc.meta) do
      if key == "header-includes" and cleaned_meta[key] then
        local combined = {}
        local function add_items(item)
          if item.t == "MetaList" then
            for _, x in ipairs(item) do combined[#combined + 1] = x end
          else
            combined[#combined + 1] = item
          end
        end
        add_items(cleaned_meta[key])
        add_items(value)
        cleaned_meta[key] = pandoc.MetaList(combined)
      else
        cleaned_meta[key] = value
      end
    end
  end
  return pandoc.Pandoc(blocks, cleaned_meta)
end

function Pandoc(doc)
  tree_counter = 0
  doc = load_cleaned_input(doc)                                  -- Stage A
  assign_box_colors(doc.blocks, nil)                             -- Stage B box color hierarchy
  for _, pass in ipairs(AST_PASSES) do doc = doc:walk(pass.filter) end   -- Stage B
  for _, step in ipairs(FINALIZE_STEPS) do step.apply(doc) end   -- Stage C
  if doc.meta.bibliography or doc.meta.references then
    if pandoc.utils.citeproc then doc = pandoc.utils.citeproc(doc)
    else
      warn("this Pandoc version cannot run citeproc after text cleaning; use a version with pandoc.utils.citeproc")
    end
  end
  return doc
end

return { { Pandoc = Pandoc } }


-- ======================================================================
-- REGRESSION CHECK  (R5)
-- ======================================================================
--  Keep a representative sample (every feature listed in the header of
--  this file) as  sample.md  and a frozen reference output:
--
--      pandoc sample.md -f markdown -t latex --lua-filter=config/markdown-normalizer.lua \
--             -o sample.tex  2> sample.warnings.txt
--
--  Commit sample.tex and sample.warnings.txt.  After ANY edit of this file
--  re-run the command and diff against the frozen copies: the diff must be
--  empty, or contain exactly the change you intended.
-- ======================================================================