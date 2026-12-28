#!/usr/bin/env bash
# The kettle film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, the steam is a small fluid simulation, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow shapely. 404 drawn frames and two still pictures, about 2 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; w=${BL_OUT:-/tmp/sketch-kettle}; py=${PY:-python3}; mkdir -p "$w/plates"
"$py" snd_kettle.py "$w/mix.wav"
"$py" kettle_film.py anim 0 404 8 "$w/frames"
[ -f "$w/plates/brand.png" ] || "$py" kettle_film.py plates "$w/plates" 118
"$py" post_kettle.py "$w/frames" "$w/plates" "$out" "$w/mix.wav"
