-- code-fence-runner.lua : executes/renders fenced blocks, with a persistent SHA-1 cache.
--
-- ================================ USER GUIDE ================================
--  Executable languages: python, c, cpp (c++, cxx, cc), java, and mermaid (mmd).
--                  Fenced blocks execute by default after confirmation on a cache miss.
--                  trusted=true skips confirmation for a normal first run.
--                  Mermaid diagrams use mmdc and are declarative; they do not prompt.
--                  timeout=N limits fresh execution to N seconds; default 30,
--                  configurable through MD2PDF_TIMEOUT; timeout=0 disables the limit.
--                  print() / standard output is captured and shown under the code.
--                  If the block fails, compiler errors or tracebacks are shown in the PDF.
--                  Python additionally captures figures automatically (savefig / plt.show).
--                  compile.bat sets the working directory to the first input's directory.
--  latex / tex   every block is rendered (source hidden).  If it contains
--                  \begin{document}...\end{document}, ONLY the text between them is kept,
--                  with ONE exception: command definitions in the preamble (before
--                  \begin{document}) are rescued and placed in front of the kept text, so the
--                  block can use them and they reach the final LaTeX file.  Recognised:
--                  \newcommand, \renewcommand, \providecommand (also the * forms), with any
--                  [n] / [default] arguments and a brace-balanced body; \newcommand is made
--                  robust.  Also rescued: \DeclareRobustCommand, \NewDocumentCommand,
--                  \DeclareDocumentCommand, \DeclareMathOperator, \DeclarePairedDelimiter,
--                  \newtheorem (except environments already defined by the template),
--                  \newenvironment, \newunicodechar, font-family commands (\newfontfamily,
--                  \newfontface, \renewfontfamily, etc.), low-level primitives (\def, \gdef,
--                  \edef, \let), \usetikzlibrary, \usepgfplotslibrary, \usepgflibrary, \tikzset,
--                  \pgfplotsset, \sisetup, and \theoremstyle.
--                  Preamble-only commands (\DeclareMathOperator, \DeclarePairedDelimiter,
--                  \newunicodechar, \usepackage, libraries) are hoisted to the document preamble.
--                  \DeclareMathOperator and \DeclarePairedDelimiter are hoisted with \let\cmd\relax
--                  to prevent clashes with pre-existing template/kernel operators and delimiters.
--                  All macros, definitions (\def), \let, font families, and environments remain
--                  strictly local to {\begingroup...\par\endgroup}.
--                  Cross-fence protection: defining or redefining any global command, theorem
--                  (\newtheorem), or conflicting package options across fences automatically
--                  demotes that block to a code listing (run=false) with a console warning.
--                  Pasted \usepackage requests are retained only for packages not managed by
--                  the template; options for skipped packages are discarded to prevent clashes.
--                  Commented-out commands are ignored.  Other preamble content
--                  (\documentclass, for example) is discarded.
--                  A bare snippet is pasted as is, so it must not contain \usepackage etc.
--
--  Attributes (same for every executable language)
--     trusted=true        skip confirmation for a normal first run
--     run=false           do not execute; the block stays a normal code listing
--     run=true            explicitly execute this block (confirmation still applies)
--                         run=true does not bypass cache; use run=new or cache=false to force a run
--     run=new             always execute this block now, bypassing cache, then refresh its entry
--     show=false          hide the source listing         (latex: show=true shows it)
--     output=false        hide printed text
--     error=false         hide the error report in the PDF (it is still printed on the console)
--     maxlines=N          show only the first N lines of printed text
--     cache=false         always re-run this block (equivalent cache bypass to run=new)
--     figures=false       python only: save figures normally but do not embed them in the PDF
--     deps="a.csv,b.npy"  extra files whose CONTENT is part of the cache key
--     img="fig.png"       python only, legacy: a figure the code writes itself
--     timeout=N           execution time limit in seconds (0 disables; fresh runs only)
--  Python tracks the data files a block READS automatically; other languages need deps=.
--  Cache keys include runtime/library versions. Successful Python runs also record workspace
--  file side effects so a cache hit can restore outputs consumed by later blocks. The cache
--  uses a 200-entry least-recently-used index; deleting it is always safe.
--
-- ============================ ARCHITECTURE (read me) =========================
--  1. utilities        files, hashing, cache folder
--  2. language registry   one `register{...}` entry per language
--  3. cache               runtime fingerprint, dependencies, side-effect restore, LRU pruning
--  4. runner              language-agnostic: execute, capture, collect
--  5. renderer            language-agnostic: source / output / error / figures
--  6. CodeBlock           dispatch by class name, then inject recovered LaTeX preambles
--
--  The filter runs after markdown-normalizer.lua: its document callback sees the normalized combined
--  AST, so executable blocks from every input file run once in source order. The preceding
--  filter must remain first because it rebuilds the AST from cleaned Markdown/TXT sources.
--
--  CONTRACT between runner and a language entry
--    The runner writes the user's code to   <prefix>_code.<ext>   (so line numbers in error
--    messages are the block's own) and your TEMPLATE to   <prefix>_run.<ext>, replacing:
--        @@CODE@@    quoted path of the user's code file   -> your template must run it
--        @@PREFIX@@  quoted path prefix for artifacts      -> save figures as  <prefix>_<n>.png
--        @@DEPS@@    quoted path for a list of files read  -> optional (auto_deps = true only)
--    stdout / stderr / stdin are handled by the runner at OS level (stdin is empty, so a
--    stray input()/readline() cannot hang the build).  Exit status 0 = success.
--    Figures are discovered as  <prefix>_<n>.(png|jpg|jpeg|pdf), sorted by n.
--  Fields:  id, names{}, exe_env, exe_default, ext, template, quote(path) [optional],
--           command(exe, script) [optional], auto_deps [optional], label [optional]
--  R / Julia:  same fields.  R:  template runs  source(@@CODE@@)  between png(<prefix>_%d.png)
--  and dev.off();  Julia:  include(@@CODE@@)  plus the plotting package's save call.
-- =============================================================================

-- ------------------------------ 1. utilities --------------------------------
local IS_WIN   = package.config:sub(1, 1) == "\\"
local NULL_DEV = IS_WIN and "NUL" or "/dev/null"

local PS_READ_FILE = table.concat({
  "[Console]::InputEncoding = [System.Text.UTF8Encoding]::new($false);",
  "$p = [Console]::In.ReadToEnd().TrimEnd([char[]](13,10));",
  "if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { exit 1 };",
  "$b = [System.IO.File]::ReadAllBytes($p);",
  "$s = [Console]::OpenStandardOutput();",
  "$s.Write($b, 0, $b.Length); $s.Flush()"
}, " ")

local function warn(m) io.stderr:write("[code-fence-runner] " .. m .. "\n") end

local function read_file(p)
  if not p or p == "" then return nil end
  local has_unicode_path = IS_WIN and p:find("[\128-\255]") ~= nil
  if has_unicode_path and pandoc and pandoc.system and pandoc.system.read_file then
    local ok, contents = pcall(pandoc.system.read_file, p)
    if ok and contents ~= nil then return contents end
  end
  if has_unicode_path then
    local ok, contents = pcall(pandoc.pipe, "powershell", {
      "-NoProfile", "-NonInteractive", "-Command", PS_READ_FILE
    }, p)
    if ok then return contents end
    return nil
  end
  local f = io.open(p, "rb")
  if not f then return nil end
  local s = f:read("a"); f:close()
  return s
end
local function write_file(p, s)
  local f = assert(io.open(p, "wb")); f:write(s); f:close()
end
-- [OS-IND 4.5] file_exists must reject DIRECTORIES on POSIX: fopen(dir,"rb")
-- succeeds there (only reads fail with EISDIR), so a bare open/close returned
-- true for dirs. The err==nil read check fixes that while keeping 0-byte cache
-- artifacts working: read(1) on EOF returns nil WITH nil error (probe-verified
-- on Pandoc 3.11 / Lua 5.4). No lfs in Pandoc's Lua -- do not "simplify" to it.
local function file_exists(p)
  if not p or p == "" then return false end
  if IS_WIN and p:find("[\128-\255]") then return read_file(p) ~= nil end
  local f = io.open(p, "rb")
  if not f then return false end
  local _, err = f:read(1)   -- empty file: nil,nil -> still a file; POSIX dir: read fails -> false
  f:close()
  return err == nil
end
local function file_hash(p) local s = read_file(p); return s and pandoc.sha1(s) or nil end
local function slash(p)     return (p:gsub("\\", "/")) end
local function to_os_path(p)
  if IS_WIN and type(p) == "string" then return (p:gsub("/", "\\")) end
  return p
end

local function quote_executable(exe)
  if exe:match('^".*"$') or exe:match("^'.*'$") then return exe end
  if IS_WIN then return '"' .. to_os_path(exe) .. '"' end
  return "'" .. exe:gsub("'", "'\\''") .. "'"
end
-- [OS-IND 4.12] Strip surrounding double/single quotes from an env-supplied
-- executable path: quote_executable (:140) accepts both styles, so the javac
-- probe and any fingerprint code must strip both before spawning.
local function strip_quotes(s)
  return (s:match('^"(.*)"$')) or (s:match("^'(.*)'$")) or s
end
-- [OS-IND 4.6] Quote a filesystem path for interpolation into a shell command
-- line. Windows keeps cmd.exe's double quotes (byte-identical to the old
-- '" .. to_os_path(p) .. "' form -- zero Windows behaviour change); POSIX uses
-- single quotes with '\'' escaping so $, backticks and spaces in cache /
-- working / output paths cannot be expanded or split by /bin/sh. Used by every
-- command builder and by the 4.4 watchdog invocation.
local function q_path(p)
  if IS_WIN then return '"' .. to_os_path(p) .. '"' end
  return "'" .. (p:gsub("'", "'\\''")) .. "'"
end
local function trim_end(s)  return (s:gsub("%s+$", "")) end
local function crlf_to_lf(s) return (s:gsub("\r\n", "\n")) end

local function replace_plain(s, from, to)           -- literal (non-pattern) replace-all
  local out, pos = {}, 1
  while true do
    local a, b = s:find(from, pos, true)
    if not a then break end
    out[#out + 1] = s:sub(pos, a - 1); out[#out + 1] = to; pos = b + 1
  end
  out[#out + 1] = s:sub(pos)
  return table.concat(out)
end

local function first_lines(txt, n)
  n = tonumber(n)
  if not n or n < 1 then return txt end
  local keep, count = {}, 0
  for line in (txt .. "\n"):gmatch("(.-)\n") do
    count = count + 1
    if count <= n then keep[#keep + 1] = line end
  end
  if count <= n then return txt end
  keep[#keep + 1] = string.format("... (%d more lines)", count - n)
  return table.concat(keep, "\n")
end

local function last_lines(txt, n)
  local all = {}
  for line in (txt .. "\n"):gmatch("(.-)\n") do all[#all + 1] = line end
  if #all <= n then return txt end
  local keep = { string.format("... (%d earlier lines omitted)", #all - n) }
  for i = #all - n + 1, #all do keep[#keep + 1] = all[i] end
  return table.concat(keep, "\n")
end

-- [OS-IND 4.7] Cache-dir resolution. "" counts as UNSET (the Lua truthiness
-- trap: the old `os.getenv("TEMP") or ...` chain produced "/md2pdf_cache"
-- when TEMP was an empty string). POSIX prefers XDG_CACHE_HOME / HOME/.cache
-- over /tmp because C/C++ fences COMPILE AND EXECUTE binaries inside
-- CACHE_DIR (noexec /tmp would break them); Windows adds TMP. The launcher
-- should still export an absolute MD2PDF_CACHE (compile.bat:75 pattern).
local function env_set(name)
  local v = os.getenv(name)
  return (v and v ~= "") and v or nil
end
local CACHE_DIR = env_set("MD2PDF_CACHE")
if not CACHE_DIR then
  if IS_WIN then
    CACHE_DIR = (env_set("TEMP") or env_set("TMP") or ".") .. "/md2pdf_cache"
  else
    -- Prefer home/XDG over /tmp: /tmp may be mounted noexec, and C/C++ fences
    -- compile and execute their binaries inside CACHE_DIR (see c_command/cpp_command).
    CACHE_DIR = (env_set("XDG_CACHE_HOME") and env_set("XDG_CACHE_HOME") .. "/md2pdf")
      or (env_set("HOME") and env_set("HOME") .. "/.cache/md2pdf")
      or (env_set("TMPDIR") and env_set("TMPDIR") .. "/md2pdf_cache")
      or "/tmp/md2pdf_cache"
  end
end
CACHE_DIR = slash(CACHE_DIR):gsub("/+$", "")
pandoc.system.make_directory(CACHE_DIR, true)

-- Bump only when the Lua-side cache FORMAT changes.  A language template change needs no bump:
-- the template's own hash is part of the cache key.
local CACHE_SCHEMA = "rf6"   -- rf6: anim artifacts are inline GIFs (rf5 had to_jshtml .html players)
local CACHE_LIMIT = 200
local CACHE_INDEX = CACHE_DIR .. "/.index"

local function remove_tree(p)
  local ok, entries = pcall(pandoc.system.list_directory, p)
  if ok and entries then
    for _, item in ipairs(entries) do
      remove_tree(p .. "/" .. item)
    end
  end
  os.remove(p)
end

-- every artifact of one block is named  fence_<hash>.<something>  or  fence_<hash>_<something>
local function purge(name)
  local n = #name
  local ok, entries = pcall(pandoc.system.list_directory, CACHE_DIR)
  if not ok or not entries then return end
  for _, f in ipairs(entries) do
    local tail = f:sub(n + 1, n + 1)
    if f:sub(1, n) == name and (tail == "." or tail == "_") then
      remove_tree(CACHE_DIR .. "/" .. f)
    end
  end
end

local function touch_cache(name)
  local entries, seen = {}, {}
  local old = read_file(CACHE_INDEX) or ""
  if old == "" then
    local existing = {}
    for _, file in ipairs(pandoc.system.list_directory(CACHE_DIR)) do
      local item = file:match("^(fence_[%x]+)%.out$")
      if item then existing[#existing+1] = item end
    end
    table.sort(existing)
    for _, item in ipairs(existing) do
      if item ~= name and not seen[item] then entries[#entries+1] = item; seen[item] = true end
    end
  end
  for item in old:gmatch("[^\r\n]+") do
    if item ~= name and item:match("^fence_[%x]+$") and not seen[item] then
      entries[#entries+1] = item
      seen[item] = true
    end
  end
  entries[#entries+1] = name
  if #entries > CACHE_LIMIT then
    local remove = #entries - CACHE_LIMIT
    for i = 1, remove do purge(entries[i]) end
    local kept = {}
    for i = remove + 1, #entries do kept[#kept+1] = entries[i] end
    entries = kept
  end
  write_file(CACHE_INDEX, table.concat(entries, "\n") .. "\n")
end

local IMG_EXT = { png = true, jpg = true, jpeg = true, pdf = true }
local function find_figures(name)
  local found = {}
  for _, f in ipairs(pandoc.system.list_directory(CACHE_DIR)) do
    local n, ext = f:match("^" .. name .. "_(%d+)%.(%w+)$")
    if n and IMG_EXT[ext:lower()] then
      found[#found + 1] = { n = tonumber(n), path = CACHE_DIR .. "/" .. f }
    end
  end
  table.sort(found, function(a, b) return a.n < b.n end)
  local paths = {}
  for i, x in ipairs(found) do paths[i] = x.path end
  return paths
end

-- meta file: one figure path per line; its existence marks a finished, cacheable run
local function read_meta(p)
  local s = read_file(p)
  if not s then return nil end
  local figs = {}
  for line in s:gmatch("[^\r\n]+") do
    if not file_exists(line) then return nil end   -- an image was deleted: entry invalid
    figs[#figs + 1] = line
  end
  return figs
end

-- animation artifacts: <name>_anim_<k>.gif -- the passive auto-playing GIF
-- the atexit hook exports for whiteboard-HTML builds (the interactive window
-- lives in compile.py --serve / serve_live.py, not here).
local function find_anims(name)
  local found = {}
  for _, f in ipairs(pandoc.system.list_directory(CACHE_DIR)) do
    local n = f:match("^" .. name .. "_anim_(%d+)%.gif$")
    if n then
      found[#found + 1] = { n = tonumber(n), path = CACHE_DIR .. "/" .. f }
    end
  end
  table.sort(found, function(a, b) return a.n < b.n end)
  local paths = {}
  for i, x in ipairs(found) do paths[i] = x.path end
  return paths
end

-- anims file: one player path per line. Missing file/entries degrade to "no
-- anims" (a stale PDF-mode cache entry stays valid for its figures).
local function read_anims(p)
  local s = read_file(p)
  if not s then return {} end
  local anims = {}
  for line in s:gmatch("[^\r\n]+") do
    if file_exists(line) then anims[#anims + 1] = line end
  end
  return anims
end

-- explicit deps="a.csv,b.npy": content hash of those files (part of the cache key)
local function deps_key(list)
  if not list then return "" end
  local parts = {}
  for name in list:gmatch("[^,]+") do
    name = name:match("^%s*(.-)%s*$")
    local h = file_hash(name)
    if h then
      parts[#parts + 1] = name .. "=" .. h
    else
      parts[#parts + 1] = name .. "=missing"
      warn("deps file not found: " .. name)
    end
  end
  return table.concat(parts, "\0")
end

-- automatic deps: the file list written by the run is stored together with content hashes
local function save_auto_deps(rawdeps, depsfile)
  local lines = {}
  local s = read_file(rawdeps)
  if s then
    for line in s:gmatch("[^\r\n]+") do
      local h = file_hash(line)
      if h then lines[#lines + 1] = line .. "\t" .. h end
    end
  end
  write_file(depsfile, table.concat(lines, "\n") .. (#lines > 0 and "\n" or ""))
  os.remove(rawdeps)
end

local function auto_deps_ok(depsfile)               -- every recorded file still has its content
  local s = read_file(depsfile)
  if not s then return false end
  for line in s:gmatch("[^\r\n]+") do
    local p, h = line:match("^(.-)\t(.*)$")
    if p and file_hash(p) ~= h then return false end
  end
  return true
end

local function restore_side_effects(manifest)
  local s = read_file(manifest)
  if not s then return false end
  for line in s:gmatch("[^\r\n]+") do
    local target, archive, hash = line:match("^(.-)\t(.-)\t(.*)$")
    local content = archive and read_file(archive)
    if not target or not content or pandoc.sha1(content) ~= hash then return false end
    local current = read_file(target)
    if current and pandoc.sha1(current) ~= hash then return false end
    if not current then
      local parent = target:match("^(.*)[/\\][^/\\]+$")
      local ok = parent and pcall(pandoc.system.list_directory, parent)
      if not ok then
        warn("cached side-effect directory is unavailable (" .. tostring(parent) ..
             "); treating the cache entry as stale")
        return false
      end
    end
  end
  for line in s:gmatch("[^\r\n]+") do
    local target, archive = line:match("^(.-)\t(.-)\t")
    if target and not file_exists(target) then write_file(target, read_file(archive)) end
  end
  return true
end

-- --------------------------- 2. language registry ---------------------------
local LANGS = {}

local function lua_quote(p) return string.format("%q", p) end

local function register(spec)
  assert(spec.id and spec.names, "register: id and names are required")
  if not spec.render then                          -- executable language: validate the entry
    assert(spec.exe_env and spec.exe_default and spec.ext and spec.template,
           "register(" .. spec.id .. "): exe_env, exe_default, ext and template are required")
    spec.quote = spec.quote or lua_quote
    spec.label = spec.label or spec.id
    local fp_src = spec.fp_source or (type(spec.template) == "string" and spec.template or (spec.id .. "_v1"))
    spec.fp    = pandoc.sha1(fp_src)        -- template change => automatic cache miss
  end
  for _, n in ipairs(spec.names) do LANGS[n:lower()] = spec end
end

-- ---- python -----------------------------------------------------------------
local PY_TEMPLATE = [=[
import os, sys, itertools, atexit, traceback, shutil, hashlib
sys.dont_write_bytecode = True           # no __pycache__ in the notes folder
sys.path.insert(0, os.getcwd())          # the script lives in the cache; keep local imports working
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8") # captured text is read back as UTF-8
    except Exception:
        pass

_CODE   = os.path.abspath(@@CODE@@)
_PREFIX = os.path.abspath(@@PREFIX@@)
_DEPS   = os.path.abspath(@@DEPS@@)
_WRITES = os.path.abspath(@@WRITES@@)
_CAPTURE_FIGURES = @@FIGURES@@
# Whiteboard-HTML build flag (part of the cache hash): PDF-only runs skip the
# expensive GIF export and keep just the poster frame.
_IS_HTML = @@ISHTML@@

# ---- automatic dependency tracking: files READ by the block ----
_CWD = os.path.normcase(os.path.realpath(os.getcwd()))
_CACHE_PREFIX = os.path.normcase(os.path.realpath(_PREFIX))
_skip_paths = {sys.prefix, sys.base_prefix, sys.exec_prefix, sys.base_exec_prefix}
try:
    import site
    _skip_paths.add(site.getusersitepackages())
    _skip_paths.update(site.getsitepackages())
except Exception:
    pass
_SKIP = [os.path.normcase(os.path.realpath(_p)) for _p in _skip_paths if _p]
_deps = set()
_written = set()
_DATA_EXT = (".csv", ".tsv", ".txt", ".json", ".xlsx", ".xls", ".npy", ".npz",
             ".parquet", ".feather", ".pkl", ".pickle", ".h5", ".hdf5", ".dat",
             ".xml", ".yaml", ".yml", ".mat", ".sav", ".dta", ".py", ".rds", ".rdata", ".sas7bdat", ".db", ".sqlite", ".sqlite3")

def _audit(_ev, _args):
    if _ev != "open":
        return
    try:
        _p, _mode, _flags = _args
        if not isinstance(_p, (str, bytes, os.PathLike)):
            return                                     # file descriptor, not a path
        if _mode is None:
            _w = (_flags or 0) & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC)
        else:
            _w = any(_c in _mode for _c in "wax+")
        _full = os.path.realpath(os.path.abspath(os.fsdecode(_p)))
        _n = os.path.normcase(_full)
        # [OS-IND 4.9] Only rewrite \ -> / in dep/write keys on Windows; on POSIX a
        # literal backslash is a valid filename character and must survive byte-exact
        # (the _write_deps os.sep restore below is a no-op on POSIX, so no change needed there).
        _key = _n.replace("\\", "/") if os.sep == "\\" else _n
        if (_n == _CACHE_PREFIX or _n.startswith(_CACHE_PREFIX + "_")
            or _n.startswith(_CACHE_PREFIX + ".")):
            return                                     # this block's own cache artifacts
        if _w:
            _written.add(_key)
            return                                     # files written by this run are outputs
        if _key in _written:
            return                                     # do not track reads of our own outputs
        if "__pycache__" in _n or _n.endswith((".pyc", ".pyo")):
            return
        if any(_n.startswith(_s + os.sep) for _s in _SKIP):
            return                                     # python install / venv / site-packages
        if "matplotlib" in _n:
            return                                     # matplotlib's own config/cache
        if not _n.startswith(_CWD + os.sep) and not _n.lower().endswith(_DATA_EXT):
            return                                     # outside the notes folder: data files only
        if os.path.isfile(_full):
            _deps.add(_key)
    except Exception:
        pass

try:
    sys.addaudithook(_audit)
except AttributeError:
    pass                                               # Python < 3.8: no auto-tracking

def _write_deps():
    with open(_DEPS, "w", encoding="utf-8") as _f:
        for _p in sorted(_deps - _written):
            _f.write(_p + "\n")
    _manifest = []
    _cwd_prefix = _CWD + os.sep
    for _p in sorted(_written):
        _target = os.path.normcase(os.path.realpath(_p.replace("/", os.sep)))
        if not _target.startswith(_cwd_prefix) or not os.path.isfile(_target):
            continue
        _digest = hashlib.sha1()
        with open(_target, "rb") as _source:
            while True:
                _chunk = _source.read(1024 * 1024)
                if not _chunk:
                    break
                _digest.update(_chunk)
        _archive = _PREFIX + "_sidefx_" + str(len(_manifest) + 1)
        shutil.copyfile(_target, _archive)
        _manifest.append(_target + "\t" + _archive + "\t" + _digest.hexdigest())
    with open(_WRITES, "w", encoding="utf-8") as _f:
        _f.write("\n".join(_manifest) + ("\n" if _manifest else ""))

atexit.register(_write_deps)

# ---- lazy figure capture (matplotlib) ----
# Eagerly importing matplotlib.pyplot on EVERY Python fence -- even plain
# print("hello") or the checkS containment probe -- triggers a full system font
# scan to build fontlist-*.json on the first cache miss (frequently >30s on a
# TeX Live + DejaVu/Noto/CJK host), killing the fence under the 30s watchdog
# before user code can even run. Defer the entire import + patch until user code
# actually imports matplotlib, via a tiny sys.meta_path finder. Plain fences
# then start in ~30 ms and cannot be killed by an unrelated font scan.
_HAVE_MPL = False

def _install_mpl():
    global _HAVE_MPL
    if _HAVE_MPL:
        return
    try:
        import matplotlib
        matplotlib.use("Agg")                           # before pyplot initializes
        from matplotlib.figure import Figure
    except ImportError:
        return                                          # matplotlib is optional

    _HAVE_MPL = True
    _cnt = itertools.count(1)
    _orig = Figure.savefig
    _FIG_EXT = (".png", ".jpg", ".jpeg", ".pdf")

    def _has_content(fig):
        return bool(fig.axes or fig.texts or fig.images or fig.artists or fig.patches)

    def _sv(self, fname, *a, **k):
        r = _orig(self, fname, *a, **k)                # exactly what plain Python does: the user's own file is written
        self._md2pdf_saved = True
        if _CAPTURE_FIGURES and isinstance(fname, (str, os.PathLike)) and _has_content(self):
            ext = os.path.splitext(os.fspath(fname))[1].lower()
            kk = dict(k)
            if ext not in _FIG_EXT:                    # svg / eps / ... : LaTeX cannot include them
                ext = ".png"
            kk.pop("format", None)
            try:
                _orig(self, f"{_PREFIX}_{next(_cnt)}{ext}", *a, **kk)   # extra copy for the PDF
            except Exception as _e:
                print("[code-fence-runner] could not capture figure for the PDF:", _e, file=sys.stderr)
        return r

    Figure.savefig = _sv

    # ---- animation capture (FuncAnimation / ArtistAnimation) ----
    # Strong refs here also RESCUE animations the user never assigned to a
    # variable: mpl keeps only weakrefs, so an unassigned FuncAnimation would
    # be garbage-collected before _flush() ever sees it.
    _anims = []
    _acnt = itertools.count(1)
    try:
        from matplotlib.animation import Animation
        _ani_init = Animation.__init__

        def _ani_init_hook(self, *a, **k):
            r = _ani_init(self, *a, **k)
            _anims.append(self)
            return r

        Animation.__init__ = _ani_init_hook
    except ImportError:
        pass                                            # ancient mpl: figures still work

    def _flush():                                      # figures nobody saved: capture, then close
        # Import pyplot only at exit -- during find_spec("matplotlib.pyplot") it
        # is still being imported by user code, so importing it here would
        # recurse and hit a partially initialized matplotlib module.
        import matplotlib.pyplot as plt
        # Animations FIRST: poster frame for the PDF, inline auto-playing GIF
        # for the whiteboard-HTML build (_IS_HTML; PDF-only runs skip the GIF).
        for _ani in _anims:
            if not _CAPTURE_FIGURES:
                continue
            # mpl's Animation stores the figure as _fig (NOT .fig -- probe-verified 3.10)
            _fig = getattr(_ani, "_fig", None)
            if _fig is None:
                continue
            try:
                # Draw frame 0 so the poster shows the wave, not an empty box
                # (Agg never draws until asked). Private API -- guarded.
                _ani._init_draw()
                _ani._draw_frame(0)
            except Exception:
                pass
            if not getattr(_fig, "_md2pdf_saved", False) and _has_content(_fig):
                try:
                    _orig(_fig, f"{_PREFIX}_{next(_cnt)}.png", bbox_inches="tight")
                    _fig._md2pdf_saved = True           # figure loop below: no double capture
                except Exception as _e:
                    print("[code-fence-runner] could not capture animation poster:", _e, file=sys.stderr)
            if _IS_HTML:
                try:
                    # Inline auto-playing GIF on the MAIN PAGE (no player tab,
                    # no blob): PillowWriter needs no ffmpeg.
                    from matplotlib.animation import PillowWriter
                    _fps = 10
                    try:
                        if _ani.interval:
                            _fps = max(1, min(50, round(1000.0 / _ani.interval)))
                    except Exception:
                        pass
                    # Open-ended animations (frames=None, e.g. widget-driven
                    # ones) have _save_count=None -> new_saved_frame_seq() is
                    # INFINITE on mpl 3.10, so ani.save() would run until the
                    # 30s watchdog kills the fence (probe-verified). Bound
                    # those to 40 frames; finite-frame animations keep theirs.
                    if getattr(_ani, "_save_count", None) is None:
                        _ani._save_count = 40
                    _k = next(_acnt)
                    # Budgeted frame dump -> passive GIF assembly. Heavy
                    # interactive scenes (dozens of artists, slow draws) can
                    # blow the 30s watchdog on a full PillowWriter encode
                    # alone (probe: the case10 physics fence), so frames are
                    # captured under a 15s budget (>=2 frames minimum) and
                    # the GIF is assembled from them with Pillow -- no second
                    # render pass. When the dump fails, fall back to the
                    # classic ani.save() encode below. The GIF is the PASSIVE
                    # auto-playing representation (no controls); the fully
                    # interactive window lives in compile.py --serve
                    # (serve_live.py) only. No tight bbox per frame: a moving
                    # plot would change the crop.
                    import time as _time
                    # The poster capture above drew frame 0 into _save_seq
                    # (cache_frame_data=True), and new_saved_frame_seq()
                    # prefers that stale one-entry cache over regenerating
                    # (probe-verified: 1 frame instead of 60). Reset it so
                    # the dump regenerates the real sequence.
                    if hasattr(_ani, "_save_seq"):
                        _ani._save_seq = []
                    _t0 = _time.monotonic()
                    _n = 0
                    try:
                        for _fd in itertools.islice(_ani.new_saved_frame_seq(), 60):
                            _ani._draw_frame(_fd)
                            _orig(_fig, f"{_PREFIX}_anim_{_k}_{_n:03d}.png")
                            _n += 1
                            if _n >= 2 and _time.monotonic() - _t0 > 15.0:
                                break
                        if _n >= 2:
                            # Assemble the GIF from the dumped frames
                            # (probe-verified recipe: RGB -> P on save).
                            from PIL import Image
                            _gif = f"{_PREFIX}_anim_{_k}.gif"
                            _imgs = []
                            for _i in range(_n):
                                # close() releases the Windows file handle so
                                # the cleanup os.remove below cannot hit a
                                # sharing violation (leftover-frame probe).
                                _src = Image.open(f"{_PREFIX}_anim_{_k}_{_i:03d}.png")
                                _imgs.append(_src.convert("RGB"))
                                _src.close()
                            _imgs[0].save(_gif, save_all=True, append_images=_imgs[1:],
                                          duration=max(20, int(1000 / _fps)), loop=0)
                            del _imgs
                            for _i in range(_n):
                                try:
                                    os.remove(f"{_PREFIX}_anim_{_k}_{_i:03d}.png")
                                except OSError:
                                    pass
                            if os.path.getsize(_gif) > 5 * 1024 * 1024:
                                print("[code-fence-runner] animation GIF is large ("
                                      + str(os.path.getsize(_gif) // (1024 * 1024))
                                      + " MB); consider fewer frames", file=sys.stderr)
                        else:
                            _n = 0
                    except Exception as _e2:
                        _n = 0
                        print("[code-fence-runner] could not dump animation frames:",
                              _e2, file=sys.stderr)
                    if _n == 0:
                        try:
                            if hasattr(_ani, "_save_seq"):
                                _ani._save_seq = []   # partial dump frames
                            _gif = f"{_PREFIX}_anim_{_k}.gif"
                            # NOTE: PillowWriter is NOT a context manager (mpl 3.10
                            # probe) -- pass the writer instance straight to save().
                            _ani.save(_gif, writer=PillowWriter(fps=_fps))
                            if os.path.getsize(_gif) > 5 * 1024 * 1024:
                                print("[code-fence-runner] animation GIF is large ("
                                      + str(os.path.getsize(_gif) // (1024 * 1024))
                                      + " MB); consider fewer frames", file=sys.stderr)
                        except Exception as _e:
                            print("[code-fence-runner] could not build animation GIF:", _e, file=sys.stderr)
                except Exception as _e:
                    print("[code-fence-runner] could not build animation GIF:", _e, file=sys.stderr)
        for _num in list(plt.get_fignums()):
            _fig = plt.figure(_num)
            if _CAPTURE_FIGURES and not getattr(_fig, "_md2pdf_saved", False) and _has_content(_fig):
                _orig(_fig, f"{_PREFIX}_{next(_cnt)}.png", bbox_inches="tight")
            plt.close(_fig)

    atexit.register(_flush)

class _MplImportHook:
    """Install Agg + savefig/animation capture just before user code imports
    pyplot OR animation (animation-only code must get the patches too)."""
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "matplotlib.pyplot" or fullname.startswith("matplotlib.pyplot.") \
                or fullname == "matplotlib.animation" or fullname.startswith("matplotlib.animation."):
            sys.meta_path.remove(self)                  # avoid recursion, install once
            _install_mpl()
        return None                                     # let normal import machinery proceed

sys.meta_path.insert(0, _MplImportHook())

# ---- run the user's code exactly like a script (own file => correct line numbers) ----
def _main():
    try:
        with open(_CODE, "r", encoding="utf-8") as _source:
            _code = _source.read()
        _globals = {
            "__name__": "__main__",
            "__file__": os.path.join(os.getcwd(), "__md2pdf_block__.py"),
            "__package__": None,
        }
        exec(compile(_code, _CODE, "exec"), _globals)
    except SystemExit:
        raise
    except BaseException as _e:
        _tb = _e.__traceback__
        while _tb is not None and _tb.tb_frame.f_code.co_filename != _CODE:
            _tb = _tb.tb_next                          # hide this wrapper's own frames
        traceback.print_exception(type(_e), _e, _tb)
        sys.exit(1)

_main()
]=]

register{
  id = "python", label = "Python", names = { "python", "py", "python3", "py3" },
  -- [OS-IND 4.1] non-Windows default is python3: modern distros ship only
  -- python3, and a bare "python" default dies there with exit 127.
  exe_env = "PYTHON", exe_default = IS_WIN and "py" or "python3", ext = "py",
  auto_deps = true,
  template = PY_TEMPLATE,
}

-- ---- C ----------------------------------------------------------------------
local function has_c_main(code)
  return code:find("[%s\n]main%s*%(") ~= nil or code:find("^main%s*%(") ~= nil
end

local function c_template(code, codef, prefix)
  if has_c_main(code) then
    return code
  end
  return [[#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int main(int argc, char **argv) {
#line 1 "code"
]] .. code .. [[

    return 0;
}
]]
end

local function c_command(exe, script, out, err, prefix, text)
  local bin = prefix .. (IS_WIN and "_bin.exe" or "_bin")
  local comp = quote_executable(exe) .. ' -O2 -o ' .. quote_executable(bin) .. ' ' .. quote_executable(script) .. ' -lm'
  local run = quote_executable(bin)
  -- [OS-IND 4.6] q_path (not '"..to_os_path.."' double quotes): POSIX-safe.
  -- The binary is compiled AND executed inside CACHE_DIR -- see 4.7's noexec note.
  return comp .. ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err) .. ' && ' ..
         run .. ' < ' .. NULL_DEV .. ' >> ' .. q_path(out) .. ' 2>> ' .. q_path(err)
end

register{
  id = "c", label = "C", names = { "c" },
  exe_env = "C_COMPILER", exe_default = "gcc", ext = "c",
  template = c_template,
  fp_source = "c_template_v1",
  command = c_command,
  cleanup = function(prefix)
    local bin = prefix .. (IS_WIN and "_bin.exe" or "_bin")
    os.remove(bin)
  end,
}

-- ---- C++ --------------------------------------------------------------------
local function has_cpp_main(code)
  return code:find("[%s\n]main%s*%(") ~= nil or code:find("^main%s*%(") ~= nil
end

local function cpp_template(code, codef, prefix)
  if has_cpp_main(code) then
    return code
  end
  return [[#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cmath>

int main(int argc, char **argv) {
#line 1 "code"
]] .. code .. [[

    return 0;
}
]]
end

local function cpp_command(exe, script, out, err, prefix, text)
  local bin = prefix .. (IS_WIN and "_bin.exe" or "_bin")
  local comp = quote_executable(exe) .. ' -O2 -std=c++17 -o ' .. quote_executable(bin) .. ' ' .. quote_executable(script)
  local run = quote_executable(bin)
  -- [OS-IND 4.6] q_path (not '"..to_os_path.."' double quotes): POSIX-safe.
  return comp .. ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err) .. ' && ' ..
         run .. ' < ' .. NULL_DEV .. ' >> ' .. q_path(out) .. ' 2>> ' .. q_path(err)
end

register{
  id = "cpp", label = "C++", names = { "cpp", "c++", "cxx", "cc" },
  exe_env = "CPP_COMPILER", exe_default = "g++", ext = "cpp",
  template = cpp_template,
  fp_source = "cpp_template_v1",
  command = cpp_command,
  cleanup = function(prefix)
    local bin = prefix .. (IS_WIN and "_bin.exe" or "_bin")
    os.remove(bin)
  end,
}

-- ---- Java -------------------------------------------------------------------
local function detect_java_class(code)
  local name = code:match("public%s+class%s+([%a_][%w_]*)")
            or code:match("[%s\n]class%s+([%a_][%w_]*)")
            or code:match("^class%s+([%a_][%w_]*)")
  return name
end

local function has_java_main(code)
  return code:find("public%s+static%s+void%s+main") ~= nil
end

local function java_template(code, codef, prefix)
  if has_java_main(code) then
    return code
  end
  return [[import java.util.*;
import java.io.*;
import java.math.*;

public class Main {
    public static void main(String[] args) throws Exception {
]] .. code .. [[

    }
}
]]
end

local function java_script_file(prefix, code)
  local class_name = has_java_main(code) and (detect_java_class(code) or "Main") or "Main"
  local java_dir = prefix .. "_java"
  pandoc.system.make_directory(java_dir, true)
  return java_dir .. "/" .. class_name .. ".java"
end

local function java_command(exe, script, out, err, prefix, text)
  local class_name = has_java_main(text) and (detect_java_class(text) or "Main") or "Main"
  local java_dir = prefix .. "_java"
  local javac_env = os.getenv("JAVAC_COMPILER")
  local javac = (javac_env and javac_env ~= "") and javac_env or "javac"
  -- [OS-IND 4.2] The old probe `os.execute(... where/which ... ) == 0` NEVER
  -- matched in Lua 5.4 (success returns true,"exit",0), so has_javac was false
  -- on EVERY platform and Java fences silently used source-launch mode.
  -- pandoc.pipe raises on a missing executable or a non-zero exit;
  -- `javac -version` exits 0 on every JDK (the version text may go to stderr
  -- on JDK 8 -- pandoc.pipe forwards child stderr, so it is harmless console
  -- noise). No shell, no where/which/command -v. NOTE: once this probe works,
  -- Windows switches to javac+-cp for the first time -- run the Java
  -- regression (verify_os_independence.py check 4).
  local has_javac = pcall(pandoc.pipe, strip_quotes(javac), { "-version" }, "")
      or file_exists(javac) or file_exists(javac .. ".exe")
  if has_javac then
    local comp = quote_executable(javac) .. ' -d ' .. q_path(java_dir) .. ' ' .. quote_executable(script)
    local run = quote_executable(exe) .. ' -cp ' .. q_path(java_dir) .. ' ' .. class_name
    return comp .. ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err) .. ' && ' ..
           run .. ' < ' .. NULL_DEV .. ' >> ' .. q_path(out) .. ' 2>> ' .. q_path(err)
  else
    return quote_executable(exe) .. ' ' .. quote_executable(script) ..
           ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err)
  end
end

register{
  id = "java", label = "Java", names = { "java" },
  exe_env = "JAVA_RUNNER", exe_default = "java", ext = "java",
  template = java_template,
  fp_source = "java_template_v1",
  script_file = java_script_file,
  command = java_command,
  cleanup = function(prefix, code)
    local java_dir = prefix .. "_java"
    remove_tree(java_dir)
  end,
}

-- ---- Mermaid (rendered diagram) --------------------------------------------
local function mermaid_template(code)
  return code
end

local function mermaid_command(exe, script, out, err, prefix, text)
  local fig = prefix .. "_1.pdf"
  -- [OS-IND 4.6] q_path-quoted figure/output paths (POSIX-safe).
  -- Container/CI caveat (report 4.14/X.3): mmdc's headless Chromium needs
  -- --no-sandbox in Docker/GHA; mermaid_command has no -p hook yet.
  return quote_executable(exe) .. ' -i ' .. quote_executable(script) .. ' -o ' .. q_path(fig) .. ' -b transparent' ..
         ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err)
end

register{
  id = "mermaid", label = "Mermaid", names = { "mermaid", "mmd" },
  exe_env = "MERMAID_CLI", exe_default = IS_WIN and "mmdc.cmd" or "mmdc", ext = "mmd",
  template = mermaid_template,
  fp_source = "mermaid_template_v1",
  is_diagram = true,
  command = mermaid_command,
}

-- ---- svg (raw SVG code -> figure; attributes exactly like the mermaid fence) --
-- The fence body IS the SVG source: no scaffolding, no external diagram engine.
-- A small python helper (svglib + reportlab -- pure pip, identical behaviour on
-- all four OSes) turns it into the same <prefix>_1.pdf figure mermaid produces,
-- so caching, \includegraphics embedding (width/caption/...) and the whiteboard
-- HTML path behave identically to mermaid. Missing python/svglib degrades to a
-- code listing via precheck -- never a broken build.
-- (cairosvg was rejected for this: its cairocffi binding needs a SYSTEM
-- libcairo-2.dll on Windows, which no pip package bundles -- probe-verified.)
local function svg_template(code)
  return code
end

-- The helper is written into CACHE_DIR (created at filter load, line ~229) on
-- first use -- same pattern as the timeout watchdog below.
local SVG_HELPER = CACHE_DIR .. "/md2pdf_svg2pdf.py"
local SVG2PDF_SRC = [[
# md2pdf svg fence converter: <in.svg> <out.pdf> -- written by code-fence-runner.lua.
import sys
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF

drawing = svg2rlg(sys.argv[1])
if drawing is None:
    sys.exit("svglib could not parse the SVG input")
renderPDF.drawToFile(drawing, sys.argv[2])
]]

local function svg_command(exe, script, out, err, prefix, text)
  local fig = prefix .. "_1.pdf"
  return quote_executable(exe) .. ' ' .. q_path(SVG_HELPER) .. ' ' .. q_path(script) .. ' ' .. q_path(fig) ..
         ' < ' .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err)
end

-- The svg fence runs its converter under the same interpreter as the python
-- fence (PYTHON env override, same default). Keep in sync with exe_default.
local function svg_python()
  local e = os.getenv("PYTHON")
  if not e or e == "" then e = IS_WIN and "py" or "python3" end
  return e
end

-- Shell-free PATH probe for the precheck (the command shell resolves PATHEXT
-- itself; the probe must not depend on that).
local function exe_resolvable(name)
  if name:find("[/\\]") then return file_exists(name) end
  local sep = IS_WIN and ";" or ":"
  local candidates = { name }
  if IS_WIN then
    for _, e in ipairs({ ".exe", ".cmd", ".bat", ".com" }) do
      candidates[#candidates + 1] = name .. e
    end
  end
  for dir in (os.getenv("PATH") or ""):gmatch("[^" .. sep .. "]+") do
    for _, c in ipairs(candidates) do
      if file_exists(dir .. "/" .. c) then return true end
    end
  end
  return false
end

register{
  id = "svg", label = "SVG", names = { "svg" },
  exe_env = "PYTHON", exe_default = IS_WIN and "py" or "python3", ext = "svg",
  template = svg_template,
  fp_source = "svg_template_v1",
  is_diagram = true,
  command = svg_command,
  -- Whiteboard HTML: embed the RAW svg (data-URI <img> after pandoc
  -- --embed-resources) so SMIL/CSS animations play in the browser; skip the
  -- converter and the cache entirely in that mode (render() handles it).
  inline_wb = true,
  precheck = function()
    local e = svg_python()
    if not exe_resolvable(e) then
      warn("Python (" .. e .. ") not found -- rendering svg block as source. "
           .. "Install svglib+reportlab: pip install svglib reportlab")
      return false
    end
    -- Converter self-test under that interpreter; (re)write the helper.
    local ok = pcall(pandoc.pipe, e, { "-c", "import svglib" }, "")
    if not ok or not pcall(write_file, SVG_HELPER, SVG2PDF_SRC) then
      warn("svglib not importable under " .. e .. " -- rendering svg block as source. "
           .. "Install with: pip install svglib reportlab")
      return false
    end
    return true
  end,
}

-- ---- latex / tex (rendered, not executed) --------------------------------------
-- Template scaffolding macros that cannot safely execute in the document body.
-- If a latex/tex code fence redefines them, it is treated as a code listing (run=false).
local SCAFFOLDING_MACROS = {
  maketitle = true,
  tableofcontents = true,
  title = true,
  author = true,
  date = true,
  ["@title"] = true,
  ["@author"] = true,
  ["@date"] = true,
}

local function has_scaffolding_redefinition(text)
  for name in pairs(SCAFFOLDING_MACROS) do
    local pat_name = name:gsub("([%^%$%(%)%%%.%[%]%*%+%-%?])", "%%%1")
    if text:match("\\re?newcommand%*?%s*{?%s*\\" .. pat_name .. "%f[%A]") or
       text:match("\\[gedx]?def%s*\\" .. pat_name .. "%f[%A]") or
       text:match("\\let%s*\\" .. pat_name .. "%f[%A]") or
       text:match("\\providecommand%*?%s*{?%s*\\" .. pat_name .. "%f[%A]") or
       text:match("\\DeclareRobustCommand%*?%s*{?%s*\\" .. pat_name .. "%f[%A]") then
      return name
    end
  end
  return nil
end

local TEMPLATE_PROTECTED_MACROS = {
  maketitle = true, tableofcontents = true, title = true, author = true, date = true,
  ["@title"] = true, ["@author"] = true, ["@date"] = true,
}

local function skip_space(text, pos)
  while pos <= #text and text:sub(pos, pos):match("%s") do pos = pos + 1 end
  return pos
end

local function balanced_end(text, pos, open, close)
  if text:sub(pos, pos) ~= open then return nil end
  local depth, i = 0, pos
  while i <= #text do
    local ch = text:sub(i, i)
    if ch == "\\" then
      i = i + 2
    elseif ch == "%" then
      local newline = text:find("\n", i, true)
      i = newline and (newline + 1) or (#text + 1)
    else
      if ch == open then depth = depth + 1
      elseif ch == close then
        depth = depth - 1
        if depth == 0 then return i end
      end
      i = i + 1
    end
  end
  return nil
end

local function read_control_word(text, pos)
  if text:sub(pos, pos) ~= "\\" then return nil end
  local word = text:sub(pos + 1):match("^([%a@]+)")
  if word then return word, pos + #word + 1 end
  return text:sub(pos + 1, pos + 1), pos + 2
end

local function read_macro_target(text, pos)
  pos = skip_space(text, pos)
  local finish = balanced_end(text, pos, "{", "}")
  if finish then
    local raw = text:sub(pos + 1, finish - 1):match("^%s*(.-)%s*$")
    if raw and raw:sub(1, 1) == "\\" then raw = raw:sub(2) end
    local target = raw and raw:match("^([%a@]+)$")
    return target, finish + 1
  end
  local target, after = read_control_word(text, pos)
  return target, after
end

local function read_tex_group(text, pos, open, close)
  pos = skip_space(text, pos)
  local finish = balanced_end(text, pos, open, close)
  if not finish then return nil end
  return text:sub(pos + 1, finish - 1), finish + 1
end

local function skip_optional_arg(text, pos)
  pos = skip_space(text, pos)
  local finish = balanced_end(text, pos, "[", "]")
  return finish and (finish + 1) or pos
end

local SIMPLE_MACRO_DEFINITIONS = {
  newcommand = true, renewcommand = true, providecommand = true,
  DeclareRobustCommand = true, DeclareMathOperator = true,
  newfontfamily = true, renewfontfamily = true,
  newfontface = true, renewfontface = true,
}

local XPARSE_MACRO_DEFINITIONS = {
  NewDocumentCommand = true, RenewDocumentCommand = true,
  ProvideDocumentCommand = true, DeclareDocumentCommand = true,
}

local XPARSE_ENVIRONMENT_DEFINITIONS = {
  NewDocumentEnvironment = true, RenewDocumentEnvironment = true,
  ProvideDocumentEnvironment = true, DeclareDocumentEnvironment = true,
}

local function template_definition(text, command, after_command)
  local pos = skip_space(text, after_command)
  if command == "DeclarePairedDelimiter" then
    if text:sub(pos, pos) == "*" then pos = skip_space(text, pos + 1) end
    local target, after_target = read_macro_target(text, pos)
    if not target then return nil end
    local _, after_left = read_tex_group(text, after_target, "{", "}")
    local after_right
    if after_left then _, after_right = read_tex_group(text, after_left, "{", "}") end
    return after_right and "commands", target, after_right and (after_right - 1)
  elseif SIMPLE_MACRO_DEFINITIONS[command] then
    if text:sub(pos, pos) == "*" then pos = skip_space(text, pos + 1) end
    local target, after_target = read_macro_target(text, pos)
    if not target then return nil end
    local i = skip_optional_arg(text, after_target)
    i = skip_optional_arg(text, i)
    i = skip_space(text, i)
    local finish = balanced_end(text, i, "{", "}")
    if finish and (command == "newfontfamily" or command == "renewfontfamily"
        or command == "newfontface" or command == "renewfontface") then
      local trailing_option = balanced_end(text, skip_space(text, finish + 1), "[", "]")
      if trailing_option then finish = trailing_option end
    end
    return finish and "commands", target, finish
  elseif XPARSE_MACRO_DEFINITIONS[command] then
    local target, after_target = read_macro_target(text, pos)
    if not target then return nil end
    local signature, after_signature = read_tex_group(text, after_target, "{", "}")
    if not signature then return nil end
    local body_start = skip_space(text, after_signature)
    local finish = balanced_end(text, body_start, "{", "}")
    return finish and "commands", target, finish
  elseif command == "def" or command == "gdef" or command == "edef" or command == "xdef" then
    local target, after_target = read_macro_target(text, pos)
    if not target then return nil end
    local body_start = text:find("{", after_target, true)
    local finish = body_start and balanced_end(text, body_start, "{", "}")
    return finish and "commands", target, finish
  elseif command == "let" then
    local target, after_target = read_macro_target(text, pos)
    if not target then return nil end
    local value_start = skip_space(text, after_target)
    if text:sub(value_start, value_start) == "=" then value_start = value_start + 1 end
    local _, finish = read_control_word(text, skip_space(text, value_start))
    return finish and "commands", target, finish and (finish - 1)
  elseif command == "newtheorem" then
    if text:sub(pos, pos) == "*" then pos = skip_space(text, pos + 1) end
    local name, after_name = read_tex_group(text, pos, "{", "}")
    if not name then return nil end
    local i = skip_optional_arg(text, after_name)
    local _, after_title = read_tex_group(text, i, "{", "}")
    return after_title and "environments", name:match("^%s*(.-)%s*$"), after_title and (after_title - 1)
  elseif command == "newenvironment" or command == "renewenvironment" then
    local name, after_name = read_tex_group(text, pos, "{", "}")
    if not name then return nil end
    local i = skip_optional_arg(text, after_name)
    i = skip_optional_arg(text, i)
    local _, after_begin = read_tex_group(text, i, "{", "}")
    local after_end
    if after_begin then _, after_end = read_tex_group(text, after_begin, "{", "}") end
    return after_end and "environments", name:match("^%s*(.-)%s*$"), after_end and (after_end - 1)
  elseif XPARSE_ENVIRONMENT_DEFINITIONS[command] then
    local name, after_name = read_tex_group(text, pos, "{", "}")
    if not name then return nil end
    local _, after_signature = read_tex_group(text, after_name, "{", "}")
    local after_begin, after_end
    if after_signature then _, after_begin = read_tex_group(text, after_signature, "{", "}") end
    if after_begin then _, after_end = read_tex_group(text, after_begin, "{", "}") end
    return after_end and "environments", name:match("^%s*(.-)%s*$"), after_end and (after_end - 1)
  elseif command == "newlength" then
    local target, finish = read_macro_target(text, pos)
    return target and "commands", target, finish and (finish - 1)
  elseif command == "newcounter" then
    local name, finish = read_tex_group(text, pos, "{", "}")
    local after = finish and skip_optional_arg(text, finish)
    return name and "counters", name:match("^%s*(.-)%s*$"), after and (after - 1)
  elseif command == "newtoggle" then
    local name, finish = read_tex_group(text, pos, "{", "}")
    return name and "toggles", name:match("^%s*(.-)%s*$"), finish and (finish - 1)
  elseif command == "newunicodechar" then
    local character, after_character = read_tex_group(text, pos, "{", "}")
    if not character then return nil end
    local _, after_definition = read_tex_group(text, after_character, "{", "}")
    return after_definition and "unicode", character, after_definition and (after_definition - 1)
  elseif command == "newif" or command == "newdimen" or command == "newskip" or command == "newcount"
      or command == "newbox" or command == "newtoks" or command == "newread"
      or command == "newwrite" or command == "newfam" or command == "newinsert" then
    local target, finish = read_macro_target(text, pos)
    return target and "commands", target, finish and (finish - 1)
  end
  return nil
end

local function scaffold_definition_end(text, pos, command, after_command)
  local target, after_target = read_macro_target(text, after_command)
  if not target or not TEMPLATE_PROTECTED_MACROS[target] then return nil end

  if command == "let" then
    local i = skip_space(text, after_target)
    if text:sub(i, i) == "=" then i = i + 1 end
    i = skip_space(text, i)
    local _, after_value = read_control_word(text, i)
    return after_value or after_target
  elseif command == "def" or command == "gdef" or command == "edef" or command == "xdef" then
    local body = text:find("{", after_target, true)
    return body and balanced_end(text, body, "{", "}") or nil
  elseif command == "NewDocumentCommand" or command == "RenewDocumentCommand"
      or command == "ProvideDocumentCommand" or command == "DeclareDocumentCommand" then
    local signature = skip_space(text, after_target)
    local signature_end = balanced_end(text, signature, "{", "}")
    if not signature_end then return nil end
    local body = skip_space(text, signature_end + 1)
    return balanced_end(text, body, "{", "}")
  end

  local i = skip_optional_arg(text, after_target)
  i = skip_optional_arg(text, i)
  i = skip_space(text, i)
  return balanced_end(text, i, "{", "}")
end

-- Strip commands owned by the project template while preserving unrelated
-- preamble commands and macro definitions.
local function strip_template_protected_commands(text)
  local out, removed, i = {}, {}, 1
  local definition_commands = {
    newcommand = true, renewcommand = true, providecommand = true,
    DeclareRobustCommand = true,
    NewDocumentCommand = true, RenewDocumentCommand = true,
    ProvideDocumentCommand = true, DeclareDocumentCommand = true,
  }
  local prefix_commands = {
    global = true, protected = true, long = true, outer = true,
  }
  while i <= #text do
    if text:sub(i, i) == "\\" then
      local command, after = read_control_word(text, i)
      local def_cmd, def_after = command, after
      if def_cmd and prefix_commands[def_cmd] then
        local p = skip_space(text, def_after)
        while text:sub(p, p) == "\\" do
          local next_cmd, next_after = read_control_word(text, p)
          if next_cmd and prefix_commands[next_cmd] then
            p = skip_space(text, next_after)
          else
            def_cmd, def_after = next_cmd, next_after
            break
          end
        end
      end
      local is_prim_def = def_cmd == "def" or def_cmd == "gdef" or def_cmd == "edef" or def_cmd == "xdef" or def_cmd == "let"
      local def_name = (def_cmd == command) and command and definition_commands[command]
      if is_prim_def or def_name then
        local j = def_after
        if def_name then
          j = skip_space(text, j)
          if text:sub(j, j) == "*" then j = j + 1 end
        end
        local finish = scaffold_definition_end(text, i, def_cmd, j)
        if finish then
          local target = select(1, read_macro_target(text, j))
          removed[#removed + 1] = "\\" .. (target or "maketitle")
          i = finish + 1
        else
          out[#out + 1] = text:sub(i, after - 1)
          i = after
        end
      elseif command == "maketitle" or command == "tableofcontents" then
        removed[#removed + 1] = "\\" .. command
        i = after
      elseif command == "title" or command == "author" or command == "date" then
        local j = skip_space(text, after)
        j = skip_optional_arg(text, j)
        j = skip_space(text, j)
        local finish = balanced_end(text, j, "{", "}")
        if finish then
          removed[#removed + 1] = "\\" .. command
          i = finish + 1
        else
          out[#out + 1] = text:sub(i, i)
          i = i + 1
        end
      else
        out[#out + 1] = text:sub(i, after - 1)
        i = after
      end
    else
      out[#out + 1] = text:sub(i, i)
      i = i + 1
    end
  end
  return table.concat(out), removed
end

-- Helper to strip LaTeX line comments (% ...)
local function strip_latex_comments(text)
  local lines = {}
  for line in text:gmatch("[^\r\n]+") do
    local non_comment = line
    for i = 1, #line do
      if line:byte(i) == 37 then -- '%'
        local slashes = 0
        local j = i - 1
        while j >= 1 and line:byte(j) == 92 do
          slashes = slashes + 1
          j = j - 1
        end
        if slashes % 2 == 0 then
          non_comment = line:sub(1, i - 1)
          break
        end
      end
    end
    lines[#lines + 1] = non_comment
  end
  return table.concat(lines, "\n")
end

-- Extracts \use... and \Require... library and package import lines from text,
-- returning the list of import command lines and the remaining text.
local function extract_imports(text)
  local imports = {}
  local cleaned = text:gsub("(%s*\\[uR]%a*%s*%b[]%s*%b{})", function(m)
    local cmd = m:match("^%s*\\([%a@]+)")
    if cmd and (cmd:match("^use") or cmd:match("^Require")) then
      imports[#imports + 1] = m:match("^%s*(.-)%s*$")
      return ""
    end
    return m
  end)
  cleaned = cleaned:gsub("(%s*\\[uR]%a*%s*%b{})", function(m)
    local cmd = m:match("^%s*\\([%a@]+)")
    if cmd and (cmd:match("^use") or cmd:match("^Require")) then
      imports[#imports + 1] = m:match("^%s*(.-)%s*$")
      return ""
    end
    return m
  end)
  return imports, cleaned
end

-- Deduplicate library/package import additions into doc_state.loaded_packages
local function add_imports_to_preamble(imports, preamble, doc_state)
  for _, imp in ipairs(imports) do
    if not doc_state.loaded_packages[imp] then
      doc_state.loaded_packages[imp] = true
      preamble[#preamble + 1] = imp
    end
  end
end

-- Read package and definition declarations from the active Pandoc template
-- instead of maintaining duplicate registries here.
local TEMPLATE_REGISTRY
local KPSEWHICH_AVAILABLE

local function template_file_exists(filename, cache)
  if not filename:match("^[%w_.%-]+$") then return nil end
  if cache[filename] ~= nil then return cache[filename] end
  if KPSEWHICH_AVAILABLE == nil then
    KPSEWHICH_AVAILABLE = pcall(pandoc.pipe, "kpsewhich", { "--version" }, "")
  end
  if not KPSEWHICH_AVAILABLE then return nil end
  local ok, output = pcall(pandoc.pipe, "kpsewhich", { filename }, "")
  if not ok then
    cache[filename] = false
    return false
  end
  cache[filename] = output:match("%S") ~= nil
  return cache[filename]
end

local function scan_template_content(text, registry, file_cache)
  local i = 1
  while i <= #text do
    if text:sub(i, i) ~= "\\" then
      i = i + 1
    else
      local command, after = read_control_word(text, i)
      if command == "IfFileExists" then
        local filename, after_file = read_tex_group(text, after, "{", "}")
        local yes_branch, after_yes
        if filename then yes_branch, after_yes = read_tex_group(text, after_file, "{", "}") end
        local no_branch, after_no
        if yes_branch then no_branch, after_no = read_tex_group(text, after_yes, "{", "}") end
        if filename and yes_branch and no_branch then
          local exists = template_file_exists(filename, file_cache)
          if exists == true then
            scan_template_content(yes_branch, registry, file_cache)
          elseif exists == false then
            scan_template_content(no_branch, registry, file_cache)
          else
            -- If kpsewhich is unavailable, conservatively include both branches.
            scan_template_content(yes_branch, registry, file_cache)
            scan_template_content(no_branch, registry, file_cache)
          end
          i = after_no
        else
          i = after
        end
      elseif command == "usepackage" or command == "RequirePackage" then
        local pos = skip_space(text, after)
        if text:sub(pos, pos) == "*" then pos = skip_space(text, pos + 1) end
        local option_end = balanced_end(text, pos, "[", "]")
        if option_end then pos = skip_space(text, option_end + 1) end
        local names, finish = read_tex_group(text, pos, "{", "}")
        if names then
          for name in names:gmatch("[^,%s]+") do registry.packages[name:lower()] = true end
          i = finish
        else
          i = after
        end
      else
        local kind, name, finish = template_definition(text, command, after)
        if kind and name and finish then
          registry[kind][name] = true
          i = finish + 1
        else
          i = after
        end
      end
    end
  end
end

local function template_registry()
  if TEMPLATE_REGISTRY then return TEMPLATE_REGISTRY end

  local registry = {
    packages = {}, commands = {}, environments = {}, counters = {}, toggles = {}, unicode = {},
  }
  local template_path = os.getenv("MD2PDF_TEMPLATE_PATH")
  if not template_path or template_path == "" then
    warn("template path is unavailable; custom.tex package and definition checks are disabled")
    TEMPLATE_REGISTRY = registry
    return registry
  end

  local file = io.open(template_path, "rb")
  if not file then
    warn("could not read template at " .. template_path .. "; custom.tex package and definition checks are disabled")
    TEMPLATE_REGISTRY = registry
    return registry
  end
  local text = strip_latex_comments(file:read("*a") or "")
  file:close()
  scan_template_content(text, registry, {})
  TEMPLATE_REGISTRY = registry
  return registry
end

local function strip_template_duplicate_definitions(text, registry)
  local out, removed, i = {}, {}, 1
  while i <= #text do
    local ch = text:sub(i, i)
    if ch == "%" then
      local slashes, j = 0, i - 1
      while j >= 1 and text:sub(j, j) == "\\" do slashes = slashes + 1; j = j - 1 end
      if slashes % 2 == 0 then
        local newline = text:find("\n", i, true)
        local finish = newline or #text
        out[#out + 1] = text:sub(i, finish)
        i = finish + 1
      else
        out[#out + 1] = ch
        i = i + 1
      end
    elseif ch == "\\" then
      local command, after = read_control_word(text, i)
      local kind, name, finish = template_definition(text, command, after)
      if kind and name and finish then
        if registry[kind][name] then
          if kind == "environments" then
            removed[#removed + 1] = "\\begin{" .. name .. "}"
          elseif kind == "counters" then
            removed[#removed + 1] = "\\newcounter{" .. name .. "}"
          elseif kind == "unicode" then
            removed[#removed + 1] = "\\newunicodechar{" .. name .. "}"
          elseif kind == "toggles" then
            removed[#removed + 1] = "\\newtoggle{" .. name .. "}"
          else
            removed[#removed + 1] = "\\" .. name
          end
        else
          out[#out + 1] = text:sub(i, finish)
        end
        i = finish + 1
      else
        out[#out + 1] = text:sub(i, after - 1)
        i = after
      end
    else
      out[#out + 1] = ch
      i = i + 1
    end
  end
  return table.concat(out), removed
end

local function warn_ignored_template_definitions(fence, removed)
  if #removed > 0 then
    warn("ignored preamble definitions already provided by custom.tex in " .. fence .. " block: "
      .. table.concat(removed, ", "))
  end
end

-- Omit imports already handled by the template. If an import mixes managed and
-- unmanaged packages, retain the latter and its options.
local function filter_template_package_import(imp)
  local cmd, rest = imp:match("^%s*\\([%a@]+)%s*(.-)%s*$")
  if cmd ~= "usepackage" and cmd ~= "RequirePackage" then return imp end

  local options, names = rest:match("^(%b[])%s*(%b{})$")
  if not names then
    options = ""
    names = rest:match("^(%b{})$")
  end
  if not names then return imp end

  local managed_packages = template_registry().packages
  local keep = {}
  for name in names:sub(2, -2):gmatch("[^,%s]+") do
    if not managed_packages[name:lower()] then keep[#keep + 1] = name end
  end
  if #keep == 0 then return nil end
  return "\\" .. cmd .. options .. "{" .. table.concat(keep, ",") .. "}"
end

local function add_latex_fence_imports(imports, preamble, doc_state)
  for _, imp in ipairs(imports) do
    local filtered = filter_template_package_import(imp)
    if filtered and not doc_state.loaded_packages[filtered] then
      doc_state.loaded_packages[filtered] = true
      preamble[#preamble + 1] = filtered
    end
  end
end

-- Apply the same package filtering in place for latex_unv so universal
-- preamble commands retain their original order relative to package imports.
local function filter_template_package_imports_in_place(text, doc_state)
  local function replace_import(m)
    local cmd = m:match("^%s*\\([%a@]+)")
    if not cmd or (not cmd:match("^use") and not cmd:match("^Require")) then return m end

    local filtered = filter_template_package_import(m)
    local prefix = m:match("^(%s*)") or ""
    if not filtered then return prefix end
    if doc_state.loaded_packages[filtered] then return prefix end

    doc_state.loaded_packages[filtered] = true
    return prefix .. filtered
  end

  text = text:gsub("(%s*\\[uR]%a*%s*%b[]%s*%b{})", replace_import)
  text = text:gsub("(%s*\\[uR]%a*%s*%b{})", replace_import)
  return text
end

-- Strip documentclass lines
local function strip_documentclass(text)
  text = text:gsub("\\documentclass%s*%b[]%s*%b{}", "")
  text = text:gsub("\\documentclass%s*%b{}", "")
  return text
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

-- htmlsvg is a PDF no-op and marks visible LaTeX fence content for SVG conversion in whiteboard HTML.
local function html_svg_body(normalized)
  return "\\begin{htmlsvg}\n{\\begingroup\n" .. normalized .. "\n\\par\\endgroup}\n\\end{htmlsvg}"
end

local function render_latex_unv(el, class, preamble, doc_state)
  local out = {}
  if el.attributes["show"] == "true" then
    out[#out + 1] = pandoc.CodeBlock(el.text, pandoc.Attr("", { class }))
  end

  -- Rule: Exactly ONE latex_unv block is allowed per document
  if doc_state.seen_unv_fence then
    warn("only one latex_unv block is allowed per document; subsequent block rendered as code listing (run=false)")
    return nil
  end
  doc_state.seen_unv_fence = true

  local pre_content = el.text
  local body_content = nil
  local bs, be = el.text:find("\\begin%s*{document}")
  if bs then
    pre_content = el.text:sub(1, bs - 1)
    local after_begin = el.text:sub(be + 1)
    local inner = after_begin:match("^(.*)\\end%s*{document}")
    body_content = inner or after_begin
  end

  -- Pre-document content is universal preamble. Drop the document class,
  -- duplicate template definitions, and managed package imports; preserve the
  -- remaining commands in their original order.
  pre_content = strip_documentclass(pre_content)
  local cleaned_preamble, removed = strip_template_duplicate_definitions(pre_content, template_registry())
  warn_ignored_template_definitions("latex_unv", removed)
  pre_content = cleaned_preamble
  pre_content = filter_template_package_imports_in_place(pre_content, doc_state)
  if pre_content:match("%S") then
    preamble[#preamble + 1] = "% MD2PDF_LATEX_UNV_PREAMBLE_START\n"
      .. pre_content:match("^%s*(.-)%s*$")
      .. "\n% MD2PDF_LATEX_UNV_PREAMBLE_END"
  end

  -- Post-document content is local body
  if body_content and body_content:match("%S") then
    local normalized = normalize_math_unicode(body_content:match("^%s*(.-)%s*$"))
    local isolated_body = html_svg_body(normalized)
    out[#out + 1] = pandoc.RawBlock("latex", isolated_body)
  end

  return out
end

local function render_latex(el, class, preamble, doc_state)
  local out = {}
  if el.attributes["show"] == "true" then
    out[#out + 1] = pandoc.CodeBlock(el.text, pandoc.Attr("", { class }))
  end

  local bs, be = el.text:find("\\begin%s*{document}")
  if bs then
    local pre_content = el.text:sub(1, bs - 1)
    local after_begin = el.text:sub(be + 1)
    local body_content = after_begin:match("^(.*)\\end%s*{document}") or after_begin

    -- Strip comments, documentclass, and extract library/package imports
    local no_comments = strip_latex_comments(pre_content)
    local no_docclass = strip_documentclass(no_comments)
    local clean_preamble, removed = strip_template_duplicate_definitions(no_docclass, template_registry())
    warn_ignored_template_definitions("latex", removed)
    no_docclass = clean_preamble
    local imports, remaining = extract_imports(no_docclass)

    -- Rule: ONLY library/package imports (\use..., \Require...) are allowed before \begin{document}.
    -- If ANYTHING else remains before \begin{document}, it is a universal permeable violation!
    if remaining:match("%S") then
      warn("latex block contains commands before \\begin{document}; universal permeables require latex_unv; rendering as code listing (run=false)")
      return nil
    end

    -- Hoist extracted imports
    add_latex_fence_imports(imports, preamble, doc_state)

    -- Render local body
    if body_content:match("%S") then
      local normalized = normalize_math_unicode(body_content:match("^%s*(.-)%s*$"))
      local isolated_body = html_svg_body(normalized)
      out[#out + 1] = pandoc.RawBlock("latex", isolated_body)
    end
    return out
  else
    -- No \begin{document}
    if el.text:find("\\documentclass") then
      warn("latex block contains \\documentclass without \\begin{document}; rendering as code listing (run=false)")
      return nil
    end

    -- Check if there are \use... or \Require... lines: extract and hoist them as the allowed exception
    local imports, remaining = extract_imports(el.text)
    add_latex_fence_imports(imports, preamble, doc_state)

    if remaining:match("%S") then
      local normalized = normalize_math_unicode(remaining:match("^%s*(.-)%s*$"))
      local isolated_body = html_svg_body(normalized)
      out[#out + 1] = pandoc.RawBlock("latex", isolated_body)
    end
    return out
  end
end

local function render_htmlsvg(el, class, preamble, doc_state)
  local out = {}
  if el.attributes["show"] == "true" then
    out[#out + 1] = pandoc.CodeBlock(el.text, pandoc.Attr("", { class }))
  end

  local bs, be = el.text:find("\\begin%s*{document}")
  local body_content = el.text
  if bs then
    local pre_content = el.text:sub(1, bs - 1)
    local after_begin = el.text:sub(be + 1)
    body_content = after_begin:match("^(.*)\\end%s*{document}") or after_begin

    local no_comments = strip_latex_comments(pre_content)
    local no_docclass = strip_documentclass(no_comments)
    local imports = extract_imports(no_docclass)
    add_imports_to_preamble(imports, preamble, doc_state)
  else
    local imports, remaining = extract_imports(el.text)
    add_imports_to_preamble(imports, preamble, doc_state)
    body_content = remaining
  end

  local normalized = normalize_math_unicode(body_content:match("^%s*(.-)%s*$"))
  local isolated_body = html_svg_body(normalized)
  out[#out + 1] = pandoc.RawBlock("latex", isolated_body)
  return out
end

-- ---- html (whiteboard_html interactive tab attachment + recursive local asset bundler) ----
local B64_ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

local function b64encode(data)
  if not data or data == "" then return "" end
  local out = {}
  local len = #data
  local i = 1
  while i <= len do
    local b1 = data:byte(i)
    local b2 = (i + 1 <= len) and data:byte(i + 1) or 0
    local b3 = (i + 2 <= len) and data:byte(i + 2) or 0
    local n = b1 * 65536 + b2 * 256 + b3
    local c1 = math.floor(n / 262144) % 64 + 1
    local c2 = math.floor(n / 4096) % 64 + 1
    local c3 = math.floor(n / 64) % 64 + 1
    local c4 = n % 64 + 1
    out[#out + 1] = B64_ALPHA:sub(c1, c1)
    out[#out + 1] = B64_ALPHA:sub(c2, c2)
    out[#out + 1] = (i + 1 <= len) and B64_ALPHA:sub(c3, c3) or "="
    out[#out + 1] = (i + 2 <= len) and B64_ALPHA:sub(c4, c4) or "="
    i = i + 3
  end
  return table.concat(out)
end

local HTML_MIME_MAP = {
  css = "text/css",
  js = "text/javascript",
  mjs = "text/javascript",
  png = "image/png",
  jpg = "image/jpeg",
  jpeg = "image/jpeg",
  gif = "image/gif",
  webp = "image/webp",
  svg = "image/svg+xml",
  ico = "image/x-icon",
  woff2 = "font/woff2",
  woff = "font/woff",
  ttf = "font/ttf",
  otf = "font/otf",
  json = "application/json",
}

local function mime_for_path(p)
  local ext = (p:match("%.([%a%d]+)$") or ""):lower()
  return HTML_MIME_MAP[ext] or "application/octet-stream"
end

local function is_remote_or_special_url(u)
  if not u or u == "" then return true end
  local low = u:lower()
  return low:match("^https?://") ~= nil
      or low:match("^//") ~= nil
      or low:match("^data:") ~= nil
      or low:match("^blob:") ~= nil
      or low:match("^mailto:") ~= nil
      or low:match("^tel:") ~= nil
      or low:match("^javascript:") ~= nil
      or low:match("^#") ~= nil
end

local function normalize_posix_path(p)
  p = slash(p or "")
  local prefix = ""
  if p:match("^//") then
    prefix = "//"
    p = p:sub(3)
  elseif p:match("^%a:/") then
    prefix = p:sub(1, 3)
    p = p:sub(4)
  elseif p:sub(1, 1) == "/" then
    prefix = "/"
    p = p:sub(2)
  end
  local parts = {}
  for seg in p:gmatch("[^/]+") do
    if seg == ".." then
      if #parts > 0 and parts[#parts] ~= ".." then
        parts[#parts] = nil
      elseif prefix == "" then
        parts[#parts + 1] = ".."
      end
    elseif seg ~= "." and seg ~= "" then
      parts[#parts + 1] = seg
    end
  end
  return prefix .. table.concat(parts, "/")
end

local function dir_of_path(p)
  p = slash(p or "")
  local d = p:match("^(.*)/[^/]*$")
  return (d and d ~= "") and d or "."
end

local function base_name_of(p)
  p = slash(p or "")
  return p:match("([^/]+)$") or p
end

-- [OS-IND 4.3] Strip a file:// URL to a native-style path; nil if not a file://
-- URL. The host is parsed BEFORE any slash decision so every shape works:
--   file:///home/u/a.png       -> /home/u/a.png     (POSIX root preserved --
--                                                   the old gsub("^file:///*") ate it)
--   file:///C:/a.png           -> C:/a.png          (drive, / or \ separator)
--   file://localhost/C:/a.png  -> C:/a.png          (localhost host dropped)
--   file://server/share/a      -> //server/share/a  (UNC kept as //host/path)
--   file:////server/share/a    -> //server/share/a  (4-slash UNC, Chromium/VS Code)
-- Duplicated (not shared) in markdown-normalizer.lua -- filters stay
-- self-contained per the repo rule.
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

local function resolve_local_ref(base_dir, ref_url)
  local raw = (ref_url or ""):gsub("&amp;", "&"):match("^%s*(.-)%s*$")
  local path_only, suffix = raw:match("^([^?#]+)(.*)$")
  path_only = path_only or raw
  suffix = suffix or ""
  if path_only:match("^file://") then
    local up = file_url_to_path(path_only)
    if up then path_only = up end
  end
  local function normalize_ref_path(path)
    local norm_p = slash(path)
    local is_abs = norm_p:match("^%a:/") ~= nil or norm_p:sub(1, 1) == "/"
    local combined = is_abs and norm_p or ((base_dir or ".") .. "/" .. norm_p)
    return normalize_posix_path(combined)
  end
  local encoded_path = normalize_ref_path(path_only)
  local decoded_path = path_only:gsub("%%(%x%x)", function(h)
    return string.char(tonumber(h, 16))
  end)
  if decoded_path == path_only then return encoded_path, suffix end
  decoded_path = normalize_ref_path(decoded_path)
  -- Prefer the decoded URL path when it exists, but retain literal-percent filenames.
  if file_exists(to_os_path(decoded_path)) or not file_exists(to_os_path(encoded_path)) then
    return decoded_path, suffix
  end
  return encoded_path, suffix
end

local function escape_latex_plain(s)
  return (s or "")
    :gsub("\\", "\\textbackslash{}")
    :gsub("([%%$#&_{}])", "\\%1")
    :gsub("~", "\\textasciitilde{}")
    :gsub("%^", "\\textasciicircum{}")
end

local function get_html_working_dir()
  local wd = os.getenv("MD2PDF_WORKING_DIR")
  if wd and wd ~= "" then return normalize_posix_path(wd) end
  if pandoc and pandoc.system and pandoc.system.get_working_directory then
    return normalize_posix_path(pandoc.system.get_working_directory())
  end
  return "."
end

local function extract_html_file_candidate(raw_text)
  local t = (raw_text or ""):match("^%s*(.-)%s*$")
  if t == "" or t:find("[\r\n<>]") then return nil end
  local unquoted = t:match('^"(.+)"$') or t:match("^'(.+)'$") or t
  if unquoted:lower():match("%.html?$") then
    return unquoted
  end
  return nil
end

local function extract_attr(attrs, name)
  if not attrs then return nil end
  local low_target = name:lower()
  for k, q, v in attrs:gmatch("([%a%d_%-:]+)%s*=%s*([\"'])(.-)%2") do
    if k:lower() == low_target then return v end
  end
  for k, v in attrs:gmatch("([%a%d_%-:]+)%s*=%s*([^%s\"'>]+)") do
    if k:lower() == low_target then return v end
  end
  return nil
end

local function strip_attr(attrs, name)
  if not attrs then return "" end
  local low_target = name:lower()
  local out = attrs:gsub("(%s*)([%a%d_%-:]+)(%s*=%s*[\"'][^\"']*[\"'])", function(sp, k, val)
    if k:lower() == low_target then return "" end
    return sp .. k .. val
  end)
  out = out:gsub("(%s*)([%a%d_%-:]+)(%s*=%s*[^%s\"'>]+)", function(sp, k, val)
    if k:lower() == low_target then return "" end
    return sp .. k .. val
  end)
  out = out:gsub("(%s+)(%a+)(%s*)", function(s1, k, s2)
    if k:lower() == low_target then return (s1 ~= "" and s2 ~= "") and " " or "" end
    return s1 .. k .. s2
  end)
  return out
end

local function record_missing_asset(stats, label)
  if not stats.missing_set[label] then
    stats.missing_set[label] = true
    stats.missing[#stats.missing + 1] = label
  end
end

local function inline_css_text(css_text, css_dir, stats, visited_css)
  visited_css = visited_css or {}

  -- Inline @import statements recursively first
  css_text = css_text:gsub("@import%s+url%(%s*([\"']?)([^\"')]+)%1%s*%)%s*;?", function(q, ref)
    if is_remote_or_special_url(ref) then return nil end
    local abs_path = resolve_local_ref(css_dir, ref)
    local key = abs_path:lower()
    if visited_css[key] then return "/* circular @import skipped: " .. ref .. " */" end
    local sub_css = read_file(to_os_path(abs_path))
    if not sub_css then
      record_missing_asset(stats, ref)
      return nil
    end
    visited_css[key] = true
    stats.inlined = stats.inlined + 1
    local res = inline_css_text(sub_css, dir_of_path(abs_path), stats, visited_css)
    visited_css[key] = nil
    return "/* inlined: " .. ref .. " */\n" .. res
  end)

  css_text = css_text:gsub("@import%s+([\"'])([^\"']+)%1%s*;?", function(q, ref)
    if is_remote_or_special_url(ref) then return nil end
    local abs_path = resolve_local_ref(css_dir, ref)
    local key = abs_path:lower()
    if visited_css[key] then return "/* circular @import skipped: " .. ref .. " */" end
    local sub_css = read_file(to_os_path(abs_path))
    if not sub_css then
      record_missing_asset(stats, ref)
      return nil
    end
    visited_css[key] = true
    stats.inlined = stats.inlined + 1
    local res = inline_css_text(sub_css, dir_of_path(abs_path), stats, visited_css)
    visited_css[key] = nil
    return "/* inlined: " .. ref .. " */\n" .. res
  end)

  -- Inline url(...) assets (fonts, background images, SVG icons)
  css_text = css_text:gsub("url%(%s*([\"']?)([^\"')]+)%1%s*%)", function(q, ref)
    if is_remote_or_special_url(ref) then return nil end
    local abs_path, suffix = resolve_local_ref(css_dir, ref)
    local bin = read_file(to_os_path(abs_path))
    if not bin then
      record_missing_asset(stats, ref)
      return nil
    end
    stats.inlined = stats.inlined + 1
    local frag = suffix:match("(#.*)$") or ""
    return string.format('url("data:%s;base64,%s%s")', mime_for_path(abs_path), b64encode(bin), frag)
  end)

  return css_text
end

local function inline_js_module(js_text, js_dir, stats, visited_js)
  visited_js = visited_js or {}

  local function resolve_module_spec(spec)
    if not spec or (not spec:match("^%./") and not spec:match("^%.%./")) then
      return nil
    end
    local abs_path = resolve_local_ref(js_dir, spec)
    local os_p = to_os_path(abs_path)
    if not file_exists(os_p) then
      if file_exists(to_os_path(abs_path .. ".js")) then
        abs_path = abs_path .. ".js"
        os_p = to_os_path(abs_path)
      elseif file_exists(to_os_path(abs_path .. ".mjs")) then
        abs_path = abs_path .. ".mjs"
        os_p = to_os_path(abs_path)
      end
    end
    local key = abs_path:lower()
    if visited_js[key] then return nil end
    local sub_js = read_file(os_p)
    if not sub_js then
      record_missing_asset(stats, spec)
      return nil
    end
    visited_js[key] = true
    stats.inlined = stats.inlined + 1
    local bundled = inline_js_module(sub_js, dir_of_path(abs_path), stats, visited_js)
    visited_js[key] = nil
    return "data:text/javascript;base64," .. b64encode(bundled)
  end

  -- 1. import/export ... from './rel.js'
  js_text = js_text:gsub("([%a_][%w_]*[^;\r\n'\"]-%s+from%s*)([\"'])([^\"']+)%2", function(prefix, q, spec)
    local rep = resolve_module_spec(spec)
    if rep then return prefix .. q .. rep .. q end
    return nil
  end)
  -- 2. Side-effect import './rel.js'
  js_text = js_text:gsub("(%f[%a]import%s*)([\"'])([^\"']+)%2", function(prefix, q, spec)
    local rep = resolve_module_spec(spec)
    if rep then return prefix .. q .. rep .. q end
    return nil
  end)
  -- 3. Literal dynamic import('./rel.js')
  js_text = js_text:gsub("(%f[%a]import%s*%(%s*)([\"'])([^\"']+)%2(%s*%))", function(prefix, q, spec, closep)
    local rep = resolve_module_spec(spec)
    if rep then return prefix .. q .. rep .. q .. closep end
    return nil
  end)

  return js_text
end

local function inline_html_nonraw_segment(seg, html_dir, stats)
  -- 1. Replace local <link rel="stylesheet" href="..."> and inline local favicon href
  seg = seg:gsub("<[Ll][Ii][Nn][Kk](%s[^>]-)/?>", function(attrs)
    local href = extract_attr(attrs, "href")
    if not href or is_remote_or_special_url(href) then return nil end
    local rel = (extract_attr(attrs, "rel") or ""):lower()
    local is_css = rel:find("stylesheet", 1, true) ~= nil or (rel == "" and href:lower():match("%.css([?#].*)?$") ~= nil)
    local abs_path = resolve_local_ref(html_dir, href)
    if is_css then
      local css = read_file(to_os_path(abs_path))
      if not css then
        record_missing_asset(stats, href)
        return nil
      end
      stats.inlined = stats.inlined + 1
      local inlined = inline_css_text(css, dir_of_path(abs_path), stats, { [abs_path:lower()] = true })
      inlined = inlined:gsub("</([Ss][Tt][Yy][Ll][Ee])", "<\\/%1")
      return "<style>\n/* inlined: " .. href .. " */\n" .. inlined .. "\n</style>"
    elseif rel:find("icon", 1, true) ~= nil then
      local bin = read_file(to_os_path(abs_path))
      if not bin then
        record_missing_asset(stats, href)
        return nil
      end
      stats.inlined = stats.inlined + 1
      local data_url = string.format("data:%s;base64,%s", mime_for_path(abs_path), b64encode(bin))
      local new_attrs = attrs:gsub("(href%s*=%s*)([\"'])([^\"']+)%2", function(k, q, _)
        return k .. q .. data_url .. q
      end, 1)
      return "<link" .. new_attrs .. ">"
    end
    return nil
  end)

  -- 2. Inline local <img src="...">, <source src="...">, and <image href/xlink:href="...">
  local function rewrite_tag_attr(tag_name, attrs, attr_name)
    local val = extract_attr(attrs, attr_name)
    if not val or is_remote_or_special_url(val) then return nil end
    local abs_path, suffix = resolve_local_ref(html_dir, val)
    local bin = read_file(to_os_path(abs_path))
    if not bin then
      record_missing_asset(stats, val)
      return nil
    end
    stats.inlined = stats.inlined + 1
    local frag = suffix:match("(#.*)$") or ""
    local data_url = string.format("data:%s;base64,%s%s", mime_for_path(abs_path), b64encode(bin), frag)
    local replaced = false
    local new_attrs = attrs:gsub("([%a%d_%-:]+%s*=%s*)([\"'])([^\"']+)%2", function(k_eq, q, v)
      if not replaced and k_eq:gsub("%s*=%s*$", ""):lower() == attr_name:lower() then
        replaced = true
        return k_eq .. q .. data_url .. q
      end
      return nil
    end)
    if not replaced then
      new_attrs = attrs:gsub("([%a%d_%-:]+%s*=%s*)([^%s\"'>]+)", function(k_eq, v)
        if not replaced and k_eq:gsub("%s*=%s*$", ""):lower() == attr_name:lower() then
          replaced = true
          return k_eq .. '"' .. data_url .. '"'
        end
        return nil
      end)
    end
    return "<" .. tag_name .. new_attrs .. ">"
  end

  seg = seg:gsub("<([Ii][Mm][Gg])(%s[^>]*)>", function(tag_name, attrs)
    return rewrite_tag_attr(tag_name, attrs, "src")
  end)
  seg = seg:gsub("<([Ss][Oo][Uu][Rr][Cc][Ee])(%s[^>]*)>", function(tag_name, attrs)
    return rewrite_tag_attr(tag_name, attrs, "src")
  end)
  seg = seg:gsub("<([Ii][Mm][Aa][Gg][Ee])(%s[^>]*)>", function(tag_name, attrs)
    return rewrite_tag_attr(tag_name, attrs, "href") or rewrite_tag_attr(tag_name, attrs, "xlink:href")
  end)

  return seg
end

local function inline_html_assets(html_text, html_dir)
  local stats = { inlined = 0, missing = {}, missing_set = {} }
  local out = {}
  local pos = 1
  local len = #html_text
  local low_html = html_text:lower()

  while pos <= len do
    local s_pos = low_html:find("<script", pos, true)
    local st_pos = low_html:find("<style", pos, true)
    local next_pos, kind = nil, nil
    if s_pos and (not st_pos or s_pos < st_pos) then
      local after = html_text:sub(s_pos + 7, s_pos + 7)
      if after == "" or after:match("[%s>]") then
        next_pos, kind = s_pos, "script"
      end
    elseif st_pos then
      local after = html_text:sub(st_pos + 6, st_pos + 6)
      if after == "" or after:match("[%s>]") then
        next_pos, kind = st_pos, "style"
      end
    end

    if not next_pos then
      if s_pos or st_pos then
        local skip_to = math.min(s_pos or (len + 1), st_pos or (len + 1))
        out[#out + 1] = inline_html_nonraw_segment(html_text:sub(pos, skip_to), html_dir, stats)
        pos = skip_to + 1
      else
        out[#out + 1] = inline_html_nonraw_segment(html_text:sub(pos), html_dir, stats)
        break
      end
    else
      if next_pos > pos then
        out[#out + 1] = inline_html_nonraw_segment(html_text:sub(pos, next_pos - 1), html_dir, stats)
      end

      local open_end = html_text:find(">", next_pos, true)
      if not open_end then
        out[#out + 1] = html_text:sub(next_pos)
        break
      end
      local open_tag = html_text:sub(next_pos, open_end)
      local tag_len = (kind == "script") and 7 or 6
      local attrs = open_tag:sub(tag_len + 1, -2)
      local close_pat = (kind == "script") and "</script>" or "</style>"
      local c_start, c_end = low_html:find(close_pat, open_end + 1, true)
      if not c_start then
        out[#out + 1] = html_text:sub(next_pos)
        break
      end
      local body = html_text:sub(open_end + 1, c_start - 1)
      local close_tag = html_text:sub(c_start, c_end)

      if kind == "style" then
        local inlined_style = inline_css_text(body, html_dir, stats, {})
        out[#out + 1] = open_tag .. inlined_style .. close_tag
      else
        local src = extract_attr(attrs, "src")
        local typ = (extract_attr(attrs, "type") or ""):lower()
        local is_module = (typ == "module")
        if src and not is_remote_or_special_url(src) then
          local abs_path = resolve_local_ref(html_dir, src)
          local js = read_file(to_os_path(abs_path))
          if js then
            stats.inlined = stats.inlined + 1
            if is_module then
              js = inline_js_module(js, dir_of_path(abs_path), stats, { [abs_path:lower()] = true })
            end
            js = js:gsub("</([Ss][Cc][Rr][Ii][Pp][Tt])", "<\\/%1")
            local new_attrs = strip_attr(strip_attr(attrs, "src"), "defer")
            out[#out + 1] = "<script" .. new_attrs .. ">\n/* inlined: " .. src .. " */\n" .. js .. "\n" .. close_tag
          else
            record_missing_asset(stats, src)
            out[#out + 1] = html_text:sub(next_pos, c_end)
          end
        else
          if is_module and body:match("%S") then
            body = inline_js_module(body, html_dir, stats, {})
          end
          out[#out + 1] = open_tag .. body .. close_tag
        end
      end
      pos = c_end + 1
    end
  end

  return table.concat(out), stats
end

local function render_html(el, class, preamble, doc_state)
  local out = {}
  if el.attributes["show"] == "true" then
    out[#out + 1] = pandoc.CodeBlock(el.text, pandoc.Attr("", { class }))
  end

  local custom_title = el.attributes["title"] or el.attributes["label"] or el.attributes["caption"]
  local file_cand = extract_html_file_candidate(el.text)
  local working_dir = get_html_working_dir()
  local raw_html = nil
  local err_msg = ""
  local asset_dir = working_dir
  local fallback_title = "Open Interactive HTML"

  if file_cand then
    local resolved = resolve_local_ref(working_dir, file_cand)
    fallback_title = base_name_of(resolved)
    local content = read_file(to_os_path(resolved))
    if content then
      raw_html = content
      asset_dir = dir_of_path(resolved)
    else
      err_msg = "HTML file not found: " .. file_cand
      warn("[html] " .. err_msg)
    end
  else
    raw_html = el.text
  end

  local title = custom_title
  if (not title or title == "") and raw_html then
    local parsed_title = raw_html:match("<[Tt][Ii][Tt][Ll][Ee][^>]*>(.-)</[Tt][Ii][Tt][Ll][Ee]>")
    if parsed_title then
      parsed_title = parsed_title:gsub("%s+", " "):match("^%s*(.-)%s*$")
      if parsed_title ~= "" then title = parsed_title end
    end
  end
  title = (title and title ~= "") and title or fallback_title

  if not doc_state.is_whiteboard_html then
    local note_latex = string.format(
      "\\begin{quote}\\textbf{[Interactive HTML: %s]} Available in \\texttt{page-layout: whiteboard\\_html} to open in a browser tab.\\end{quote}",
      escape_latex_plain(title)
    )
    out[#out + 1] = pandoc.RawBlock("latex", note_latex)
    return out
  end

  local bundled_html, stats = "", { inlined = 0, missing = {}, missing_set = {} }
  if raw_html then
    bundled_html, stats = inline_html_assets(raw_html, asset_dir)
    if #stats.missing > 0 then
      warn("[html] Missing local asset(s) for '" .. title .. "': " .. table.concat(stats.missing, ", ") .. " (HTML will still launch)")
    end
  end

  local missing_str = table.concat(stats.missing, ", ")
  local payload_line = table.concat({
    b64encode(title),
    b64encode(missing_str),
    b64encode(err_msg),
    tostring(stats.inlined),
    b64encode(bundled_html)
  }, "|")

  out[#out + 1] = pandoc.RawBlock("latex", "\n\\begin{wbhtmlembed}\n" .. payload_line .. "\n\\end{wbhtmlembed}\n")
  return out
end

register{ id = "latex_unv", names = { "latex_unv", "tex_unv" }, render = render_latex_unv }
register{ id = "latex", names = { "latex", "tex" }, render = render_latex }
-- NOTE: the "svg" fence name now belongs to the raw-SVG-code fence above
-- (python + svglib -> figure); htmlsvg keeps its own name for LaTeX->whiteboard-SVG.
register{ id = "htmlsvg", names = { "htmlsvg" }, render = render_htmlsvg }
register{ id = "html", names = { "html", "htm" }, render = render_html }

-- ------------------------------- 3. runner ----------------------------------
local ERR_LINES = 30            -- how many trailing lines of an error report go into the PDF
local OUTPUT_LABEL = ""    -- heading shown above printed output (set to "" for no heading)
local DEFAULT_TIMEOUT = tonumber(os.getenv("MD2PDF_TIMEOUT")) or 30 -- seconds (0 disables)

local function fill(template, vars)
  return (template:gsub("@@(%u+)@@", function(k)
    return assert(vars[k], "unknown template token @@" .. k .. "@@")
  end))
end

local function executable(spec)
  local e = os.getenv(spec.exe_env)
  if not e or e == "" then e = spec.exe_default end
  if IS_WIN and spec.id == "mermaid" and (e == "mmdc.cmd" or e == "mmdc") then
    local appdata = os.getenv("APPDATA")
    if appdata then
      local candidate = appdata .. "\\npm\\mmdc.cmd"
      if file_exists(candidate) then e = candidate end
    end
  end
  return e
end

local COMPILER_FINGERPRINTS = {}
local function runtime_fingerprint(spec, exe)
  local cache_key = spec.id .. ":" .. exe
  if COMPILER_FINGERPRINTS[cache_key] then return COMPILER_FINGERPRINTS[cache_key] end
  if spec.id == "python" then
    local command = exe:match('^"(.*)"$') or exe
    local code = "import importlib.metadata as m,sys; print(sys.version); " ..
        "print('\\n'.join(sorted((d.metadata.get('Name') or '')+'=='+d.version for d in m.distributions())))"
    local ok, result = pcall(pandoc.pipe, command, { "-c", code }, "")
    if not ok then
      warn("could not inspect Python package versions; caching is disabled for this execution")
      return nil
    end
    COMPILER_FINGERPRINTS[cache_key] = result
    return result
  elseif spec.id == "c" or spec.id == "cpp" then
    local command = exe:match('^"(.*)"$') or exe
    local ok, result = pcall(pandoc.pipe, command, { "--version" }, "")
    if ok and result and result ~= "" then
      local first_line = result:match("^[^\r\n]+") or result
      COMPILER_FINGERPRINTS[cache_key] = first_line
      return first_line
    end
    return "default"
  elseif spec.id == "java" then
    local command = exe:match('^"(.*)"$') or exe
    local ok, result = pcall(pandoc.pipe, command, { "-version" }, "")
    if ok and result and result ~= "" then
      local first_line = result:match("^[^\r\n]+") or result
      COMPILER_FINGERPRINTS[cache_key] = first_line
      return first_line
    end
    return "default"
  elseif spec.id == "mermaid" or spec.id == "svg" then
    -- External renderers (mmdc / the python+svglib converter): version-probe
    -- the tool so an upgrade invalidates cached figures automatically.
    local command = exe:match('^"(.*)"$') or exe
    local ok, result = pcall(pandoc.pipe, command, { "--version" }, "")
    if ok and result and result ~= "" then
      local first_line = result:match("^[^\r\n]+") or result
      COMPILER_FINGERPRINTS[cache_key] = first_line
      return first_line
    end
    return "default"
  end
  return ""
end

local function command_line(spec, exe, script, out, err, prefix, text)
  if spec.command then
    local custom_cmd = spec.command(exe, script, out, err, prefix, text)
    if custom_cmd then
      if IS_WIN and custom_cmd:find('^"') then custom_cmd = '"' .. custom_cmd .. '"' end
      return custom_cmd
    end
  end
  local launch = quote_executable(exe) .. ' ' .. q_path(script)
  local cmd = launch .. " < " .. NULL_DEV .. ' > ' .. q_path(out) .. ' 2> ' .. q_path(err)
  if IS_WIN and launch:find('^"') then cmd = '"' .. cmd .. '"' end   -- cmd.exe /c quote rule
  return cmd
end

-- ---- POSIX timeout tool resolution (lazy, memoised) ---------------------------
local TIMEOUT_WATCHDOG_SRC = [[
import os, signal, subprocess, sys
p = subprocess.Popen(sys.argv[2], shell=True, start_new_session=True)
try:
    rc = p.wait(timeout=float(sys.argv[1]))
except subprocess.TimeoutExpired:
    os.killpg(p.pid, signal.SIGKILL)
    p.wait()
    sys.exit(124)
sys.exit(rc if rc >= 0 else 128 - rc)
]]
local TIMEOUT_MODE, TIMEOUT_TOOL, TIMEOUT_PY = nil, nil, nil
local TIMEOUT_RESOLVED = false
local function probe_exit(cmd)   -- -> exit code; handles Lua 5.1 numeric and 5.2+ tuple returns
  local a, _, c = os.execute(cmd)
  if a == true then return 0 end
  if type(a) == "number" then return a end
  return c
end
local function resolve_timeout_mode()
  if TIMEOUT_RESOLVED then return TIMEOUT_MODE end
  TIMEOUT_RESOLVED = true
  -- [OS-IND CI-FIX 2 / report 4.4 addendum] WATCHDOG FIRST when a Python is
  -- resolvable. Empirical evidence (BusyBox v1.37 container, 2026-12-29):
  -- `timeout -k 1 0.5 true` EXITS 0 on BusyBox, so the old gnu-first order
  -- selected the busybox tool -- which then killed on schedule but exited
  -- 143 at shell level / 15 as seen through os.execute, never GNU's 124, so
  -- every timed-out block was misreported as "exited with an error". The
  -- watchdog is deterministic (exit 124, fractional seconds, process-group
  -- kill) wherever python3/python exists; gnu/plain are python-less fallbacks.
  local py = (probe_exit("python3 -V > " .. NULL_DEV .. " 2>&1") == 0) and "python3"
          or (probe_exit("python -V > " .. NULL_DEV .. " 2>&1") == 0) and "python"
  if py then
    local wd = CACHE_DIR .. "/md2pdf_timeout_watchdog.py"
    if pcall(write_file, wd, TIMEOUT_WATCHDOG_SRC) then
      TIMEOUT_MODE, TIMEOUT_TOOL, TIMEOUT_PY = "watchdog", "python-watchdog", py
      return TIMEOUT_MODE
    end
  end
  -- GNU tier: BEHAVIOR probe, not just an option probe -- actually time out a
  -- 2s sleep at 0.5s and require GNU's 124. BusyBox accepts `-k` and exits 0
  -- for `true`, but returns 143/15 on a real timeout, so option-only probes
  -- cannot tell the two apart (evidence above). Costs ~0.5s once per startup.
  for _, tool in ipairs({ "timeout", "gtimeout" }) do
    if probe_exit(tool .. " -k 1 0.5 sleep 2 > " .. NULL_DEV .. " 2>&1") == 124 then
      TIMEOUT_MODE, TIMEOUT_TOOL = "gnu", tool
      return TIMEOUT_MODE
    end
  end
  -- BusyBox last resort (integer clamp; exit codes mapped in execute() below)
  for _, tool in ipairs({ "timeout", "gtimeout" }) do
    if probe_exit(tool .. " 1 true > " .. NULL_DEV .. " 2>&1") == 0 then
      TIMEOUT_MODE, TIMEOUT_TOOL = "plain", tool
      return TIMEOUT_MODE
    end
  end
  TIMEOUT_MODE = "none"
  warn("no timeout tool found (python3/python or GNU timeout/gtimeout); code blocks will run untimed")
  return TIMEOUT_MODE
end

local function execute(cmd, timeout_sec, prefix)    -- -> success, exit code, timed_out
  if not timeout_sec or timeout_sec <= 0 then
    local a, _, c = os.execute(cmd)
    if a == true then return true, 0, false end
    if type(a) == "number" then return a == 0, a, false end
    return false, c, false
  end

  local code
  if IS_WIN then
    local ps1 = prefix .. "_timeout.ps1"
    local ms = math.floor(timeout_sec * 1000)
    local script = table.concat({
      "$cmd = @'",
      cmd,
      "'@",
      "$p = New-Object System.Diagnostics.Process",
      "$p.StartInfo.FileName = 'cmd.exe'",
      "$p.StartInfo.Arguments = '/d /c ' + $cmd",
      "$p.StartInfo.UseShellExecute = $false",
      "$p.StartInfo.CreateNoWindow = $true",
      "[void]$p.Start()",
      "if (-not $p.WaitForExit(" .. ms .. ")) {",
      "  & taskkill /PID $p.Id /T /F *> $null",
      "  [void]$p.WaitForExit(2000)",
      "  exit 124",
      "}",
      "exit $p.ExitCode",
    }, "\r\n")
    write_file(ps1, script)
    local a, _, c = os.execute('powershell -NoProfile -ExecutionPolicy Bypass -File "' .. to_os_path(ps1) .. '"')
    os.remove(ps1)
    code = (a == true) and 0 or (type(a) == "number" and a or c)
  else
    local mode = resolve_timeout_mode()   -- [OS-IND 4.4] gnu | watchdog | plain | none
    local sh_cmd = "'" .. cmd:gsub("'", "'\\''") .. "'"
    local wrapped
    if mode == "gnu" then
      wrapped = string.format("%s -k 2 %g sh -c %s", TIMEOUT_TOOL, timeout_sec, sh_cmd)
    elseif mode == "watchdog" then
      wrapped = string.format("%s %s %g %s", q_path(TIMEOUT_PY),
        q_path(CACHE_DIR .. "/md2pdf_timeout_watchdog.py"), timeout_sec, q_path(cmd))
    elseif mode == "plain" then
      wrapped = string.format("%s %d sh -c %s", TIMEOUT_TOOL, math.max(1, math.ceil(timeout_sec)), sh_cmd)
    else
      wrapped = "sh -c " .. sh_cmd
    end
    local a, _, c = os.execute(wrapped)
    code = (a == true) and 0 or (type(a) == "number" and a or c)
    if mode == "plain" and (code == 137 or code == 143 or code == 15) then
      code = 124   -- BusyBox empirically reports 143 (shell view) / 15 (raw
                   -- SIGTERM via os.execute) on timeout instead of GNU's 124.
                   -- Caveat: a program dying of SIGTERM on its own is misread
                   -- as a timeout -- accepted for this python-less last tier.
    end
  end

  if code == 124 then return false, 124, true end
  return code == 0, code, false
end

local function echo_stderr(err)
  if err ~= "" then
    io.stderr:write(err)
    if not err:find("\n$") then io.stderr:write("\n") end
  end
end

-- one fresh execution; returns { ok, out, err, figs, anims }
local function run_fresh(el, spec, exe, name, is_html)
  local prefix = CACHE_DIR .. "/" .. name
  -- [OS-IND CI-FIX 1 / report 4.16] purge BEFORE spec.script_file: for java
  -- fences script_file CREATES <prefix>_java, and purge(name) deletes every
  -- fence_<hash>_* entry -- on POSIX remove_tree's final os.remove deletes
  -- the EMPTY directory (Windows os.remove cannot, which masked this bug
  -- there), so the later write_file(scriptf) crashed the whole build with
  -- "No such file or directory" on every Linux java run. Purging first is
  -- also the semantically correct order: clear stale artifacts, then create.
  purge(name)
  local codef = prefix .. "_code." .. spec.ext
  local scriptf = spec.script_file and spec.script_file(prefix, el.text) or (prefix .. "_run." .. spec.ext)
  local outf, errf, rawdeps = prefix .. ".out", prefix .. ".err", prefix .. ".rawdeps"
  local rawwrites = prefix .. ".rawwrites"

  write_file(codef, el.text)
  local script_content
  if type(spec.template) == "function" then
    script_content = spec.template(el.text, codef, prefix)
  else
    script_content = fill(spec.template, {
      CODE = spec.quote(codef), PREFIX = spec.quote(prefix), DEPS = spec.quote(rawdeps),
      WRITES = spec.quote(rawwrites),
      FIGURES = el.attributes["figures"] == "false" and "False" or "True",
      ISHTML = is_html and "True" or "False" })
  end
  write_file(scriptf, script_content)

  local timeout_sec = tonumber(el.attributes["timeout"]) or DEFAULT_TIMEOUT
  local ok, code, timed_out = execute(command_line(spec, exe, scriptf, outf, errf, prefix, el.text), timeout_sec, prefix)
  os.remove(scriptf); os.remove(codef)
  if spec.cleanup then spec.cleanup(prefix, el.text) end

  local out = crlf_to_lf(read_file(outf) or "")
  local err = crlf_to_lf(read_file(errf) or "")
  os.remove(errf)
  echo_stderr(err)

  if not ok then
    local msg
    if timed_out then
      msg = string.format("%s took too long (stopped after %gs).", spec.label, timeout_sec)
    else
      msg = spec.label .. " exited with an error (exit code " .. tostring(code) .. ")"
      if code == 127 or code == 9009 or err:find("not recognized") then            -- sh / cmd.exe use these for "command not found"
        msg = msg .. string.format(" -- if '%s' itself is missing, install it or set the %s environment variable",
                                   exe, spec.exe_env)
        if not IS_WIN and code == 127 then
          -- [OS-IND 4.4] 127 can also mean the TIMEOUT WRAPPER is missing, not
          -- the language executable -- say so instead of misdirecting the user.
          msg = msg .. " (on POSIX a missing timeout wrapper / python3 also yields 127)"
        end
      end
    end
    warn(msg)
    for _, v in ipairs({ slash(codef), (codef:gsub("/", "\\")), slash(scriptf), (scriptf:gsub("/", "\\")) }) do   -- show a readable name in the PDF
      err = replace_plain(err, v, "<code block>")
    end
    if timed_out then
      err = (trim_end(err) ~= "" and (trim_end(err) .. "\n") or "") .. msg
    elseif trim_end(err) == "" then
      err = msg
    end
    purge(name)                                    -- never cache a failed run
    return { ok = false, timed_out = timed_out, timeout = timeout_sec, out = out, err = err, figs = {}, anims = {} }
  end

  local figs = find_figures(name)
  local anims = find_anims(name)
  if spec.auto_deps then save_auto_deps(rawdeps, prefix .. ".deps")
  else write_file(prefix .. ".deps", "") end
  local writes = read_file(rawwrites)
  if writes then write_file(prefix .. ".writes", writes) else write_file(prefix .. ".writes", "") end
  os.remove(rawwrites)
  write_file(prefix .. ".out", out)
  write_file(prefix .. ".meta", table.concat(figs, "\n") .. (#figs > 0 and "\n" or ""))
  write_file(prefix .. ".anims", table.concat(anims, "\n") .. (#anims > 0 and "\n" or ""))
  return { ok = true, out = out, err = err, figs = figs, anims = anims }
end

local function run_exec(el, spec, is_html)
  -- Whiteboard-HTML inline specs (svg): the raw fence content IS the HTML
  -- representation (render() embeds it as a data-URI <img>; SMIL animates in
  -- the browser) -- no converter, no cache, no precheck needed in that mode.
  if spec.inline_wb and is_html then
    return { ok = true, out = "", err = "", figs = {}, anims = {} }
  end
  -- Graceful degradation before anything else: e.g. an svg fence on a host
  -- without python+svglib renders as a code listing (nil ->
  -- process_code_block's source fallback) instead of an error box or a broken
  -- build.
  if spec.precheck and not spec.precheck() then return nil end
  local a = el.attributes
  local exe = executable(spec)
  local fingerprint = runtime_fingerprint(spec, exe)
  local working_dir = os.getenv("MD2PDF_WORKING_DIR") or ""
  if IS_WIN then working_dir = slash(working_dir):lower() end
  -- Relative paths and side-effect outputs are scoped to the first input's directory.
  -- is_html is part of the key: a PDF-mode cache entry (poster only, no players)
  -- must never satisfy a whiteboard-HTML build, and vice versa.
  local hash = pandoc.sha1(table.concat({
    CACHE_SCHEMA, spec.id, exe, spec.fp, el.text, a["img"] or "",
    a["figures"] or "", fingerprint or "", deps_key(a["deps"]), working_dir,
    is_html and "1" or "0" }, "\0"))
  local name = "fence_" .. hash
  local prefix = CACHE_DIR .. "/" .. name
  touch_cache(name)

  local force_run = a["run"] == "new" or a["cache"] == "false"
  -- Reuse valid results before prompting; forced fresh runs always require consent.
  if fingerprint ~= nil and not force_run and file_exists(prefix .. ".out") and auto_deps_ok(prefix .. ".deps")
      and restore_side_effects(prefix .. ".writes") then
    local figs = read_meta(prefix .. ".meta")
    if figs then
      warn("cache hit (" .. hash:sub(1, 8) .. ") -- skipped execution")
      return { ok = true, out = read_file(prefix .. ".out") or "", err = "", figs = figs,
               anims = read_anims(prefix .. ".anims") }
    end
  end
  local confirm_env = os.getenv("MD2PDF_CONFIRM_" .. spec.id:upper())
      or (spec.is_diagram and "0" or (os.getenv("MD2PDF_CONFIRM_EXEC") or "1"))
  if confirm_env ~= "0" and (force_run or a["trusted"] ~= "true") then
    local lang_label = spec.label or spec.id
    io.write(string.format("\n%s code needs to run", lang_label))
    if force_run then io.write(" (fresh run requested)") end
    io.write(":\n")
    io.write(el.text, "\n")
    io.write("Do you trust this code and want to run it? [y/N] ")
    io.flush()
    local answer = io.read("*l")
    if not answer or not answer:match("^[Yy]$") then
      warn(string.format("%s execution declined; rendering the block as source.", lang_label))
      return nil
    end
  end
  return run_fresh(el, spec, exe, name, is_html)
end

-- ------------------------------- 4. renderer --------------------------------
local function render(el, spec, res, doc_state)
  local a, blocks = el.attributes, {}

  local show_code = a["show"] == "true" or (not spec.is_diagram and a["show"] ~= "false")
  if show_code then
    blocks[#blocks + 1] = pandoc.CodeBlock(el.text, pandoc.Attr("", { spec.id }))
  end

  local show_output = a["output"] == "true" or (not spec.is_diagram and a["output"] ~= "false")
  if show_output then
    local txt = first_lines(trim_end(res.out), a["maxlines"])
    if txt ~= "" then
      if OUTPUT_LABEL ~= "" then
        blocks[#blocks + 1] = pandoc.Para({ pandoc.Strong({ pandoc.Str(OUTPUT_LABEL) }) })
      end
      blocks[#blocks + 1] = pandoc.CodeBlock(txt, pandoc.Attr("", { "output" }))
    end
  end

  if not res.ok and a["error"] ~= "false" then
    local heading = res.timed_out
      and string.format("%s took too long (stopped after %gs):", spec.label, res.timeout)
      or (spec.label .. " error - this block did not finish:")
    blocks[#blocks + 1] = pandoc.Para({ pandoc.Strong({ pandoc.Str(heading) }) })
    blocks[#blocks + 1] = pandoc.CodeBlock(last_lines(trim_end(res.err), ERR_LINES), pandoc.Attr("", { "error" }))
  end

  -- UNIVERSAL FIGURE WIDTH: every generated figure (svg fence, mermaid,
  -- matplotlib poster, animation GIF) spans 100% of the text width in BOTH
  -- PDF and HTML unless the fence carries an explicit width= attribute --
  -- one knob for every format. graphicx takes width=\linewidth (NOT
  -- "100\%": a LaTeX-escaped percent collapses \includegraphics to a 0.1pt
  -- dot -- probe-verified with xelatex + pymupdf bboxlog). A percentage
  -- attribute ("50%") is converted to the equivalent fraction
  -- ("0.5\linewidth"), which pandoc's latex reader also maps to CSS 50%.
  local function fig_width_latex()
    if a["width"] then
      local pct = a["width"]:match("^(%d+)%%$")
      if pct then
        return tostring(tonumber(pct) / 100) .. "\\linewidth"
      end
      return a["width"]                      -- e.g. "10cm", "0.5\linewidth"
    end
    return "\\linewidth"
  end

  -- svg fence, whiteboard HTML: embed the RAW svg as a data-URI <img> (pandoc
  -- --embed-resources) so SMIL/CSS animations play in the browser. The PDF
  -- build keeps the static svglib figure. Write failure -> fall through to
  -- the normal figure path (static fallback).
  if spec.inline_wb and doc_state and doc_state.is_whiteboard_html and res.ok then
    local sp = CACHE_DIR .. "/fence_svginline_" .. pandoc.sha1(el.text) .. ".svg"
    if pcall(write_file, sp, el.text) then
      blocks[#blocks + 1] = pandoc.RawBlock("latex",
        "\\begin{md2pdffig}\n\\begin{center}\\includegraphics[keepaspectratio,width="
        .. fig_width_latex() .. "]{" .. sp .. "}\\end{center}\n\\end{md2pdffig}")
      return blocks
    end
  end

  -- Matplotlib animations (whiteboard HTML): the passive auto-playing GIF
  -- on the MAIN PAGE -- no controls, no blob, no player tab (the fully
  -- interactive window is compile.py --serve / serve_live.py). The PDF
  -- keeps the static poster below (XeLaTeX cannot embed animated GIFs).
  -- LIVE-SERVE MODE (compile.py --serve, MD2PDF_LIVE=1): the local server
  -- re-runs the python fences with real matplotlib widgets, so the passive
  -- frame player is skipped (keeps the HTML small; the server ticker keeps
  -- animations alive). The static posters above remain as fallback content.
  local live_mode = os.getenv("MD2PDF_LIVE") == "1"
  local wb_anims = {}
  if doc_state and doc_state.is_whiteboard_html and a["figures"] ~= "false"
      and not live_mode then
    wb_anims = res.anims or {}
  end
  -- With animations, the inline GIF supersedes the static poster (its first
  -- frame is the same picture); figures=false suppresses both.
  -- LIVE-SERVE MODE: python fences render as a live figure in the served
  -- page (serve_live.py) -- the static poster would duplicate it (and show
  -- the matplotlib controller deck twice), so suppress posters + img= there.
  local live_wb = live_mode and doc_state and doc_state.is_whiteboard_html
        and spec.id == "python" and a["figures"] ~= "false"
  local figs = (#wb_anims > 0 or a["figures"] == "false" or live_wb) and {} or res.figs
  if #figs == 0 and a["figures"] ~= "false" and not live_wb
      and a["img"] and a["img"] ~= "" and #wb_anims == 0 then
    local img_p = slash(a["img"])
    if not img_p:match("^%a:/") and img_p:sub(1, 1) ~= "/" then
      img_p = normalize_posix_path(get_html_working_dir() .. "/" .. img_p)
    else
      img_p = normalize_posix_path(img_p)
    end
    if file_exists(to_os_path(img_p)) then
      figs = { img_p }
    elseif file_exists(a["img"]) then
      figs = { slash(a["img"]) }
    else
      warn("expected image not found: " .. a["img"])
    end
  end
  for _, p in ipairs(figs) do
    if file_exists(to_os_path(p)) or file_exists(p) then
      local img_attr = pandoc.Attr("", {}, {})
      img_attr.attributes["width"] = a["width"] or "\\linewidth"   -- universal figure width
      local img = pandoc.Image({}, p, "", img_attr)
      local wb = doc_state and doc_state.is_whiteboard_html
      if a["caption"] and pandoc.Figure then
        local cap = pandoc.read(a["caption"]).blocks
        local fig = pandoc.Figure(pandoc.Plain({ img }), cap)
        if wb then
          -- The latex writer DROPS Divs, so serialize the Figure to latex and
          -- wrap it as raw text; pandoc's latex reader turns the marker env
          -- back into Div.md2pdffig for html-collapsible-boxes' width rule.
          blocks[#blocks + 1] = pandoc.RawBlock("latex",
            "\\begin{md2pdffig}\n" .. pandoc.write(pandoc.Pandoc({ fig }), "latex") .. "\\end{md2pdffig}")
        else
          blocks[#blocks + 1] = fig
        end
      else
        -- Caption-less figure: wrap in a NON-FLOATING \begin{center} so it is
        -- centered in place with no "Figure N:" label (an empty pandoc.Figure
        -- caption would print a stray label). LaTeX's center env centers and
        -- adds vertical space; pandoc's latex->html5 reader maps \begin{center}
        -- to <div class="center">, which latex.css already centers (.center img
        -- margin:1em auto gives the ~1em padding). The md2pdffig wrapper is
        -- whiteboard-only: XeLaTeX never sees it, and the html filter uses it
        -- to apply the universal figure width.
        local opts = "keepaspectratio,width=" .. fig_width_latex()
        local inner = "\\begin{center}\\includegraphics[" .. opts .. "]{" .. p .. "}\\end{center}"
        if wb then
          inner = "\\begin{md2pdffig}\n" .. inner .. "\n\\end{md2pdffig}"
        end
        blocks[#blocks + 1] = pandoc.RawBlock("latex", inner)
      end
    else
      warn("expected image not found: " .. p)
    end
  end

  for _, gp in ipairs(wb_anims) do
    if file_exists(gp) then
      local opts = "keepaspectratio,width=" .. fig_width_latex()
      blocks[#blocks + 1] = pandoc.RawBlock("latex",
        "\\begin{md2pdffig}\n\\begin{center}\\includegraphics[" .. opts .. "]{" .. gp
        .. "}\\end{center}\n\\end{md2pdffig}")
    end
  end

  -- LIVE-SERVE MODE: hand python fences to the local server (serve_live.py)
  -- so the whiteboard page can run them with REAL matplotlib widgets --
  -- sliders, buttons, radios, textboxes and canvas clicks, the controls a
  -- static export can only replay. The marker must be a latex RawBlock
  -- (stage 1's latex writer drops html raw blocks); html-collapsible-boxes
  -- turns Div.md2pdflive back into the <div class="md2pdf-live"
  -- data-live-src=...> the server discovers and live.js hydrates. Payload:
  -- base64 of the fence source (attribute-safe, latex-reader-safe).
  if spec.id == "python" and res.ok and live_mode and a["figures"] ~= "false" then
    blocks[#blocks + 1] = pandoc.RawBlock("latex",
      "\\begin{md2pdflive}\n" .. b64encode(el.text) .. "\n\\end{md2pdflive}")
  end
  return blocks
end

-- ------------------------------ 5. dispatch ---------------------------------
local function process_code_block(el, preamble, doc_state)
  if el.attributes["run"] == "false" then return nil end
  local class = (el.classes[1] or ""):lower()
  local spec = LANGS[class]
  if not spec then return nil end

  -- Both LaTeX fence types contribute content inside the project template.
  -- Discard copied title scaffolding; latex_unv still keeps its other universal
  -- preamble commands and definitions.
  if spec.id == "latex" or spec.id == "latex_unv" then
    local cleaned, removed = strip_template_protected_commands(el.text)
    if #removed > 0 then
      warn("ignored template-protected commands in " .. spec.id .. " block: " .. table.concat(removed, ", "))
      el = pandoc.CodeBlock(cleaned, pandoc.Attr(el.identifier, el.classes, el.attributes))
    end
  end

  if spec.id == "latex" or spec.id == "latex_unv" or spec.id == "htmlsvg" then
    local scaffold = has_scaffolding_redefinition(el.text)
    if scaffold then
      warn(string.format("%s block redefines template scaffolding macro '\\%s'; rendering as code listing (run=false)", spec.id, scaffold))
      return nil
    end
  end
  if spec.render then return spec.render(el, class, preamble, doc_state) end
  local result = run_exec(el, spec, doc_state and doc_state.is_whiteboard_html or false)
  if not result then return pandoc.CodeBlock(el.text, pandoc.Attr("", { spec.id })) end
  return render(el, spec, result, doc_state)
end

local function add_latex_preamble(doc, preamble)
  if #preamble == 0 then return end
  local includes = {}
  local old = doc.meta["header-includes"]
  if old then
    if old.t == "MetaList" then
      for _, item in ipairs(old) do includes[#includes+1] = item end
    else
      includes[#includes+1] = old
    end
  end
  includes[#includes+1] = pandoc.MetaBlocks({
    pandoc.RawBlock("latex", table.concat(preamble, "\n"))
  })
  doc.meta["header-includes"] = pandoc.MetaList(includes)
end

function Pandoc(doc)
  local preamble = {}
  local is_wb_html = false
  if doc and doc.meta then
    local wb_flag = doc.meta.whiteboard_html
    if wb_flag == true or tostring(wb_flag) == "true" then
      is_wb_html = true
    elseif doc.meta["page-layout"] and pandoc.utils and pandoc.utils.stringify(doc.meta["page-layout"]) == "whiteboard_html" then
      is_wb_html = true
    end
  end
  local doc_state = { seen_unv_fence = false, loaded_packages = {}, is_whiteboard_html = is_wb_html }
  doc = doc:walk({ CodeBlock = function(el) return process_code_block(el, preamble, doc_state) end })
  add_latex_preamble(doc, preamble)
  return doc
end

return { { Pandoc = Pandoc } }
