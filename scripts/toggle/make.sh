#!/usr/bin/env bash
# One re.toggle piece from its source to a finished reel: film.c draws every frame, mix.py places real CC0 recordings on the same clock.
# Usage: bash scripts/toggle/make.sh <piece> <out.mp4>     needs gcc, ffmpeg, python3 with numpy, scipy, pillow and scikit-image
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); piece=$1; out=$(realpath -m "$2")
# A piece with its own make.sh (a Blender film, 29 Dec 2026) is made by that; see `parts` in .github/workflows/toggle-film.yml
if [[ "$piece" =~ ^[a-z0-9-]+$ && -f "$here/$piece/make.sh" ]]; then bash "$here/$piece/make.sh" "$out"; exit; fi
[[ "$piece" =~ ^[a-z0-9-]+$ && -f "$here/$piece/film.c" ]] || { echo "no piece called $piece"; exit 1; }
W=$(mktemp -d); cp -r "$here/$piece/." "$W/"; cd "$W"
gunzip -f ./*.raw.gz
for id in $(grep -ohE "\b[0-9]{5,6}\b" mix.py wind 2>/dev/null | sort -u); do [ -f "$here/snd/$id.flac" ] && ffmpeg -v error -y -i "$here/snd/$id.flac" -c:a pcm_s16le "$id.wav"; done
[ ! -f before.sh ] || bash -euo pipefail before.sh
gcc -O3 -march=native -ffast-math -fopenmp film.c -o film -lm
./film $(cat args) | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709 -c:v libx264 $(cat encode 2>/dev/null || echo -crf 14 -preset medium) -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart silent.mp4
python3 -W ignore mix.py >/dev/null
ffmpeg -v error -y -i silent.mp4 -i mix.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$out"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv "$out"
ffmpeg -hide_banner -nostats -i "$out" -vn -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
