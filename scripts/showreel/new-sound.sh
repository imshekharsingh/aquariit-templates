#!/usr/bin/env bash
# A new sound on a finished web-scene film, its pictures untouched (31 Dec 2026): bash scripts/showreel/new-sound.sh <config.json> <stored.mp4> <out.mp4>
# Reads the scene's own sound list (window.CUES.foley), mixes and levels it as showreel.yml does, and puts it on the stored film with -c:v copy.
# Stops unless the picture stream is byte for byte the same before and after. Only for scenes without a voice, made of recordings (foley).
set -euo pipefail
CFG=$1; IN=$2; OUT=$3; W=$(mktemp -d); SEEK=$(python3 -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('' if d.get('voice') else d['seek'])" "$CFG")
[ -n "$SEEK" ] || { echo "::error::this film has a voice: render it again instead"; exit 1; }
node - "$PWD/$SEEK" "$W/cues.json" <<'N'
const { chromium } = require('playwright'), fs = require('fs');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + process.argv[2] + '?t=0'); await p.waitForFunction(() => window.CUES && window.CUES.foley, null, { timeout: 60000 });
  fs.writeFileSync(process.argv[3], JSON.stringify(await p.evaluate(() => window.CUES))); await b.close(); })().catch((e) => { console.error(e.message); process.exit(1); });
N
python3 scripts/showreel/sound.py "$W/cues.json" "$W/mix.wav"
lufs() { ffmpeg -hide_banner -i "$1" -af "${2:+$2,}ebur128=peak=true" -f null - 2>&1 | awk '/^ +I:/{i=$2} /^ +Peak:/{p=$2} END{print i, p}'; }
EQ="highpass=f=55,equalizer=f=200:t=q:w=1.2:g=-3,equalizer=f=3000:t=q:w=1:g=2"; read -r I _ <<<"$(lufs "$W/mix.wav" "$EQ")"; G=$(python3 -I -c "print(round(-13.8 - ($I), 2))")
for PASS in 1 2 3; do
  ffmpeg -y -loglevel error -i "$IN" -i "$W/mix.wav" -map 0:v -map 1:a -c:v copy -af "$EQ,volume=${G}dB,alimiter=limit=0.7:attack=5:release=60:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$W/out.mp4"
  read -r I P <<<"$(lufs "$W/out.mp4")"; echo "pass $PASS: gain $G dB, $I LUFS, true peak $P dBTP"
  D=$(python3 -I -c "print(round(min(3, -13.9 - ($I)), 2))"); python3 -I -c "import sys; sys.exit(0 if $D > .15 else 1)" || break; [ "$PASS" = 3 ] || G=$(python3 -I -c "print(round($G + $D, 2))")
done
python3 -I -c "import sys; sys.exit(0 if -15 <= $I <= -13 and $P <= -1 else 1)" || { echo "::error::sound out of range: $I LUFS, $P dBTP"; exit 1; }
pic() { ffmpeg -v error -i "$1" -map 0:v -c copy -f "$2" - | sha256sum | cut -c1-32; }
A=$(pic "$IN" h264); B=$(pic "$W/out.mp4" h264); FA=$(pic "$IN" framehash); FB=$(pic "$W/out.mp4" framehash)
echo "PICTURES before $A, after $B; frame list before $FA, after $FB"
[ "$A" = "$B" ] && [ "$FA" = "$FB" ] || { echo "::error::the pictures changed"; exit 1; }
d() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
python3 -I -c "import sys; sys.exit(0 if abs($(d "$IN") - $(d "$W/out.mp4")) < .1 else 1)" || { echo "::error::the length changed"; exit 1; }
mv "$W/out.mp4" "$OUT"; echo "PICTURES IDENTICAL: yes. OLD sha256 $(sha256sum "$IN" | cut -c1-16) -> NEW sha256 $(sha256sum "$OUT" | cut -c1-16)"
