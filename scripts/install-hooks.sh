#!/bin/bash
# Apply to this clone only. Never displace an existing hook configuration.
set -euo pipefail
cd "$(dirname "$0")/.."
target=scripts/hooks
current=$(git config --get core.hooksPath || true)
if [ "$current" != "$target" ]; then
    if [ -n "$current" ]; then
        echo "Preserving hooks at $current. Integrate scripts/hooks/pre-push there before publishing." >&2
        exit 1
    fi
    for hook in "$(git rev-parse --git-common-dir)"/hooks/*; do
        case "$hook" in *.sample) continue ;; esac
        if [ -f "$hook" ] && [ -x "$hook" ]; then
            echo "Preserving $hook. Integrate scripts/hooks/pre-push without replacing existing hooks." >&2
            exit 1
        fi
    done
    git config --local core.hooksPath "$target"
fi
test -x "$target/pre-push"
echo 'Local pre-push validation enabled.'
