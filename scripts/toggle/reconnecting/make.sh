#!/usr/bin/env bash
# Reconnecting, from its 374 pictures (frames.sh) and its sound: bash make.sh <out.mp4>
set -euo pipefail
out=$(realpath -m "$1"); here=$(cd "$(dirname "$0")" && pwd); export BL_OUT=${BL_OUT:-/tmp/reconnecting}; [ -d "$BL_OUT/frames" ] || bash "$here/frames.sh" 0 1
SND="$here/../snd" python3 -W ignore "$here/mix.py" "$BL_OUT/mix.wav" -3 > /dev/null
ffmpeg -v error -y -framerate 30 -i "$BL_OUT/frames/f%04d.png" -i "$BL_OUT/mix.wav" -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -r 30 -c:v libx264 -crf 16 -preset slow -aq-mode 3 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -maxrate 18M -bufsize 24M -c:a aac -b:a 256k -movflags +faststart -t 12.4667 "$out"
