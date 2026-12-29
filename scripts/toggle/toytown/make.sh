#!/usr/bin/env bash
# The toytown film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow. 495 frames, about 6 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/toytown}; export PY=${PY:-python3}; mkdir -p "$BL_OUT/frames"
"$PY" snd_mix.py "$BL_OUT/mix.wav"
bash frames.sh 0 1
# the still night and the early morning run at double speed: these pictures are left out, 447 stay
skip=" 139 141 143 145 147 149 151 153 155 157 159 161 163 165 167 169 171 173 175 177 179 181 183 185 187 189 191 193 195 197 224 226 228 230 232 234 236 238 240 242 244 246 248 250 252 254 256 258 "
rm -rf "$BL_OUT/film"; mkdir -p "$BL_OUT/film"; n=0
for i in $(seq 0 494); do case "$skip" in *" $i "*) ;; *) ln -s "$BL_OUT/frames/f$(printf %04d "$i").png" "$BL_OUT/film/f$(printf %04d "$n").png"; n=$((n+1));; esac; done
ffmpeg -v error -y -framerate 30 -i "$BL_OUT/film/f%04d.png" -vf scale=1080:1920:flags=lanczos:out_color_matrix=bt709 -c:v libx264 -preset medium -crf 17 -maxrate 18M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$BL_OUT/silent.mp4"
ffmpeg -v error -y -i "$BL_OUT/silent.mp4" -i "$BL_OUT/mix.wav" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$out"
