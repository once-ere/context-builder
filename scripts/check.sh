#!/bin/bash
# No typesetting, numerical calculation or network access is needed for this check.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh
python scripts/layout.py
python scripts/documents.py --gate
python archive/2026-12-24-stop/stop-record.py --gate
python archive/2026-12-24-amplitude-stop/stop-record.py --gate
python archive/2026-12-24-translation-stop/stop-record.py --gate
shasum -a 256 --check checks/evidence/rules.sha256
