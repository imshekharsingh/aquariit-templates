#!/usr/bin/env bash
# The Walk more this year film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, words from post.py, sounds are placed recordings.
# film.py uses shoe.py and walk.py beside it. Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow. 420 frames, about 3 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/walkyear}; export PY=${PY:-python3}; mkdir -p "$BL_OUT/frames"
"$PY" snd_mix.py "$BL_OUT/mix.wav"
bash frames.sh 0 1
"$PY" post.py "$BL_OUT/frames" "$out" "$BL_OUT/mix.wav"
