#!/usr/bin/env bash
# The ketchup's sauce, worked out once for all render parts (blender.yml, job "prep"): one folder of pictures' points per shot in BL_KEEP.
set -euo pipefail
cd "$(dirname "$0")"
pip install --quiet taichi==1.7.4 numpy scipy==1.16.3 scikit-image==0.26.0
# a redo of one stretch (FIRST to FRAMES) works out only the shots it touches: first picture of each shot, and the one after its last
for row in "flood 0 80" "neck 80 237" "shake 237 339" "pour 339 9999"; do
  read -r shot a b <<< "$row"; { [ "${FIRST:-0}" -lt "$b" ] && [ "${FRAMES:-9999}" -gt "$a" ]; } || { echo "$shot: not in this stretch"; continue; }
  start=$(date +%s); python -W ignore ketchup_flow.py "$shot" "$BL_KEEP/$shot" > sauce.log 2>&1 || { tail -20 sauce.log; exit 1; }
  echo "$shot: $(ls "$BL_KEEP/$shot" | wc -l) pictures, $(( $(date +%s) - start )) s"
done
