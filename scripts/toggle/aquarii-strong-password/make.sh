#!/usr/bin/env bash
# showreel-aquarii-16-strong-password from its drawings (frames.sh; 198 at 12 a second) and its sound: bash make.sh <out.mp4>
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/aquarii-strong-password}
[ -d "$BL_OUT/ink" ] || bash frames.sh 0 1
python3 film-sound.py aquarii-strong-password
ffmpeg -v error -y -framerate 12 -i "$BL_OUT/ink/f%04d.png" -i "$BL_OUT/sound.wav" -vf fps=30,format=yuv420p -c:v libx264 -preset medium -crf 17 -maxrate 18M -bufsize 18M -c:a aac -b:a 256k -movflags +faststart -shortest "$out"
