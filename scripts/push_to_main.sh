#!/bin/bash
# Stage only registered files. Synchronize main only after remote verification.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh
url=https://github.com/once-ere/context-builder.git
case "${1-}" in ''|--once|--preflight) ;; *) echo 'Use --preflight to test locally or --once to publish.' >&2; exit 2;; esac

# Compare the two changes against the same ancestor. The staged clone starts
# at the remote commit. Any upstream path changed again in its index would
# replace somebody else's work, even if the push itself were a fast-forward.
check_upstream() {
    python - "$1" "$2" "$3" <<'PY'
from pathlib import Path
import subprocess, sys
repo, local, remote = sys.argv[1:]
def git(*args):
    return subprocess.check_output(['git', '-C', repo, *args]).strip()
if git('rev-parse', 'HEAD').decode() != remote:
    sys.exit('Remote main moved during staging. Retry publication.')
if local == remote:
    sys.exit(0)
if subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', local, remote]).returncode:
    sys.exit('Local main is not an ancestor of remote main. Inspect both histories before publishing.')

# An earlier isolated publication can have the same entire tree as the
# reviewed local snapshot but a different commit ID. Accept a recorded
# transition only for the exact base, previous tree and new staged tree.
base = Path('.local/publication-base')
if (base.is_file() and not base.is_symlink() and not base.parent.is_symlink()
        and base.read_text().splitlines() == [
            local, git('rev-parse', 'HEAD^{tree}').decode(), git('write-tree').decode()]):
    print('Remote main matches the complete previously reviewed local tree.')
    sys.exit(0)
def changed(*args):
    raw = subprocess.check_output(['git', '-C', repo, 'diff', '--no-renames',
                                   '--name-only', '-z', *args, '--'])
    return set(raw.split(b'\0')) - {b''}
overlap = changed(local, remote) & changed('--cached', remote)
if overlap:
    print('Publication stopped to preserve remote changes in these paths:', file=sys.stderr)
    for path in sorted(overlap):
        print('  ' + path.decode(errors='replace'), file=sys.stderr)
    sys.exit('Inspect git diff HEAD origin/main before retrying. No files were replaced.')
PY
}

publish() (
    set -eu
    # Isolate upstream files, including the existing license, from untracked local material.
    stage=$(mktemp -d)
    trap 'rm -rf -- "$stage"' EXIT
    make check
    python scripts/layout.py --list > "$stage/paths"
    # Dry runs use an isolated local clone and the same inventory and
    # assembly loop. They must never reach a remote or run a push.
    if [ "${1-}" = --preflight ]; then
        git clone --quiet --no-hardlinks --single-branch --branch main . "$stage/main"
    else
        test "$(git branch --show-current)" = main || { echo 'Open the main checkout.' >&2; exit 1; }
        test "$(git remote get-url --push origin)" = "$url" || { echo 'Unexpected Git remote.' >&2; exit 1; }
        git diff --cached --quiet HEAD -- || { echo 'Resolve staged changes before publishing. Index preserved.' >&2; exit 1; }
        local_head=$(git rev-parse HEAD)
        # Fetch into the original checkout too. Git push alone never downloads
        # the advertised commit. No forced refspec and no working-tree writes.
        git fetch --no-tags --no-recurse-submodules --no-write-fetch-head "$url" refs/heads/main:refs/remotes/origin/main
        upstream=$(git rev-parse refs/remotes/origin/main)
        git merge-base --is-ancestor "$local_head" "$upstream" || {
            echo 'Local main cannot fast-forward to origin/main. Inspect both histories.' >&2
            exit 1
        }
        git clone --quiet --single-branch --branch main "$url" "$stage/main"
        test "$(git -C "$stage/main" rev-parse HEAD)" = "$upstream" || { echo 'Remote main moved. Retry publication.' >&2; exit 1; }
    fi
    # A launcher may have verified a particular upstream base. Abort if
    # GitHub moved before cloning. A later race still fails the fast-forward.
    if [ -n "${EXPECTED_MAIN:-}" ] && [ "$(git -C "$stage/main" rev-parse HEAD)" != "$EXPECTED_MAIN" ]; then
        echo 'GitHub main changed before staging. Review the new tip before publication.' >&2
        exit 1
    fi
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
    # Staging needs only the standard library. Use the already activated
    # Python to avoid global cache access in a clean local checkout.
    if [ ! -e "$stage/main/my-venv" ] && [ ! -L "$stage/main/my-venv" ]; then
        python -m venv --without-pip "$stage/main/my-venv"
    fi
    # Use identical file, mode and tree checks for real and offline staging.
    if [ "${1-}" != --preflight ]; then
        check_upstream "$stage/main" "$local_head" "$upstream"
    fi
    git -C "$stage/main" diff --cached --check
    tree=$(git -C "$stage/main" write-tree)
    bash scripts/Publish-and-Verify.command --compare-staged "$stage/main" "$tree"
    (cd "$stage/main" && make install-hooks && make check &&
     python scripts/layout.py --tree "$tree" &&
     git var GIT_AUTHOR_IDENT >/dev/null && git var GIT_COMMITTER_IDENT >/dev/null)
    if [ "${1-}" = --preflight ]; then
        printf 'Verified staging from local main, tree %s. No network connection or push was attempted.\n' "$tree"
        exit 0
    fi
    if git -C "$stage/main" diff --cached --quiet; then
        echo 'Registered files are already on remote main.'
    else
        git -C "$stage/main" commit -m "${PUBLISH_MESSAGE:-Update verified context and supporting material}"
        test "$(git -C "$stage/main" rev-parse 'HEAD^{tree}')" = "$tree"
        (cd "$stage/main" && bash scripts/validate-commit.sh)
        git -C "$stage/main" push "$url" HEAD:refs/heads/main
    fi
    tip=$(git -C "$stage/main" rev-parse HEAD)
    bash scripts/Publish-and-Verify.command --verify-published "$tip" "$local_head"
    echo "$tip"
)
if [ "${1-}" = --preflight ]; then publish --preflight; exit; fi
if [ "${1-}" = --once ]; then publish; exit; fi
while true; do
    start=$SECONDS
    # Start a fresh shell so that a failed command aborts this attempt only.
    timeout 350 bash scripts/push_to_main.sh --once || echo 'Publication failed. Inspect the Git diagnostic above.' >&2
    delay=$((60-SECONDS+start))
    if [ "$delay" -gt 0 ]; then sleep "$delay"; fi
done
