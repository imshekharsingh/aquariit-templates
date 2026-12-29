#!/usr/bin/env bash
# Aquarii film 1 from its drawings (frames.sh; 473 at 12 a second) and its sound: bash make.sh <out.mp4>
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/busiest-day}
[ -d "$BL_OUT/ink" ] || bash frames.sh 0 1
python3 mix.py
ffmpeg -v error -y -framerate 12 -i "$BL_OUT/ink/f%04d.png" -i "$BL_OUT/sound.wav" -vf fps=30,format=yuv420p -c:v libx264 -preset slow -crf 17 -maxrate 18M -bufsize 18M -c:a aac -b:a 256k -movflags +faststart -shortest "$out"
