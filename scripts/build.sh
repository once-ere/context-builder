#!/bin/bash
# Validate every source before typesetting. Write only finished files to docs/.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
# Eliminate time-dependent changes when rebuilding the same source.
export SOURCE_DATE_EPOCH=1798070400 FORCE_SOURCE_DATE=1
for file in docs/context-proposed docs/MASTER-provenance docs/guide/README; do
    name=$(basename "$file")
    for pass in 1 2; do
        python scripts/documents.py --gate
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory="$tmp" "$file.tex" > "$tmp/report" || { tail -40 "$tmp/report"; exit 1; }
    done
    if grep -E 'Overfull|Missing character|undefined references|LaTeX Error' "$tmp/$name.log"; then exit 1; fi
    printf '%s ' "$file"
    pdfinfo "$tmp/$name.pdf" | grep Pages
done
# Produce the Markdown illustrations from the same reviewed drawings as the PDFs.
mkdir -p docs/figures "$tmp/art"
python scripts/documents.py --art "$tmp/art"
for diagram in "$tmp/art"/*.tex; do
    name=$(basename "$diagram" .tex)
    python scripts/documents.py --gate
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory="$tmp" "$diagram" > "$tmp/report" || { tail -40 "$tmp/report"; exit 1; }
    pdftoppm -r 190 -singlefile -png "$tmp/$name.pdf" "$tmp/$name"
done
cp "$tmp/context-proposed.pdf" "$tmp/MASTER-provenance.pdf" docs/
cp "$tmp/README.pdf" docs/guide/
cp "$tmp"/*.png docs/figures/
make check
