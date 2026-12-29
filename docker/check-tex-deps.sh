#!/usr/bin/env bash
# ============================================================================
# check-tex-deps.sh -- build-time TeX completeness gate for the toolchain
# images (docker/Dockerfile.debian, docker/Dockerfile.alpine).
#
# Adapted from Agent/sandbox-suggestion.md (section 3, step 1) with ONE
# critical correction: custom.tex wraps many OPTIONAL packages in
# \IfFileExists{cancel.sty}{\usepackage{cancel}}{} style guards (physics,
# mhchem, siunitx, listings, enumitem, circuitikz, ...). Checking those
# unconditionally would fail every minimal-TeX image build even though the
# guards degrade gracefully at runtime. Lines containing \IfFileExists are
# therefore excluded from the mandatory set; everything custom.tex loads
# UNGUARDED must resolve via kpsewhich, or the image build fails here --
# instead of mid-test via a XeLaTeX "! LaTeX Error: File X.sty not found"
# emergency stop (exactly the linux-debian/linux-alpine CI failure of
# 2026-12-29: mathtools, newunicodechar, placeins, pgfplots).
#
# Usage: check-tex-deps.sh [path/to/custom.tex]     (default: config/custom.tex)
# Exit:  0 = all mandatory deps resolve; 1 = missing deps (listed on stdout).
# ============================================================================
set -euo pipefail

TEX_FILE="${1:-config/custom.tex}"
[[ -f "$TEX_FILE" ]] || { echo "Missing $TEX_FILE"; exit 1; }

# Strip TeX comments (ignoring escaped \%) AND \IfFileExists-guarded lines.
# (Guards in custom.tex are same-line constructs; a multi-line guard would
#  leak into the mandatory set and fail the build loudly -- which is the
#  safe direction: we'd rather over-require than silently skip.)
CLEAN="$(sed -E 's/(^|[^\\])%.*/\1/' "$TEX_FILE" | { grep -v '\\IfFileExists' || true; })"
MISSING=()

# 1. Mandatory packages: \usepackage / \RequirePackage on unguarded lines.
while IFS= read -r list; do
  IFS=',' read -ra pkgs <<< "$list"
  for raw in "${pkgs[@]}"; do
    pkg="$(echo "$raw" | tr -d '[:space:]')"
    [[ -z "$pkg" ]] && continue
    if ! kpsewhich "${pkg}.sty" >/dev/null 2>&1; then
      MISSING+=("${pkg}.sty")
    fi
  done
done < <(echo "$CLEAN" | grep -oE '\\(usepackage|RequirePackage)\*?(\[[^]]*\])?\{[^}]+\}' \
          | sed -E 's/.*\{([^}]+)\}/\1/')

# 2. TikZ / pgfplots libraries (unguarded only).
while IFS= read -r list; do
  IFS=',' read -ra libs <<< "$list"
  for raw in "${libs[@]}"; do
    lib="$(echo "$raw" | tr -d '[:space:]')"
    [[ -z "$lib" ]] && continue
    if ! kpsewhich "tikzlibrary${lib}.code.tex" >/dev/null 2>&1 \
       && ! kpsewhich "pgflibrary${lib}.code.tex" >/dev/null 2>&1 \
       && ! kpsewhich "pgfplotslibrary${lib}.code.tex" >/dev/null 2>&1; then
      MISSING+=("library:${lib}")
    fi
  done
done < <(echo "$CLEAN" | grep -oE '\\use(tikz|pgf|pgfplots)library\{[^}]+\}' \
          | sed -E 's/.*\{([^}]+)\}/\1/')

if (( ${#MISSING[@]} > 0 )); then
  echo "MISSING TeX dependencies required by $TEX_FILE:"
  printf '  - %s\n' "${MISSING[@]}" | sort -u
  exit 1
fi
echo "OK: all mandatory packages/libraries in $TEX_FILE resolve via kpsewhich."
