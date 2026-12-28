#!/bin/bash
# Makes nagomi.ankiaddon, the file that Anki installs.
set -euo pipefail
cd "$(dirname "$0")/nagomi"; rm -f ../nagomi.ankiaddon
zip -qr -X ../nagomi.ankiaddon . -x '*__pycache__*' meta.json
echo "$(realpath ../nagomi.ankiaddon)"
