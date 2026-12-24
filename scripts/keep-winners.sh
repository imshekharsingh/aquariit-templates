#!/usr/bin/env bash
# Keep the winners (client, 19 Dec 2026: "keep the reels ... those end up with really good views such as 10k minimum" and "use those as trial
# when we can"). Reel MP4s under v/ expire 15 days after upload (scripts/r2.sh); a reel that reaches KEEP_VIEWS (default 1,500; 10,000 until 24 Dec 2026, which no reel reached inside its 15 days, so nothing was ever kept and reposts had only Instagram's 720p copy) views is copied
# once to c/keep/<reel>.mp4 (c/ is kept), listed in c/keep/index.json { reel: { views, kept } }, so it can be reposted as a trial reel months later.
# Run by "Instagram collect" (.github/workflows/ig-collect.yml) after each full collect, reading the "Reels (newest first)" lines of collect.log
# (date | template | views | reach | ...). A winner whose v/ file already expired prints KEEP MISSING: pull it back with reel-study.yml
# restore="<reel> <YYYY-MM-DD>" (Instagram's copy), and the next collect keeps it.
# Usage:  bash scripts/keep-winners.sh scan <collect.log>     KEEP lines; uploads new winners (needs CLOUDFLARE_* and npm ci for wrangler)
#         bash scripts/keep-winners.sh list <collect.log>     the winners only, no R2 (a dry look)
#         bash scripts/keep-winners.sh restore <reel>         c/keep/<reel>.mp4 back to v/<reel>.mp4 (the app plays it, ig-publish trial posts it)
set -uo pipefail
KEEP_VIEWS=${KEEP_VIEWS:-1500}
MIN_BYTES=2500000   # Instagram's own copies are 720p and under 1.5 MB; our renders are 4 MB and up. Only a render is kept
D=$(cd "$(dirname "$0")" && pwd)
winners(){ grep -oE '\| showreel-[a-z0-9-]+ \| [0-9]+ \|' "$1" | awk -v min="$KEEP_VIEWS" -F' \\| ' '{ gsub(/[| ]/, "", $1); gsub(/[| ]/, "", $2); n = $1; v = $2 + 0; if (v >= min && (!(n in best) || v > best[n])) best[n] = v } END { for (n in best) print n, best[n] }' | sort; }
case "${1:-}" in
  list) winners "$2" | sed 's/^/KEEP WINNER /' ;;
  scan)
    W=$(winners "$2"); [ -n "$W" ] || { echo "KEEP: no reel at ${KEEP_VIEWS}+ views"; exit 0; }
    T=$(mktemp -d); bash "$D/r2.sh" get c/keep/index.json "$T/index.json" >/dev/null 2>&1 || echo '{}' > "$T/index.json"; changed=0
    while read -r n v <&3; do   # fd 3: wrangler reads stdin
      if node -e 'const i=require(process.argv[1]);process.exit(i[process.argv[2]]?0:1)' "$T/index.json" "$n"; then
        node -e 'const f=process.argv[1],i=require(f);i[process.argv[2]].views=Math.max(+process.argv[3],i[process.argv[2]].views||0);require("fs").writeFileSync(f,JSON.stringify(i,null,1))' "$T/index.json" "$n" "$v"; changed=1
        echo "KEEP HAVE $n ($v views)"; continue; fi
      # first posted over 15 days ago: the file it was posted from has expired, so whatever is under v/ now is a redraw or Instagram's copy
      if ! node -e 'const c=JSON.parse(require("fs").readFileSync(process.argv[1]))[process.argv[2]];process.exit(c&&c.postOn&&Date.now()-Date.parse(c.postOn)<15*864e5?0:1)' "$D/../templates/showreels/captions.json" "$n"; then echo "KEEP OLD $n ($v views): its original has expired"; continue; fi
      if bash "$D/r2.sh" get "v/$n.mp4" "$T/$n.mp4" >/dev/null 2>&1 && [ -s "$T/$n.mp4" ]; then
        if [ "$(stat -c%s "$T/$n.mp4")" -lt "$MIN_BYTES" ]; then echo "KEEP SMALL $n ($v views): the stored file is Instagram's copy, not kept"; rm -f "$T/$n.mp4"; continue; fi
        bash "$D/r2.sh" put "$T/$n.mp4" "c/keep/$n.mp4" >/dev/null || { echo "::warning::KEEP: upload of $n failed"; continue; }
        node -e 'const f=process.argv[1],i=require(f);i[process.argv[2]]={views:+process.argv[3],kept:new Date().toISOString().slice(0,10)};require("fs").writeFileSync(f,JSON.stringify(i,null,1))' "$T/index.json" "$n" "$v"; changed=1
        echo "KEEP NEW $n ($v views): c/keep/$n.mp4"
      else echo "KEEP MISSING $n ($v views): v/$n.mp4 has expired; run reel-study.yml restore=\"$n <posted YYYY-MM-DD>\" and the next collect keeps it"; fi
    done 3<<<"$W"
    [ "$changed" = 1 ] && bash "$D/r2.sh" put "$T/index.json" c/keep/index.json >/dev/null; rm -rf "$T" ;;
  restore)
    n=${2:-}; [[ "$n" =~ ^showreel-[a-z0-9-]{1,60}$ ]] || { echo "::error::restore <showreel-name>"; exit 1; }
    T=$(mktemp -d); bash "$D/r2.sh" get "c/keep/$n.mp4" "$T/$n.mp4" >/dev/null 2>&1 && [ -s "$T/$n.mp4" ] || { echo "KEEP: no kept copy of $n"; rm -rf "$T"; exit 1; }
    bash "$D/r2.sh" put "$T/$n.mp4" "v/$n.mp4" >/dev/null && echo "KEEP RESTORED $n: c/keep -> v/$n.mp4 (our master, not Instagram's re-encode)"; rm -rf "$T" ;;
  *) sed -n 2,11p "$0"; exit 1 ;;
esac
