#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
result=0
./scripts/validate-kb.sh || result=1
./scripts/check-freshness.sh --max-age-days "${KB_REVIEW_DAYS:-90}" || result=1
python3 scripts/kb.py retention --max-age-days "${KB_ARCHIVE_DAYS:-90}" || result=1
exit "$result"
