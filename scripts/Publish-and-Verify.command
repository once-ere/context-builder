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
if [ "$#" = 1 ] && [ "$1" = --check-local ]; then
    compare_tree . HEAD
    echo 'Local comparison only. No GitHub request was made.'
    exit 0
fi
[ "$#" = 0 ] || fail 'Run without arguments to publish.'

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
remote_tip() {
    timeout 25 git ls-remote --exit-code "$url" refs/heads/main | cut -f1
}
before=$(remote_tip) || fail 'Cannot read GitHub main. Check the connection and Git authentication.'
gh auth status --hostname github.com >/dev/null || fail 'Check gh auth status on github.com.'
if [ "$before" = "$(git rev-parse HEAD)" ]; then
    PUBLISH_MESSAGE="Publish the gravity studies and full project snapshot" make publish | tee "$tmp/published"
    candidate=$(tail -n 1 "$tmp/published")
    if [ "$candidate" = 'No project changes' ]; then candidate=$before; fi
else
    # A repeat invocation may find the work already published. Check it without
    # overwriting any intervening changes on GitHub.
    echo 'GitHub main differs from local HEAD. Checking for an existing publication without writing.'
    candidate=$before
fi

tip=$(remote_tip)
[ "$candidate" = "$tip" ] || fail 'The reported commit and the current GitHub main tip differ.'
git clone --quiet --bare --depth 1 --single-branch --branch main "$url" "$tmp/remote.git"
[ "$(git -C "$tmp/remote.git" rev-parse refs/heads/main)" = "$tip" ] || fail 'GitHub main moved during verification.'
compare_tree "$tmp/remote.git" "$tip"
check=$(gh api --hostname github.com "repos/once-ere/context-builder/commits/$tip/check-runs?check_name=HARD%20RULES&filter=latest" \
    --jq '[.check_runs[] | select(.app.id == 15368 and .name == "HARD RULES")] | sort_by(.id) | last | .conclusion')
[ "$check" = success ] || fail "HARD RULES success could not be confirmed for $tip."
[ "$(remote_tip)" = "$tip" ] || fail 'GitHub main moved before the final check.'
printf 'Verified GitHub main and HARD RULES for https://github.com/once-ere/context-builder/commit/%s\n' "$tip"
printf 'https://github.com/once-ere/context-builder/tree/main/docs/locality-and-collapse\n'
