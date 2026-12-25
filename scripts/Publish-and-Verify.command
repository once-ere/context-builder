#!/bin/bash
# Run from Finder or Terminal on the configured Mac. Keep the normal publisher,
# its temporary validation tag, and both local and GitHub checks in effect.
set -euo pipefail
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$PATH"
cd "$(dirname "$0")/.."
url=https://github.com/once-ere/context-builder.git
source scripts/environment.sh
fail() { printf '%s\n' "$*" >&2; exit 1; }
make check
git diff --check
[ "$(git branch --show-current)" = main ] || fail 'Open the main checkout.'
[ "$(git remote get-url --push origin)" = "$url" ] || fail 'Unexpected Git remote.'
make install-hooks

# Check every path, blob and executable bit against the workspace. Read the
# remote tree as Git data without running any code from the downloaded copy.
compare_tree() {
    python - "$1" "$2" <<'PY'
from pathlib import Path
import subprocess, sys
from scripts.layout import FILES
repo, commit = sys.argv[1:]
tree = subprocess.check_output(['git','-C',repo,'ls-tree','-r','-z',commit])
actual = {}
for row in tree.split(b'\0'):
    if row:
        meta, path = row.decode().split('\t',1)
        mode, kind, oid = meta.split()
        actual[path] = (mode,kind,oid)
paths = sorted(FILES)
oids = subprocess.check_output(['git','hash-object','--no-filters','--stdin-paths'],
                               input=''.join(f+'\n' for f in paths).encode()).decode().splitlines()
expected = {f: ('100755' if Path(f).stat().st_mode & 0o111 else '100644','blob',oid)
            for f,oid in zip(paths,oids)}
different = [p for p in sorted(FILES | set(actual)) if actual.get(p) != expected.get(p)]
if different:
    raise SystemExit('Tree differs from this checkout in ' + ', '.join(different))
print(f'All {len(paths)} registered files match the Git tree.')
PY
}
# A comparison never initiates a remote operation or records a receipt.
if [ "$#" = 3 ] && [ "$1" = --compare-staged ]; then
    compare_tree "$2" "$3"
    exit 0
fi
if [ "$#" = 1 ] && [ "$1" = --preflight ]; then
    for dependency in git gh make timeout; do
        command -v "$dependency" >/dev/null || fail "Missing publication tool $dependency."
    done
    bash -n scripts/push_to_main.sh
    bash -n scripts/validate-commit.sh
    bash -n scripts/hooks/pre-push
    bash scripts/push_to_main.sh --preflight
    exit 0
fi
if [ "$#" = 1 ] && [ "$1" = --check-local ]; then
    compare_tree . HEAD
    echo 'Local comparison only. No GitHub request was made.'
    exit 0
fi
if [ "$#" = 0 ]; then
    # The same publisher handles Finder, make publish and the watch loop.
    export PUBLISH_MESSAGE="${PUBLISH_MESSAGE:-Publish verified gravity studies}"
    exec make publish
fi
[ "$#" = 3 ] && [ "$1" = --verify-published ] || fail 'Run without arguments to publish.'
candidate=$2
original=$3
[[ "$candidate" =~ ^[0-9a-f]{40}$ && "$original" =~ ^[0-9a-f]{40}$ ]] || fail 'Invalid commit ID.'
remote_tip() {
    local tip
    tip=$(timeout 25 git ls-remote --exit-code "$url" refs/heads/main | cut -f1) || return 1
    [[ "$tip" =~ ^[0-9a-f]{40}$ ]] || return 1
    printf '%s\n' "$tip"
}
tip=$(remote_tip)
[ "$candidate" = "$tip" ] || fail 'The reported commit and the current GitHub main tip differ.'
# Fetch the verified commit into this checkout, including in the case where
# another publication already put every matching file on GitHub.
git fetch --no-tags --no-recurse-submodules --no-write-fetch-head "$url" refs/heads/main:refs/remotes/origin/main
[ "$(git rev-parse refs/remotes/origin/main)" = "$tip" ] || fail 'GitHub main moved during verification.'
compare_tree . "$tip"
check=$(gh api --hostname github.com "repos/once-ere/context-builder/commits/$tip/check-runs?check_name=HARD%20RULES&filter=latest" \
    --jq '[.check_runs[] | select(.app.id == 15368 and .name == "HARD RULES")] | sort_by(.id) | last | .conclusion')
[ "$check" = success ] || fail "HARD RULES success could not be confirmed for $tip."
[ "$(remote_tip)" = "$tip" ] || fail 'GitHub main moved before the final check.'
# Only adopt a descendant after proving the complete working tree matches.
# A mixed reset updates main and its index together without checking out,
# removing, or replacing any working file. Never discard staged changes.
[ "$(git branch --show-current)" = main ] && [ "$(git rev-parse HEAD)" = "$original" ] ||
    fail 'Local main moved during publication. Local files and index preserved.'
git merge-base --is-ancestor "$original" "$tip" || fail 'Refusing a non-fast-forward local update.'
if [ "$original" != "$tip" ]; then
    compare_tree . "$tip"
    git diff --cached --quiet HEAD -- || fail 'The index changed during publication. Staged changes preserved.'
    GIT_REFLOG_ACTION='Fast-forward main to verified identical publication' git reset --mixed --quiet "$tip"
fi
[ "$(git rev-parse HEAD)" = "$tip" ] || fail 'Local main did not advance to the verified commit.'
git diff --cached --exit-code HEAD --
git diff --exit-code HEAD --
# Atomic local receipt after all remote checks. Never stage it.
[ ! -L .local ] || fail 'Refusing to store a receipt through a symbolic link.'
mkdir -p .local
receipt=.local/verified-github-main
last=$(mktemp .local/verified-github-main.XXXXXX)
printf '%s\n' "$tip" > "$last"
mv -f "$last" "$receipt"
printf 'Verified GitHub main and HARD RULES for https://github.com/once-ere/context-builder/commit/%s\n' "$tip"
printf 'https://github.com/once-ere/context-builder/tree/main/docs/full-metric\n'
