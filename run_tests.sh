#!/usr/bin/env bash
# From project root: chmod +x run_tests.sh && ./run_tests.sh
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -d .venv ]]; then
  python3 -m venv .venv
fi
# shellcheck source=/dev/null
source .venv/bin/activate
pip install -q -r requirements.txt
python -m playwright install chromium
pytest "$@"
