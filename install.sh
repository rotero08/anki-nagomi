#!/bin/bash
# Puts the add-on into an Anki folder: install.sh [folder]. The settings that are there stay.
set -euo pipefail
cd "$(dirname "$0")"; to="${1:-${ANKI_BASE:-$HOME/.local/share/Anki2}}/addons21/nagomi"
mkdir -p "$to"
for f in __init__.py dialog.py palettes.py styles.py config.json manifest.json; do cp -f "nagomi/$f" "$to/$f"; done
echo "installed in $to"
