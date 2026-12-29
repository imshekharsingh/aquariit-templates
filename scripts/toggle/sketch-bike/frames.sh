#!/usr/bin/env bash
# One machine's share of the frames, kept in BL_OUT: bash frames.sh <part> <parts>
set -euo pipefail
cd "$(dirname "$0")"; STEP=$2 python3 bike_film.py anim "$1" 528 8 "$BL_OUT/frames"
