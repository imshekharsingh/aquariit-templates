#!/usr/bin/env bash
# One machine's share of the drawings: light picture, object picture, then the pen; only the pen's drawings are kept. bash frames.sh <part> <parts>
set -euo pipefail
cd "$(dirname "$0")"; for m in lum id; do python3 anim.py $m aquarii-strong-password "$1" 198 "$2"; done; python3 film.py ink aquarii-strong-password "$1" 198 "$2"
rm -r "$BL_OUT/lum" "$BL_OUT/id"; echo "FR $(ls "$BL_OUT/ink" | wc -l) drawings"
