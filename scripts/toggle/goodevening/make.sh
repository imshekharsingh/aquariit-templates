#!/usr/bin/env bash
# The goodevening film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow. 480 frames, about 6 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/goodevening}; export PY=${PY:-python3}; mkdir -p "$BL_OUT/frames"
"$PY" snd_mix.py "$BL_OUT/mix.wav"
bash frames.sh 0 1
ffmpeg -v error -y -framerate 30 -i "$BL_OUT/frames/f%04d.png" -vf scale=1080:1920:flags=lanczos:out_color_matrix=bt709 -c:v libx264 -preset medium -crf 17 -maxrate 18M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$BL_OUT/silent.mp4"
ffmpeg -v error -y -i "$BL_OUT/silent.mp4" -i "$BL_OUT/mix.wav" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$out"
