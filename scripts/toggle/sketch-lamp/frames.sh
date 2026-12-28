#!/usr/bin/env bash
# One machine's share of the frames, kept in BL_OUT: bash frames.sh <part> <parts>
cd "$(dirname "$0")" && BL_W=1080 BL_H=1920 python3 film.py anim 0 606 8 "$1" "$2"
