#!/usr/bin/env bash
# The fan film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, the paper is a small cloth simulation, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow shapely. 558 frames, about 2 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; w=${BL_OUT:-/tmp/sketch-fan}; py=${PY:-python3}; mkdir -p "$w"
"$py" snd_fan.py "$w/mix.wav"
"$py" fan_film.py anim 0 558 8 "$w/frames"
"$py" post_fan.py "$w/frames" "$out" "$w/mix.wav"
