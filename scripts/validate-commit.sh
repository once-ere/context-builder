#!/bin/bash
# Validate one exact Git object. No update to main is made by this script.
set -euo pipefail
cd "$(dirname "$0")/.."
repo=once-ere/context-builder
url=https://github.com/once-ere/context-builder.git
sha=$(git rev-parse HEAD)
tag="hard-rules/$sha-$(date +%s)-$$"
make check
git diff --quiet HEAD --
gh auth status --hostname github.com >/dev/null
git push "$url" "HEAD:refs/tags/$tag"
# Delete only the temporary reference we created, never a moved tag.
cleanup() {
    if [ "$(git ls-remote "$url" "refs/tags/$tag" | cut -f1)" = "$sha" ]; then
        gh api --method DELETE "repos/$repo/git/refs/tags/$tag" >/dev/null ||
            echo "Could not remove temporary tag $tag" >&2
    fi
}
trap cleanup EXIT
deadline=$((SECONDS + 245))
while (( SECONDS < deadline )); do
    # Ignore unrelated check runs and require actual success, including on retry.
    result=$(gh api "repos/$repo/commits/$sha/check-runs?check_name=HARD%20RULES&filter=latest" \
        --jq '[.check_runs[] | select(.app.id == 15368 and .name == "HARD RULES")] | sort_by(.id) | last | [(.conclusion // "waiting"),(.html_url // "")] | @tsv')
    case "$result" in
        success*) echo "GitHub validated $sha $result"; exit 0 ;;
        waiting*) sleep 4 ;;
        *) echo "GitHub rejected $sha $result" >&2; exit 1 ;;
    esac
done
echo "Timed out awaiting GitHub validation of $sha. Main was not updated." >&2
exit 1
