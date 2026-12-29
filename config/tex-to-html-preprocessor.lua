-- ======================================================================
--  tex-to-html-preprocessor.lua
--  Preprocesses LaTeX source for Pandoc HTML generation by converting
--  rendered LaTeX fence bodies, vector graphics environments (tikzpicture,
--  circuitikz, etc.), and explicit htmlsvg blocks into cached SVGs via
--  XeLaTeX + dvisvgm.
-- ======================================================================

local input_path = arg[1]
local output_path = arg[2]
local cache_dir = arg[3]

if not input_path or not output_path then
  io.stderr:write("Usage: texlua tex-to-html-preprocessor.lua <input.tex> <output.tex> [cache_dir]\n")
  os.exit(1)
end

-- Empty arg[3] must fall back to the default ("" is truthy in Lua).
if not cache_dir or cache_dir == "" then cache_dir = "md2pdf_cache" end

local IS_WIN = package.config:sub(1, 1) == "\\"
local NULL_DEV = IS_WIN and "NUL" or "/dev/null"

-- Quote a path for the platform shell (Windows: cmd.exe double quotes; POSIX: /bin/sh single quotes).
local function shq(p)
  if IS_WIN then return '"' .. p .. '"' end
  return "'" .. (p:gsub("'", "'\\''")) .. "'"
end

-- Normalise backslashes to forward slashes (Windows-style paths); a no-op on POSIX,
-- where `\` is a valid filename character.
local function fwd(p)
  if IS_WIN then return (p:gsub("\\", "/")) end
  return p
end

-- Run a shell command; return its exit code under Lua 5.1 (numeric) and 5.2+ (tuple) conventions.
local function run_shell(cmd)
  local a, _, c = os.execute(cmd)
  if a == true then return 0 end
  if type(a) == "number" then return a end
  return c
end

cache_dir = fwd(cache_dir)
if cache_dir:sub(-1) == "/" then
  cache_dir = cache_dir:sub(1, -2)
end

-- Ensure cache dir exists (recursive: lfs.mkdir creates only one level).
if lfs and not lfs.attributes(cache_dir, "mode") then
  local parts = {}
  for seg in cache_dir:gmatch("[^/]+") do parts[#parts + 1] = seg end
  local abs = cache_dir:sub(1, 1) == "/"
  local cur = ""
  for i, seg in ipairs(parts) do
    if i == 1 and abs then cur = "/" .. seg
    elseif i == 1 then cur = seg
    else cur = cur .. "/" .. seg end
    if not lfs.attributes(cur, "mode") then
      local ok, err = lfs.mkdir(cur)
      if not ok and err and not tostring(err):find("exists") then
        io.stderr:write("[tex-to-html-preprocessor] Warning: could not create cache dir " .. cur .. ": " .. tostring(err) .. "\n")
      end
    end
  end
end

local function read_file(path)
  local f = io.open(path, "rb")
  if not f then return nil end
  local c = f:read("*a")
  f:close()
  return c
end

local function write_file(path, content)
  local f = io.open(path, "wb")
  if not f then return false end
  f:write(content)
  f:close()
  return true
end

local content = read_file(input_path)
if not content then
  io.stderr:write("[tex-to-html-preprocessor] Error: cannot read input file: " .. input_path .. "\n")
  os.exit(1)
end

-- Reuse the exact preamble produced from custom.tex and the latex_unv fence.
local document_start = content:find("\\begin%s*{document}")
local document_preamble = document_start and content:sub(1, document_start - 1) or "\\documentclass{article}\n"
local first_package = document_preamble:find("\\usepackage")
if first_package then
  document_preamble = document_preamble:sub(1, first_package - 1)
    .. "\\def\\pgfsysdriver{pgfsys-dvisvgm.def}\n"
    .. document_preamble:sub(first_package)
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

local function normalize_math_unicode(s)
  if not s:find("[\240-\244]") then
    return cleanup_boldsymbol(s)
  end

  local chars = {}
  for ch in s:gmatch(utf8.charpattern) do
    local cp = utf8.codepoint(ch)
    local rep = nil

    if cp >= 0x1D400 and cp <= 0x1D419 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D400 + 65) .. "}"
    elseif cp >= 0x1D41A and cp <= 0x1D433 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D41A + 97) .. "}"
    elseif cp >= 0x1D434 and cp <= 0x1D44D then
      rep = string.char(cp - 0x1D434 + 65)
    elseif cp >= 0x1D44E and cp <= 0x1D467 then
      rep = string.char(cp - 0x1D44E + 97)
    elseif cp >= 0x1D468 and cp <= 0x1D481 then
      rep = "\\bm{" .. string.char(cp - 0x1D468 + 65) .. "}"
    elseif cp >= 0x1D482 and cp <= 0x1D49B then
      rep = "\\bm{" .. string.char(cp - 0x1D482 + 97) .. "}"
    elseif cp >= 0x1D49C and cp <= 0x1D4B5 then
      rep = "\\mathcal{" .. string.char(cp - 0x1D49C + 65) .. "}"
    elseif cp >= 0x1D4B6 and cp <= 0x1D4CF then
      rep = "\\mathcal{" .. string.char(cp - 0x1D4B6 + 97) .. "}"
    elseif cp >= 0x1D4D0 and cp <= 0x1D4E9 then
      rep = "\\bm{\\mathcal{" .. string.char(cp - 0x1D4D0 + 65) .. "}}"
    elseif cp >= 0x1D4EA and cp <= 0x1D503 then
      rep = "\\bm{\\mathcal{" .. string.char(cp - 0x1D4EA + 97) .. "}}"
    elseif cp >= 0x1D504 and cp <= 0x1D51D then
      rep = "\\mathfrak{" .. string.char(cp - 0x1D504 + 65) .. "}"
    elseif cp >= 0x1D51E and cp <= 0x1D537 then
      rep = "\\mathfrak{" .. string.char(cp - 0x1D51E + 97) .. "}"
    elseif cp >= 0x1D538 and cp <= 0x1D551 then
      rep = "\\mathbb{" .. string.char(cp - 0x1D538 + 65) .. "}"
    elseif cp >= 0x1D552 and cp <= 0x1D56B then
      rep = "\\mathbb{" .. string.char(cp - 0x1D552 + 97) .. "}"
    elseif cp >= 0x1D56C and cp <= 0x1D585 then
      rep = "\\bm{\\mathfrak{" .. string.char(cp - 0x1D56C + 65) .. "}}"
    elseif cp >= 0x1D586 and cp <= 0x1D59F then
      rep = "\\bm{\\mathfrak{" .. string.char(cp - 0x1D586 + 97) .. "}}"
    elseif cp >= 0x1D5A0 and cp <= 0x1D5B9 then
      rep = "\\mathsf{" .. string.char(cp - 0x1D5A0 + 65) .. "}"
    elseif cp >= 0x1D5BA and cp <= 0x1D5D3 then
      rep = "\\mathsf{" .. string.char(cp - 0x1D5BA + 97) .. "}"
    elseif cp >= 0x1D670 and cp <= 0x1D689 then
      rep = "\\mathtt{" .. string.char(cp - 0x1D670 + 65) .. "}"
    elseif cp >= 0x1D68A and cp <= 0x1D6A3 then
      rep = "\\mathtt{" .. string.char(cp - 0x1D68A + 97) .. "}"
    elseif cp >= 0x1D6A8 and cp <= 0x1D6C0 then
      rep = GREEK_UPPER[cp - 0x1D6A8]
    elseif cp >= 0x1D6C2 and cp <= 0x1D6E1 then
      local g = GREEK_LOWER[cp - 0x1D6C2]
      if g then
        rep = "\\bm{" .. g .. "}"
      end
    elseif cp >= 0x1D7CE and cp <= 0x1D7D7 then
      rep = "\\mathbf{" .. string.char(cp - 0x1D7CE + 48) .. "}"
    elseif cp >= 0x1D7D8 and cp <= 0x1D7E1 then
      rep = "\\mathbb{" .. string.char(cp - 0x1D7D8 + 48) .. "}"
    elseif cp >= 0x1D756 and cp <= 0x1D76F then
      rep = "\\mathbf{\\mathsf{" .. string.char(cp - 0x1D756 + 65) .. "}}"
    elseif cp >= 0x1D770 and cp <= 0x1D789 then
      rep = "\\mathbf{\\mathsf{" .. string.char(cp - 0x1D770 + 97) .. "}}"
    elseif cp >= 0x1D7F6 and cp <= 0x1D7FF then
      rep = "\\mathtt{" .. string.char(cp - 0x1D7F6 + 48) .. "}"
    end

    chars[#chars + 1] = rep or ch
  end

  return cleanup_boldsymbol(table.concat(chars))
end

local target_envs = {
  tikzpicture = true,
  circuitikz = true,
  chemfig = true,
  quantikz = true,
  forest = true,
  tikzcd = true,
  htmlsvg = true,
}

local MATHJAX_SUPPORTED_ENVS = {
  equation = true, ["equation*"] = true,
  align = true, ["align*"] = true,
  alignat = true, ["alignat*"] = true,
  gather = true, ["gather*"] = true,
  multline = true, ["multline*"] = true,
  flalign = true, ["flalign*"] = true,
  split = true,
  aligned = true,
  gathered = true,
  alignedat = true,
  matrix = true,
  pmatrix = true,
  bmatrix = true,
  Bmatrix = true,
  vmatrix = true,
  Vmatrix = true,
  smallmatrix = true,
  cases = true,
  dcases = true,
  rcases = true,
  drcases = true,
  array = true,
  subarray = true,
  subequations = true,
  CD = true,
}

local MATH_ENVS = {
  equation = true, ["equation*"] = true,
  align = true, ["align*"] = true,
  alignat = true, ["alignat*"] = true,
  gather = true, ["gather*"] = true,
  multline = true, ["multline*"] = true,
  flalign = true, ["flalign*"] = true,
}

local TABLE_ENVS = {
  tabular = true, ["tabular*"] = true, tabularx = true, tabulary = true,
  longtable = true, supertabular = true,
}

local function is_mathjax_incompatible(str)
  for env in str:gmatch("\\begin%s*{([%w_%*]+)}") do
    if not MATHJAX_SUPPORTED_ENVS[env] then
      return true, "unsupported environment: " .. env
    end
  end
  if str:find("\\draw%f[%A]") or str:find("\\path%f[%A]") or str:find("\\node%f[%A]")
     or str:find("\\coordinate%f[%A]") or str:find("\\filldraw%f[%A]") or str:find("\\clip%f[%A]")
     or str:find("\\tikz%f[%A]") or str:find("\\addplot%f[%A]") then
    return true, "vector/tikz command"
  end
  if str:find("\\chemfig%f[%A]") or str:find("\\diagbox%f[%A]") or str:find("\\feynmandiagram%f[%A]")
     or str:find("\\xymatrix%f[%A]") or str:find("\\tcbox%f[%A]") or str:find("\\multirow%f[%A]") then
    return true, "unsupported macro"
  end
  if str:find("\\raisebox%f[%A]") or str:find("\\rotatebox%f[%A]") or str:find("\\scalebox%f[%A]")
     or str:find("\\reflectbox%f[%A]") or str:find("\\parbox%f[%A]") or str:find("\\hbox%f[%A]")
     or str:find("\\vbox%f[%A]") or str:find("\\hrule%f[%A]") or str:find("\\vrule%f[%A]") then
    return true, "tex layout primitive"
  end
  if str:find("\\qw%f[%A]") or str:find("\\gate%f[%A]") or str:find("\\meter%f[%A]")
     or str:find("\\ctrl%f[%A]") or str:find("\\targ%f[%A]") then
    return true, "quantum circuit command"
  end
  return false
end

local function render_snippet_to_svg(snippet_body, env_name)
  snippet_body = normalize_math_unicode(snippet_body)
  local full_tex = document_preamble
    .. "\n\\usepackage[active,tightpage]{preview}\n"
    .. "\\begin{document}\n\\pagestyle{empty}\n\\begin{preview}\n"
    .. snippet_body
    .. "\n\\end{preview}\n\\end{document}\n"

  local hash = md5 and md5.sumhexa(full_tex) or tostring(#full_tex)
  local svg_filename = "svg_" .. hash .. ".svg"
  local svg_path = cache_dir .. "/" .. svg_filename
  local clean_path = fwd(svg_path)

  -- Check cache
  local sz = lfs and lfs.attributes(clean_path, "size")
  if sz and sz > 0 then
    return clean_path
  end

  -- Cache miss: compile via XeLaTeX + dvisvgm
  local tmp_tex_name = "tmp_" .. hash .. ".tex"
  local tmp_tex_path = cache_dir .. "/" .. tmp_tex_name
  if not write_file(tmp_tex_path, full_tex) then
    io.stderr:write("[tex-to-html-preprocessor] Error writing temporary tex file: " .. tmp_tex_path .. "\n")
    return nil
  end

  local fwd_cache_dir = fwd(cache_dir)
  local fwd_tmp_tex = fwd(tmp_tex_path)
  local fwd_xdv = fwd(cache_dir .. "/tmp_" .. hash .. ".xdv")
  local fwd_svg = fwd(clean_path)

  -- [OS-IND 9.1] Three fixes in one block:
  --   * NULL_DEV instead of `>nul` -- on POSIX `>nul` created a STRAY FILE
  --     named "nul" in the cwd instead of hitting the null device (verified
  --     by check 8's stray-nul assertion);
  --   * shq() single-quote escaping for POSIX paths containing $ / spaces /
  --     backticks (check 6's hostile "work $dir space" cache);
  --   * the exit status is now CHECKED (run_shell normalises Lua 5.1 numeric
  --     vs 5.2+ tuple returns -- texlua is either), so a missing xelatex /
  --     dvisvgm surfaces as a specific warning instead of only the generic
  --     "failed to generate SVG" below.
  -- -cnf-line=max_print_line=1000 is NOT optional: error-annotator.lua
  -- rejoins log lines at exactly 1000 columns (report section 6).
  local cmd_xelatex = string.format('xelatex -cnf-line=max_print_line=1000 -no-pdf -interaction=nonstopmode -output-directory=%s %s > %s 2>&1',
    shq(fwd_cache_dir), shq(fwd_tmp_tex), NULL_DEV)
  local xe_code = run_shell(cmd_xelatex)
  if xe_code ~= 0 then
    io.stderr:write("[tex-to-html-preprocessor] Warning: xelatex snippet compilation failed (exit " .. tostring(xe_code) .. ")\n")
  end

  local cmd_dvisvgm = string.format('dvisvgm --no-fonts -o %s %s > %s 2>&1', shq(fwd_svg), shq(fwd_xdv), NULL_DEV)
  local dv_code = run_shell(cmd_dvisvgm)
  if dv_code ~= 0 then
    io.stderr:write("[tex-to-html-preprocessor] Warning: dvisvgm conversion failed (exit " .. tostring(dv_code) .. ")\n")
  end

  -- Cleanup temporary auxiliary files
  os.remove(tmp_tex_path)
  os.remove(cache_dir .. "/tmp_" .. hash .. ".xdv")
  os.remove(cache_dir .. "/tmp_" .. hash .. ".aux")
  os.remove(cache_dir .. "/tmp_" .. hash .. ".log")

  sz = lfs and lfs.attributes(clean_path, "size")
  if sz and sz > 0 then
    return clean_path
  else
    io.stderr:write("[tex-to-html-preprocessor] Warning: failed to generate SVG for " .. env_name .. " (hash " .. hash .. ")\n")
    return nil
  end
end

-- Pandoc's LaTeX reader drops \begin{minipage}...\end{minipage} cells inside longtable
-- if they contain bare `\\` linebreaks. Convert top-level `\\` inside minipage cells
-- (outside math spans and nested environments like pmatrix) to `\newline`.
local function sanitize_table_minipage_breaks(tbl_tex)
  local function rewrite_minipage(body)
    local out = {}
    local i, len = 1, #body
    local math_paren = false
    local math_dollar = false
    local env_depth = 0
    while i <= len do
      if body:sub(i, i + 1) == "\\(" then
        math_paren = true
        out[#out + 1] = "\\("
        i = i + 2
      elseif math_paren and body:sub(i, i + 1) == "\\)" then
        math_paren = false
        out[#out + 1] = "\\)"
        i = i + 2
      elseif not math_paren and body:sub(i, i) == "$" and (i == 1 or body:sub(i - 1, i - 1) ~= "\\") then
        math_dollar = not math_dollar
        out[#out + 1] = "$"
        i = i + 1
      elseif body:sub(i, i + 5) == "\\begin" then
        env_depth = env_depth + 1
        out[#out + 1] = "\\begin"
        i = i + 6
      elseif body:sub(i, i + 3) == "\\end" then
        if env_depth > 0 then env_depth = env_depth - 1 end
        out[#out + 1] = "\\end"
        i = i + 4
      elseif not math_paren and not math_dollar and env_depth == 0 and body:sub(i, i + 1) == "\\\\" then
        local after = body:sub(i + 2, i + 2)
        if after == "[" or after == "*" then
          out[#out + 1] = "\\\\"
          i = i + 2
        else
          out[#out + 1] = "\\newline"
          i = i + 2
        end
      else
        out[#out + 1] = body:sub(i, i)
        i = i + 1
      end
    end
    return table.concat(out)
  end

  local function match_brace(s, open_pos)
    local depth, i, len = 1, open_pos + 1, #s
    while i <= len do
      local ch = s:sub(i, i)
      if ch == "\\" then
        i = i + 2
      elseif ch == "{" then
        depth = depth + 1
        i = i + 1
      elseif ch == "}" then
        depth = depth - 1
        if depth == 0 then return i end
        i = i + 1
      else
        i = i + 1
      end
    end
    return nil
  end

  local function unwrap_vtop_cells(s)
    local out, pos = {}, 1
    while true do
      local v_start, v_open = s:find("\\vtop%s*{", pos)
      if not v_start then
        out[#out + 1] = s:sub(pos)
        break
      end
      local v_close = match_brace(s, v_open)
      if not v_close then
        out[#out + 1] = s:sub(pos, v_open)
        pos = v_open + 1
      else
        local inner = s:sub(v_open + 1, v_close - 1)
        local lines, i, ilen, valid = {}, 1, #inner, true
        while i <= ilen do
          i = inner:match("^%s*()", i)
          if i > ilen then break end
          local h_start, h_open = inner:find("^\\hbox%s*{", i)
          if not h_start then valid = false; break end
          local h_close = match_brace(inner, h_open)
          if not h_close then valid = false; break end
          local cell_line = inner:sub(h_open + 1, h_close - 1)
          cell_line = cell_line:gsub("^%s*\\strut%f[%A]%s*", "")
          lines[#lines + 1] = cell_line
          i = h_close + 1
        end
        if valid and #lines > 0 then
          if v_start > pos then out[#out + 1] = s:sub(pos, v_start - 1) end
          out[#out + 1] = table.concat(lines, "\\newline ")
          pos = v_close + 1
        else
          out[#out + 1] = s:sub(pos, v_open)
          pos = v_open + 1
        end
      end
    end
    return table.concat(out)
  end

  tbl_tex = tbl_tex:gsub("(\\begin%s*{minipage}%s*%b[]%s*%b{})(.-)(\\end%s*{minipage})", function(head, body, tail)
    return head .. rewrite_minipage(body) .. tail
  end)
  return unwrap_vtop_cells(tbl_tex)
end

-- Process target environments
local function process_environments(tex)
  local pos = 1
  local chunks = {}
  local doc_start = tex:find("\\begin%s*{document}") or 1

  chunks[#chunks + 1] = tex:sub(1, doc_start - 1)
  pos = doc_start

  while true do
    local b_start, b_end, env = tex:find("\\begin%s*{([%w_%*]+)}", pos)
    if not b_start then
      chunks[#chunks + 1] = tex:sub(pos)
      break
    end

    local is_target = target_envs[env]
    local is_math = MATH_ENVS[env]
    local is_table = TABLE_ENVS[env]

    if is_target or is_math or is_table then
      chunks[#chunks + 1] = tex:sub(pos, b_start - 1)

      -- Nesting-aware search for matching \end{env}
      local search_pos = b_end + 1
      local depth = 1
      local block_end = nil

      while depth > 0 do
        local next_b_start, next_b_end = tex:find("\\begin%s*{" .. env .. "}", search_pos)
        local next_e_start, next_e_end = tex:find("\\end%s*{" .. env .. "}", search_pos)

        if not next_e_start then
          -- Unmatched \begin, break
          break
        end

        if next_b_start and next_b_start < next_e_start then
          depth = depth + 1
          search_pos = next_b_end + 1
        else
          depth = depth - 1
          if depth == 0 then
            block_end = next_e_end
          else
            search_pos = next_e_end + 1
          end
        end
      end

      if block_end then
        local full_block = tex:sub(b_start, block_end)
        local should_convert = false
        local snippet_body = full_block

        if is_target then
          should_convert = true
          if env == "htmlsvg" then
            -- Strip \begin{htmlsvg} and \end{htmlsvg}
            local inner = full_block:match("^\\begin%s*{htmlsvg}%s*(.-)%s*\\end%s*{htmlsvg}$")
            snippet_body = inner or full_block
          end
        elseif is_math then
          local incomp, reason = is_mathjax_incompatible(full_block)
          if incomp then
            io.stdout:write("[tex-to-html-preprocessor] Auto-detected MathJax-incompatible " .. env .. " (" .. reason .. "); routing to SVG...\n")
            should_convert = true
          end
        elseif is_table then
          if full_block:find("\\diagbox%f[%A]") or full_block:find("\\chemfig%f[%A]")
             or full_block:find("\\draw%f[%A]") or full_block:find("\\node%f[%A]") then
            io.stdout:write("[tex-to-html-preprocessor] Auto-detected complex table construct in " .. env .. "; routing to SVG...\n")
            should_convert = true
          else
            full_block = sanitize_table_minipage_breaks(full_block)
          end
        end

        if should_convert then
          local svg_path = render_snippet_to_svg(snippet_body, env)
          if svg_path then
            chunks[#chunks + 1] = string.format("\n\\begin{center}\\includegraphics[alt=wb-latex-svg]{%s}\\end{center}\n", svg_path)
          else
            chunks[#chunks + 1] = full_block
          end
        else
          chunks[#chunks + 1] = full_block
        end
        pos = block_end + 1
      else
        chunks[#chunks + 1] = tex:sub(b_start, b_end)
        pos = b_end + 1
      end
    else
      chunks[#chunks + 1] = tex:sub(pos, b_end)
      pos = b_end + 1
    end
  end

  return table.concat(chunks)
end

-- Process \htmlsvg{...} inline macro if present
local function process_inline_htmlsvg(tex)
  return tex:gsub("\\htmlsvg%s*(%b{})", function(braced)
    local inner = braced:sub(2, -2)
    local svg_path = render_snippet_to_svg(inner, "htmlsvg_inline")
    if svg_path then
      return string.format("\\includegraphics{%s}", svg_path)
    else
      return "\\htmlsvg{" .. inner .. "}"
    end
  end)
end

-- Automatically detect and route MathJax-incompatible display math \[ ... \] to SVG
local function process_display_math(tex)
  local leading = "\n" .. tex
  local out = leading:gsub("([^\\])\\%[(.-)\\%]", function(prefix, body)
    if body:find("\\includegraphics") then
      return prefix .. "\n" .. body .. "\n"
    end
    local incomp, reason = is_mathjax_incompatible(body)
    if incomp then
      io.stdout:write("[tex-to-html-preprocessor] Auto-detected MathJax-incompatible display math (" .. reason .. "); routing to SVG...\n")
      local svg_path = render_snippet_to_svg("\\[\n" .. body .. "\n\\]", "display_math")
      if svg_path then
        return prefix .. string.format("\n\\begin{center}\\includegraphics{%s}\\end{center}\n", svg_path)
      end
    end
    return prefix .. "\\[" .. body .. "\\]"
  end)
  return out:sub(2)
end

-- Automatically detect and route MathJax-incompatible inline math \( ... \) to SVG
local function process_inline_math(tex)
  local leading = "\n" .. tex
  local out = leading:gsub("([^\\])\\%((.-)\\%)", function(prefix, body)
    if body:find("\\includegraphics") then
      return prefix .. body
    end
    local incomp, reason = is_mathjax_incompatible(body)
    if incomp then
      io.stdout:write("[tex-to-html-preprocessor] Auto-detected MathJax-incompatible inline math (" .. reason .. "); routing to SVG...\n")
      local svg_path = render_snippet_to_svg("\\(" .. body .. "\\)", "inline_math")
      if svg_path then
        return prefix .. string.format("\\includegraphics{%s}", svg_path)
      end
    end
    return prefix .. "\\(" .. body .. "\\)"
  end)
  return out:sub(2)
end

local PANDOC_TEXT_ESCAPES = {
  textbackslash = "\\",
  textless = "<",
  textgreater = ">",
  textquotesingle = "'",
  textasciigrave = "`",
  textasciitilde = "~",
  textbar = "|"
}

local SINGLE_CHAR_ESCAPES = {
  ["{"] = "{", ["}"] = "}", ["%"] = "%", ["#"] = "#",
  ["&"] = "&", ["_"] = "_", ['"'] = '"', [" "] = " "
}

local function find_matching_brace(s, open_pos)
  local depth = 1
  local i = open_pos + 1
  local len = #s
  while i <= len do
    local ch = s:sub(i, i)
    if ch == "\\" then
      i = i + 2
    elseif ch == "{" then
      depth = depth + 1
      i = i + 1
    elseif ch == "}" then
      depth = depth - 1
      if depth == 0 then return i end
      i = i + 1
    else
      i = i + 1
    end
  end
  return nil
end

local function unwrap_tok_macros(s)
  local cur = s
  while true do
    local out = {}
    local pos = 1
    local changed = false
    while true do
      local m_start, m_end = cur:find("\\%a+Tok%s*{", pos)
      if not m_start then
        out[#out + 1] = cur:sub(pos)
        break
      end
      local close_pos = find_matching_brace(cur, m_end)
      if not close_pos then
        out[#out + 1] = cur:sub(pos, m_end)
        pos = m_end + 1
      else
        if m_start > pos then
          out[#out + 1] = cur:sub(pos, m_start - 1)
        end
        out[#out + 1] = cur:sub(m_end + 1, close_pos - 1)
        pos = close_pos + 1
        changed = true
      end
    end
    cur = table.concat(out)
    if not changed then break end
  end
  return cur
end

local function unescape_pandoc_highlighting(raw)
  local stripped = unwrap_tok_macros(raw)
  stripped = stripped:gsub("{%-}", "-")

  local out = {}
  local pos = 1
  local len = #stripped
  while pos <= len do
    local bs = stripped:find("\\", pos, true)
    if not bs then
      out[#out + 1] = stripped:sub(pos)
      break
    end
    if bs > pos then
      out[#out + 1] = stripped:sub(pos, bs - 1)
    end
    local _, cmd_end, cmd = stripped:find("^\\(text%a+)%s*{%s*}", bs)
    if cmd and PANDOC_TEXT_ESCAPES[cmd] then
      out[#out + 1] = PANDOC_TEXT_ESCAPES[cmd]
      pos = cmd_end + 1
    elseif stripped:sub(bs, bs + 3) == "\\^{}" then
      out[#out + 1] = "^"
      pos = bs + 4
    else
      local next_ch = stripped:sub(bs + 1, bs + 1)
      local mapped = SINGLE_CHAR_ESCAPES[next_ch]
      if mapped then
        out[#out + 1] = mapped
        pos = bs + 2
      else
        out[#out + 1] = "\\"
        pos = bs + 1
      end
    end
  end
  return table.concat(out)
end

-- Convert Pandoc Highlighting/Shaded code environments back to plain verbatim/lstlisting
-- so Pandoc's LaTeX reader (-f latex -t html5) emits proper <pre><code> blocks with intact line breaks/indentation.
local function unwrap_highlighting_blocks(tex)
  local function format_code_env(inner)
    local plain = unescape_pandoc_highlighting(inner)
    plain = plain:gsub("^\r?\n", ""):gsub("\r?\n$", "")
    if not plain:find("\\end{verbatim}", 1, true) then
      return "\n\\begin{verbatim}\n" .. plain .. "\n\\end{verbatim}\n"
    else
      return "\n\\begin{lstlisting}\n" .. plain .. "\n\\end{lstlisting}\n"
    end
  end

  tex = tex:gsub("\\let\\verbatim\\undefined%s*", "")
  tex = tex:gsub("\\let\\endverbatim\\undefined%s*", "")
  tex = tex:gsub("\\DefineVerbatimEnvironment%s*{verbatim}%b{}%b{}%s*", "")
  tex = tex:gsub("\\RecustomVerbatimEnvironment%s*{Highlighting}%b{}%b{}%s*", "")
  tex = tex:gsub("\\begin%s*{Shaded}%s*\\begin%s*{Highlighting}%s*%b[](.-)\\end%s*{Highlighting}%s*\\end%s*{Shaded}", format_code_env)
  tex = tex:gsub("\\begin%s*{Shaded}%s*\\begin%s*{Highlighting}(.-)\\end%s*{Highlighting}%s*\\end%s*{Shaded}", format_code_env)
  tex = tex:gsub("\\begin%s*{Highlighting}%s*%b[](.-)\\end%s*{Highlighting}", format_code_env)
  tex = tex:gsub("\\begin%s*{Highlighting}(.-)\\end%s*{Highlighting}", format_code_env)
  return tex
end

local processed = process_environments(content)
processed = process_inline_htmlsvg(processed)
processed = process_display_math(processed)
processed = process_inline_math(processed)
processed = unwrap_highlighting_blocks(processed)
-- Pandoc's LaTeX reader drops enumerate start counters when this default label
-- override is present. Remove it in the HTML-only intermediate so setcounter
-- values survive parsing and become <ol start="N"> in the HTML writer.
processed = processed:gsub("\\def\\labelenumi%s*{%s*\\arabic%s*{enumi}%s*%.%s*}", "")
processed = processed:gsub("%% MD2PDF_LATEX_UNV_PREAMBLE_START.*%% MD2PDF_LATEX_UNV_PREAMBLE_END\r?\n?", "")

if not write_file(output_path, processed) then
  io.stderr:write("[tex-to-html-preprocessor] Error: cannot write output file: " .. output_path .. "\n")
  os.exit(1)
end

io.stdout:write("[tex-to-html-preprocessor] Preprocessed LaTeX written to " .. output_path .. "\n")
