#!/bin/bash
# Check the complete source before each pass. Put transient typesetting files outside the project.
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -f my-venv/bin/activate ]; then /Users/nsh/.local/bin/uv venv --offline my-venv; fi
source my-venv/bin/activate
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
for file in context-proposed MASTER-provenance; do
    for pass in 1 2; do
        python documents.py --gate
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory="$tmp" "$file.tex" > "$tmp/report" || { tail -40 "$tmp/report"; exit 1; }
    done
    if grep -E 'Overfull|Missing character|undefined references|LaTeX Error' "$tmp/$file.log"; then exit 1; fi
    pdfinfo "$tmp/$file.pdf" | grep Pages
done
cp "$tmp/context-proposed.pdf" "$tmp/MASTER-provenance.pdf" .
# Render the inline diagrams once more, cropped to their exact bounds for Markdown.
mkdir -p figures "$tmp/art"
python documents.py --art "$tmp/art"
for diagram in "$tmp/art"/*.tex; do
    name=$(basename "$diagram" .tex)
    python documents.py --gate
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory="$tmp" "$diagram" > "$tmp/report" || { tail -40 "$tmp/report"; exit 1; }
    pdftoppm -r 190 -singlefile -png "$tmp/$name.pdf" "figures/$name"
done
