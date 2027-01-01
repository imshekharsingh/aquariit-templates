#!/usr/bin/env bash
# One machine's share of the 330 pictures: bash frames.sh <part> <parts>
set -euo pipefail
part=$1; parts=$2; W=$(mktemp -d); cp "$(cd "$(dirname "$0")" && pwd)"/* "$W/"; cd "$W"; gunzip -f ./*.raw.gz; gcc -O3 -march=native -ffast-math -fopenmp ${DIV:+-DDIV=$DIV} film.c -o film -lm
mkdir -p "$BL_OUT/frames"; python3 - "$part" "$parts" > list <<'P'
import sys
pick=list(range(174))+list(range(174,235,2))+list(range(235,360)); p,n=map(int,sys.argv[1:]); assert len(pick)==330
print(*[f'{i}:{pick[i]/30:.6f}' for i in range(330) if i%n==p])
P
for x in $(cat list); do f="$BL_OUT/frames/f$(printf %04d "${x%%:*}").png"; [ -e "$f" ] || ./film "${x##*:}" | python3 -c "import sys;from PIL import Image;k=${DIV:-1};Image.frombytes('RGB',(1080//k,1920//k),sys.stdin.buffer.read()).save('$f')"; done
echo "FR $(ls "$BL_OUT/frames" | wc -l) drawings"
