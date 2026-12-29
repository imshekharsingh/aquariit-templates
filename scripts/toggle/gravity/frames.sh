#!/usr/bin/env bash
# One machine's share of the frames, kept in BL_OUT: bash frames.sh <part> <parts>
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p "$BL_OUT/frames"; ln -sfn "$BL_OUT/frames" "$BL_OUT/fr"
PCT=100 "${PY:-python3}" film.py anim 0 381 12 "$1" "$2"
