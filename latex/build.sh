#!/usr/bin/env bash
# Build the LaTeX version: PDF (pdflatex + bibtex) and website (plasTeX).
# Output: ../_site/latex/  (open index.html)
# Requirements: TeX Live, Graphviz, Python 3 with plasTeX, plastexdepgraph, beautifulsoup4.
set -euo pipefail
cd "$(dirname "$0")"
OUT="${1:-../_site/latex}"
export TEXINPUTS=".:" BIBINPUTS="..:"
export PYTHONUNBUFFERED=1             # the log shows each message when it is written
# Figures: PDF copies of ../figures/*.svg for pdflatex, PNG copies for plasTeX (whose
# pages postprocess.py then points back to the SVG files).
mkdir -p _figures
for svg in ../figures/*.svg; do
  name="$(basename "$svg" .svg)"
  rsvg-convert -f pdf -o "_figures/$name.pdf" "$svg"
  rsvg-convert -f png -o "_figures/$name.png" "$svg"
done

python3 tools/tags.py assign          # gives new \label{...} a permanent tag (append-only)

python3 tools/menu.py contents        # the labels of the pages, and the contents of the PDF

# PDF, and the .bbl file that plasTeX reads for the bibliography. After bibtex, pdflatex
# runs again until LaTeX no longer asks for a rerun, so that the cross-references and the
# page numbers of the table of contents have settled (at most six runs).
pdflatex -interaction=nonstopmode -halt-on-error modernmath.tex >/dev/null
bibtex modernmath >/dev/null
for run in 1 2 3 4 5 6; do
  pdflatex -interaction=nonstopmode -halt-on-error modernmath.tex >/dev/null
  grep -q 'Rerun to get' modernmath.log || break
  if [ "$run" = 6 ]; then echo "warning: the PDF still asks for a rerun after $run runs" >&2; fi
done

# Website. Sections are numbered to depth 3, as in the PDF: at plasTeX's default of 2, a
# \subsubsection has no number, and a \ref to it shows "??".
# tools/plastex_site.py is plasTeX without its search of the whole document for every page. The
# table of contents that it writes in every page has the areas only (--toc-depth=1), since
# postprocess.py puts the menu in its place.
# The messages between the steps show in the log which of them hangs, if one does.
echo "PDF written; plasTeX writes the pages of the website"
rm -rf "$OUT"
python3 tools/plastex_site.py --renderer=HTML5 --dir="$OUT" --split-level=1 --sec-num-depth=3 --toc-depth=1 \
  --plugins plastexdepgraph \
  --mathjax-url="../libraries/mathjax@3.2.2/es5/tex-svg.js" modernmath.tex >/dev/null
echo "Pages written; postprocess.py completes them"
python3 tools/postprocess.py "$OUT"
cp modernmath.pdf "$OUT/modernmath.pdf"
# MathJax, which the pages load from /libraries/, unless the site has it already.
python3 tools/libraries.py --get "$(dirname "$OUT")"
echo "Built $OUT"
