#!/bin/bash
# Publish only completed project files, leaving the working directory and its Git index alone.
set -eu
cd "$(dirname "$0")/.."
source scripts/environment.sh
url=https://github.com/once-ere/context-builder.git
case "${1-}" in ''|--once) ;; *) echo 'Use --once for one publication.' >&2; exit 2;; esac
publish() (
    set -eu
    # Isolate upstream files, including the existing license, from untracked local material.
    stage=$(mktemp -d)
    trap 'rm -rf -- "$stage"' EXIT
    make check
    python scripts/layout.py --list > "$stage/paths"
    git clone --quiet --single-branch --branch main "$url" "$stage/main"
    while IFS= read -r file; do
        # Reject symbolic links in either path before copying into the isolated checkout.
        part="$file"
        while [ "$part" != . ]; do
            if [ -L "$stage/main/$part" ] || [ -L "$part" ]; then echo "Unexpected link in $file" >&2; exit 1; fi
            part=$(dirname "$part")
        done
        mkdir -p "$stage/main/$(dirname "$file")"
        cp -p "$file" "$stage/main/$file"
        git -C "$stage/main" add -- "$file"
    done < "$stage/paths"
    if git -C "$stage/main" diff --cached --quiet; then echo "No project changes"; exit 0; fi
    git -C "$stage/main" diff --cached --check
    (cd "$stage/main" && make install-hooks && make check)
    git -C "$stage/main" commit -m "${PUBLISH_MESSAGE:-Update verified context and supporting material}"
    (cd "$stage/main" && bash scripts/validate-commit.sh)
    git -C "$stage/main" push "$url" HEAD:refs/heads/main
    tip=$(git -C "$stage/main" rev-parse HEAD)
    test "$(git ls-remote "$url" refs/heads/main | cut -f1)" = "$tip"
    echo "$tip"
)
if [ "${1-}" = --once ]; then publish; exit; fi
while true; do
    start=$SECONDS
    # Start a fresh shell so that a failed command aborts this attempt only.
    timeout 350 bash scripts/push_to_main.sh --once || echo 'Publication failed. Inspect the Git diagnostic above.' >&2
    delay=$((60-SECONDS+start))
    if [ "$delay" -gt 0 ]; then sleep "$delay"; fi
done
