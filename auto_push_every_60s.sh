#!/bin/bash
# The same publisher handles both one-time and periodic publication to main.
set -eu
cd "$(dirname "$0")"
exec ./push_to_main.sh "$@"
