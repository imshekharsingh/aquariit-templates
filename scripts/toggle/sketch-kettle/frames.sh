#!/usr/bin/env bash
# One machine's share of the frames, kept in BL_OUT: bash frames.sh <part> <parts>. The last one also makes the two still pictures.
set -euo pipefail
cd "$(dirname "$0")"; STEP=$2 python3 kettle_film.py anim "$1" 404 8 "$BL_OUT/frames"
[ "$1" != "$(($2 - 1))" ] || { mkdir -p "$BL_OUT/plates"; python3 kettle_film.py plates "$BL_OUT/plates" 118; }
