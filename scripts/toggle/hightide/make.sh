#!/usr/bin/env bash
# The hightide film from its source: bash make.sh <out.mp4>. Frames come from Blender's Python module, sounds are placed recordings.
# Needs ffmpeg and Python 3.13 with: pip install bpy==5.3.1 numpy scipy pillow. 375 frames, about 6 hours on 4 cores; stop and run again to continue.
set -euo pipefail
out=$(realpath -m "$1"); cd "$(dirname "$0")"; export BL_OUT=${BL_OUT:-/tmp/hightide}; export PY=${PY:-python3}; mkdir -p "$BL_OUT/frames"
K=87   # the loop starts at picture 87 (2.9 s), where the crab is already climbing; picture and sound turn together
"$PY" snd_mix.py "$BL_OUT/mix0.wav"
"$PY" -c "import sys,numpy as np;from scipy.io import wavfile;r,x=wavfile.read(sys.argv[1]);wavfile.write(sys.argv[2],r,np.roll(x,-int(sys.argv[3])*r//30,axis=0))" "$BL_OUT/mix0.wav" "$BL_OUT/mix.wav" $K
bash frames.sh 0 1
ffmpeg -v error -y -framerate 30 -i "$BL_OUT/frames/f%04d.png" -filter_complex "[0:v]scale=1080:1920:flags=lanczos:out_color_matrix=bt709,split[a][b];[a]trim=start_frame=$K,setpts=PTS-STARTPTS[x];[b]trim=end_frame=$K,setpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=1[v]" -map "[v]" -r 30 -c:v libx264 -preset medium -crf 17 -maxrate 18M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$BL_OUT/silent.mp4"
ffmpeg -v error -y -i "$BL_OUT/silent.mp4" -i "$BL_OUT/mix.wav" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$out"
