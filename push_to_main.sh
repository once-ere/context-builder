#!/bin/bash
# Publish only completed project files, leaving the working directory and its Git index alone.
set -eu
cd "$(dirname "$0")"
url=https://github.com/once-ere/context-builder.git
case "${1-}" in ''|--once) ;; *) echo 'Use --once for one publication.' >&2; exit 2;; esac
publish() (
    set -eu
    # Isolate upstream files, including the existing license, from untracked local material.
    stage=$(mktemp -d)
    trap 'rm -rf -- "$stage"' EXIT
    git clone --quiet --single-branch --branch main "$url" "$stage"
    for file in push_to_main.sh auto_push_every_60s.sh verify.sh build.sh \
        checks/{run.txt,program.py,implementations.py,source-review.py} \
        checks/rust/{Cargo.toml,Cargo.lock,src/main.rs} checks/c/{CMakeLists.txt,main.c} \
        checks/{cpp/main.cpp,python/main.py,mathematica/main.wls,ruby/main.rb} \
        figures/{division-table,norm-sections,bracketings,spin-actions,polarizations}.png \
        stop-check.py documents.py claims.json context-proposed.{md,tex,pdf} MASTER-provenance.{md,tex,pdf}; do
        [ -f "$file" ] && [ ! -L "$file" ] || continue
        # Reject symbolic links in either path before copying into the isolated checkout.
        part="$file"
        while [ "$part" != . ]; do
            if [ -L "$stage/$part" ] || [ -L "$part" ]; then echo "Unexpected link in $file" >&2; exit 1; fi
            part=$(dirname "$part")
        done
        mkdir -p "$stage/$(dirname "$file")"
        cp -p "$file" "$stage/$file"
        git -C "$stage" add -- "$file"
    done
    if git -C "$stage" diff --cached --quiet; then echo "No project changes"; exit 0; fi
    git -C "$stage" diff --cached --check
    git -C "$stage" commit -m "${PUBLISH_MESSAGE:-Update verified context and supporting material}"
    git -C "$stage" push "$url" HEAD:refs/heads/main
    git -C "$stage" rev-parse HEAD
)
if [ "${1-}" = --once ]; then publish; exit; fi
while true; do
    start=$SECONDS
    # Start a fresh shell so that a failed command aborts this attempt only.
    timeout 350 bash "$0" --once || echo 'Publication failed. Inspect the Git diagnostic above.' >&2
    delay=$((60-SECONDS+start))
    if [ "$delay" -gt 0 ]; then sleep "$delay"; fi
done
