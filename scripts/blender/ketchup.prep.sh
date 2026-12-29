#!/usr/bin/env bash
# The ketchup's sauce, worked out once for all render parts (blender.yml, job "prep"): one folder of pictures' points per shot in BL_KEEP.
set -euo pipefail
cd "$(dirname "$0")"
pip install --quiet taichi==1.7.4 numpy scipy==1.16.3 scikit-image==0.26.0
for shot in flood neck shake pour; do
  start=$(date +%s); python -W ignore ketchup_flow.py "$shot" "$BL_KEEP/$shot" > sauce.log 2>&1 || { tail -20 sauce.log; exit 1; }
  echo "$shot: $(ls "$BL_KEEP/$shot" | wc -l) pictures, $(( $(date +%s) - start )) s"
done
