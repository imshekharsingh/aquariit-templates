#!/usr/bin/env bash
# One machine's share of the 294 pictures: bash frames.sh <part> <parts>
set -euo pipefail
part=$1; parts=$2; W=$(mktemp -d); cp "$(cd "$(dirname "$0")" && pwd)"/* "$W/"; cd "$W"; gunzip -f ./*.raw.gz; gcc -DNEARR=5.5f -O3 -march=native -ffast-math -fopenmp ${DIV:+-DDIV=$DIV} film.c -o film -lm
mkdir -p "$BL_OUT/frames"; python3 - "$part" "$parts" > list <<'P'
import sys
pick=[p for p in ((k+230)%311 for k in range(311)) if not(4<=p<=6 or p in(11,12) or 25<=p<=28 or 112<=p<=117 or p>=309)]; assert len(pick)==294; p,n=map(int,sys.argv[1:])
print(*[f'{i}:{pick[i]/30:.6f}' for i in range(294) if i%n==p])
P
for x in $(cat list); do f="$BL_OUT/frames/f$(printf %04d "${x%%:*}").png"; [ -e "$f" ] || ./film "${x##*:}" | python3 -c "import sys;from PIL import Image;k=${DIV:-1};Image.frombytes('RGB',(1080//k,1920//k),sys.stdin.buffer.read()).save('$f')"; done
echo "FR $(ls "$BL_OUT/frames" | wc -l) drawings"
