#!/usr/bin/env bash
# Only the changed seconds of a finished web-scene film (31 Dec 2026): bash scripts/showreel/new-part.sh <config.json> <stored.mp4> <out.mp4> <from s> <to s> [narration.wav words.json]
# Draws them, and a fifth of a second on both sides to compare, then scripts/join-part.py puts them into the stored film. Its sound stays (new-sound.sh changes that).
set -euo pipefail
CFG=$1; IN=$2; OUT=$3; W=$(mktemp -d)
if python3 -I -c "import json,sys; sys.exit(0 if json.load(open(sys.argv[1])).get('voice') else 1)" "$CFG"; then
  [ -s "${6:-}" ] && [ -s "${7:-}" ] || { echo "::error::this film has a voice: give its narration.wav and words.json"; exit 1; }
  python3 scripts/showreel/same-voice.py "$6" "$IN"; export VOICE_WORDS=$7
fi
N=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$IN")
read -r A LEN FIRST LAST AT < <(python3 -I - "$CFG" "$N" "$4" "$5" <<'P'
import json, sys
fps, n = json.load(open(sys.argv[1])).get('fps') or 60, int(sys.argv[2])
first, last = round(float(sys.argv[3]) * fps), min(n, round(float(sys.argv[4]) * fps)) - 1
if not 0 <= first <= last: sys.exit('::error::from and to do not lie in the film')
at, end = max(0, first - round(fps / 5)), min(n, last + 1 + round(fps / 5))
print(at / fps, (end - at) / fps, first, last, at)
P
)
[ -n "${AT:-}" ] || exit 1
node scripts/showreel/seek.mjs "$CFG" "$W/part.mp4" --from "$A" --seconds "$LEN"
python3 scripts/join-part.py "$IN" "$W/part.mp4" "$OUT" "$FIRST" "$LAST" "$AT"
