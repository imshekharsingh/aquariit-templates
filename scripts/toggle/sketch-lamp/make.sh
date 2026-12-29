#!/usr/bin/env bash
# The lamp film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow. 606 frames, about 2.5 hours on 4 cores; stop and run again to continue.
# PAL=graphite makes the dark version. BL_OUT keeps the frames (default /tmp/sketch-lamp).
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_W=1080 BL_H=1920 BL_OUT=${BL_OUT:-/tmp/sketch-lamp}; py=${PY:-python3}
mkdir -p "$BL_OUT"
"$py" snd_film.py "$BL_OUT/mix.wav"
"$py" film.py anim 0 606 8
"$py" post.py "$BL_OUT/fr_lamp" "$out" "$BL_OUT/mix.wav"
