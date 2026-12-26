#!/bin/bash
# Validate every source before typesetting. Write only finished files to docs/.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
# Eliminate time-dependent changes when rebuilding the same source.
export SOURCE_DATE_EPOCH=1798070400 FORCE_SOURCE_DATE=1
for file in docs/context-proposed docs/MASTER-provenance docs/quantum-gravity docs/kernel-handoff docs/all-energy-gravity docs/constraint-repair docs/einstein-evolution docs/locality-and-collapse/locality-and-collapse docs/trapped-surfaces/trapped-surfaces docs/trapped-surfaces/trapping-provenance docs/elastic-collapse/elastic-collapse docs/elastic-collapse/elastic-provenance docs/neutral-collapse/neutral-collapse docs/neutral-collapse/neutral-provenance docs/tensor-stability/tensor-stability docs/tensor-stability/tensor-provenance docs/correlated-gravity/correlated-gravity docs/correlated-gravity/correlation-provenance docs/quantum-metric/quantum-metric docs/quantum-metric/metric-provenance docs/wave-locality/wave-locality docs/wave-locality/wave-provenance docs/full-metric/full-metric docs/full-metric/cell-provenance docs/guide/README docs/guide/HARD-RULES docs/guide/agent-instructions docs/guide/claude-handoff docs/guide/claude-instructions docs/guide/project-actions; do
    name=$(basename "$file")
    # The rules need one extra pass to stabilize pages in the table of contents.
    passes=(1 2)
    if [ "$name" = HARD-RULES ]; then passes+=(3); fi
    for pass in "${passes[@]}"; do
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
cp "$tmp/context-proposed.pdf" "$tmp/MASTER-provenance.pdf" "$tmp/quantum-gravity.pdf" "$tmp/kernel-handoff.pdf" "$tmp/all-energy-gravity.pdf" "$tmp/constraint-repair.pdf" "$tmp/einstein-evolution.pdf" docs/
cp "$tmp/locality-and-collapse.pdf" docs/locality-and-collapse/
cp "$tmp/trapped-surfaces.pdf" "$tmp/trapping-provenance.pdf" docs/trapped-surfaces/
cp "$tmp/elastic-collapse.pdf" "$tmp/elastic-provenance.pdf" docs/elastic-collapse/
cp "$tmp/neutral-collapse.pdf" "$tmp/neutral-provenance.pdf" docs/neutral-collapse/
cp "$tmp/tensor-stability.pdf" "$tmp/tensor-provenance.pdf" docs/tensor-stability/
cp "$tmp/correlated-gravity.pdf" "$tmp/correlation-provenance.pdf" docs/correlated-gravity/
cp "$tmp/quantum-metric.pdf" "$tmp/metric-provenance.pdf" docs/quantum-metric/
cp "$tmp/wave-locality.pdf" "$tmp/wave-provenance.pdf" docs/wave-locality/
cp "$tmp/full-metric.pdf" "$tmp/cell-provenance.pdf" docs/full-metric/
cp "$tmp/README.pdf" "$tmp/HARD-RULES.pdf" "$tmp/agent-instructions.pdf" docs/guide/
for transfer in claude-handoff claude-instructions project-actions; do
    cp "$tmp/$transfer.pdf" docs/guide/
done
# Bind the exact printed versions to the inputs after a successful build.
shasum -a 256 docs/guide/{HARD-RULES,agent-instructions}.{tex,pdf} > checks/evidence/rules.sha256
# Place the new illustrations with their portable edition.
python - "$tmp" <<'PYART'
from pathlib import Path
from scripts.layout import FIGURES,figure_path
import shutil,sys
for key in FIGURES:
    dest = Path(figure_path(key))
    dest.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(Path(sys.argv[1])/(key+'.png'),dest)
PYART
make check
