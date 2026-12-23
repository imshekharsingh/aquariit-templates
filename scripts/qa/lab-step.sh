#!/usr/bin/env bash
# LAB lines after Output QA (owner, 2 Dec 2026). REPORT ONLY: this script always exits 0 and never touches the Output QA result. Its OWNERCHECK lines (N5, N7, N14) are read by the Draft workflow and the Showreel workflow, which fail on an OWNERCHECK FAIL.
#   bash scripts/qa/lab-step.sh <final mp4> <reel name e.g. showreel-56-viewport or showreel-tech-<slug>> [outdir]
# Finds the channel and the channel's previous posted reel in templates/showreels/captions.json, fetches that MP4 from R2 when it is still there
# (R2 keeps MP4s 15 days; otherwise "LAB ground hue: not measured"), then runs scripts/qa/lab-lines.py: LAB lines go to the log, the job summary,
# <outdir>/lab-lines.txt, <outdir>/lab-full.txt and review/<channel>/<name>.md in the runner's checkout (upload <outdir> as the "lab" artifact).
MP4="$1"; NAME="$2"; OUT="${3:-lab-out}"; mkdir -p "$OUT"
{
  python3 -m pip install --quiet numpy 2>/dev/null
  command -v tesseract >/dev/null || echo "LAB note: no tesseract on this runner, the keyword jump will say not measured"
  INFO=$(python3 -I - "$NAME" <<'PY'
import json, sys
d = json.load(open('templates/showreels/captions.json')); n = sys.argv[1]; e = d.get(n, {}); ch = e.get('channel', 'web'); po = e.get('postOn') or '9999-12-31'
c = sorted([(v['postOn'], k) for k, v in d.items() if v.get('channel') == ch and v.get('postOn') and v['postOn'] < po and k != n and not v.get('hidden') and v['postOn'] < '2099'], reverse=True)
print(ch, ' '.join(k for _, k in c[:3]))
PY
)
  CH=${INFO%% *}; PREVS=${INFO#* }; PREV=
  for p in $PREVS; do
    case "$p" in showreel-tech-*) KEY="v/techreel/${p#showreel-tech-}.mp4";; *) KEY="v/$p.mp4";; esac
    if bash scripts/r2.sh get "$KEY" "$OUT/prev.mp4" >/dev/null 2>&1 && [ -s "$OUT/prev.mp4" ]; then PREV="$OUT/prev.mp4"; echo "LAB note: previous $CH reel is $p"; break; fi
  done
  REV="review/$CH/$NAME.md"; [ -f "$REV" ] || REV=
  MODE=$(node scripts/story-gate.mjs --mode "$NAME" 2>/dev/null || echo WARN)
  python3 -I scripts/qa/lab-lines.py "$MP4" --channel "$CH" --mode "$MODE" ${PREV:+--prev "$PREV"} ${REV:+--review "$REV"} --summary "${GITHUB_STEP_SUMMARY:-/dev/null}" --full "$OUT/lab-full.txt" | tee "$OUT/lab-lines.txt"
  # LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs): from LEAN_FROM only N14 (effects drown the voice) can fail; N5 / N7 (hit sync, move speed) are taste, reported
  if node --input-type=module -e 'import {isLean} from "./scripts/lean.mjs"; import {readFileSync} from "node:fs"; process.exit(isLean(JSON.parse(readFileSync("templates/showreels/captions.json","utf8"))[process.argv[1]]) ? 0 : 1)' "$NAME" 2>/dev/null; then
    sed -i -E 's/^OWNERCHECK (N5|N7) FAIL: /OWNERCHECK \1 WARN: taste, reported, not blocking (lean mode): /' "$OUT/lab-lines.txt" && echo "LAB note: lean mode, N5/N7 report only"; fi
  [ -n "$REV" ] && cp "$REV" "$OUT/review-with-lab.md"
  rm -f "$OUT/prev.mp4"
} || echo "LAB all: not measured (lab step failed, report only)"
exit 0
