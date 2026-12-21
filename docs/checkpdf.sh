#!/bin/bash
# Compile check that catches BOTH errors and unresolved references.
# Usage: ./checkpdf.sh [paper_combined.tex]  — previously this script HARDCODED
# paper.tex and silently ignored its argument, so a caller could "check"
# an edit to a different paper and get a clean verdict on an unrelated file
# (2026-08-05 audit). It now fails loudly if the target does not exist.
#
# The paper is a tagged PDF (PDF/UA-2, for screen readers), which needs
# LuaLaTeX from TeX Live 2025 or later. Tectonic (XeTeX) cannot tag, so it is
# no longer used (2026-12-21). lualatex is taken from PATH, else from TinyTeX
# in ~/Library/TinyTeX. Aux files go to a temporary folder; only the PDF is
# written next to the .tex.
cd "$(dirname "$0")" || exit 1
TEX="${1:-paper_combined.tex}"
[ -f "$TEX" ] || { echo "*** FAIL: no such file $TEX ***"; exit 1; }
PDF="${TEX%.tex}.pdf"
LUA=$(command -v lualatex || ls ~/Library/TinyTeX/bin/*/lualatex 2>/dev/null | head -1)
[ -n "$LUA" ] || { echo "*** FAIL: lualatex not found (install TinyTeX or MacTeX) ***"; exit 1; }
OUT=$(mktemp -d)
echo "checking: $TEX"
for pass in 1 2 3; do
  "$LUA" -interaction=nonstopmode -halt-on-error -output-directory="$OUT" "$TEX" > "$OUT/pass$pass.out" 2>&1 \
    || { echo "*** FAIL: lualatex pass $pass ***"; grep -A5 "^!" "$OUT/${TEX%.tex}.log" | head -20; exit 1; }
done
LOG="$OUT/${TEX%.tex}.log"
grep -cE "^! " "$LOG" | xargs echo "latex errors:"
grep -cE "Warning" "$LOG" | xargs echo "latex warnings:"
cp "$OUT/$PDF" "$PDF"
n=$(pdftotext "$PDF" - 2>/dev/null | grep -cE "\[\?\]|§\?|Fig\. \?|Table \?|Appendix \?")
echo "unresolved refs: $n"
[ "$n" -gt 0 ] && echo "*** FAIL: unresolved references ***" && exit 1
grep -c bibitem "$TEX" | xargs echo "bibitems:"
pdfinfo "$PDF" | grep -E "Pages|Tagged"
pdfinfo "$PDF" | grep -q "Tagged: *yes" || { echo "*** FAIL: PDF is not tagged ***"; exit 1; }
rm -rf "$OUT"
