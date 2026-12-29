#!/usr/bin/env bash
# The headphones film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow shapely. 528 frames, about 3 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; w=${BL_OUT:-/tmp/sketch-headphones}; py=${PY:-python3}; mkdir -p "$w"
"$py" snd_head.py "$w/mix.wav"
"$py" head_film.py anim 0 528 8 "$w/frames"
"$py" post.py "$w/frames" "$out" "$w/mix.wav"
