#!/usr/bin/env bash
# One machine's share of the drawings: light picture, object picture, then the pen; only the pen's drawings are kept. bash frames.sh <part> <parts>
set -euo pipefail
cd "$(dirname "$0")"; python3 world.py lum "$1" 473 "$2"; python3 world.py id "$1" 473 "$2"; python3 pen.py "$1" 473 "$2"
rm -r "$BL_OUT/lum" "$BL_OUT/id"; for f in "$BL_OUT"/ink/*.png; do mv "$f" "$(dirname "$f")/f$(basename "$f")"; done; echo "FR $(ls "$BL_OUT/ink" | wc -l) drawings"
