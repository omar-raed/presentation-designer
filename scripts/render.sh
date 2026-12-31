#!/bin/sh
# Render a presentation to one PNG per slide: render.sh deck.pptx [outdir]
set -eu
[ $# -ge 1 ] || { echo "usage: render.sh deck.pptx [outdir]" >&2; exit 2; }
out=${2:-rendered}
name=$(basename "$1")
name=${name%.*}
mkdir -p "$out"
soffice --headless --convert-to pdf --outdir "$out" "$1" >/dev/null
[ -f "$out/$name.pdf" ] || { echo "conversion failed" >&2; exit 1; }
pdftoppm -png -r 110 "$out/$name.pdf" "$out/$name"
echo "Slides written to $out/"
