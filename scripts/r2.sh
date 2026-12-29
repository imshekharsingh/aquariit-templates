#!/usr/bin/env bash
# Reel media in a PRIVATE Cloudflare R2 bucket (owner, 3 Nov 2026: the repo is public, so the GitHub releases showed every reel, posted
# or not). Only the signed-in app serves the bucket (src/worker.js, binding REELS); it has no public access and no r2.dev URL.
# Keys: v/<file> = MP4 and review/contact-sheet PNG (scripts/store-cleanup.mjs deletes them 15 days after upload, a film only once it has posted; an R2 rule deletes what is left at 30 days),
#       c/<file> = cover JPG, config JSON, QA text, the minutes meter, rendered-at.json (kept). techreel/ and study/ files sit in
#       a folder of that name under v/ or c/ (v/techreel/<slug>.mp4 ...); the app lists only the top level.
# Needs CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID in the environment and `npm ci` done (wrangler from package.json).
# Usage:
#   bash scripts/r2.sh ensure                 bucket exists, r2.dev access off, the 30-day rule on v/ (pipeline, every deploy)
#   bash scripts/r2.sh check                  ensure, then write, read back and delete a test object: prints R2_OK=yes or R2_OK=no
#   bash scripts/r2.sh put <file> [key]       upload one file (key defaults to v/ or c/ + its name, by extension)
#   bash scripts/r2.sh get <key> <file>       download one object
#   bash scripts/r2.sh faststart <list.json>   for each reel in the app's /api/showreels list (saved to list.json) with an MP4 uploaded less
#                                             than 14 days ago: moov atom first (-c copy, no re-encode), verified (moov before mdat, same
#                                             duration) before it is uploaded. The app plays the full MP4 (owner, 11 Nov 2026); no 720p copy
#   bash scripts/r2.sh promote <src> <dst> [backup]   (dst may be study/<name> to keep a copy as a Tests video, 2 Dec 2026)
#                                             make a kept render the reel the app plays (owner's choice, e.g. a preview r3 over render 1):
#                                             names without .mp4, folders allowed (src study/showreel-x-r3-preview, dst showreel-x, backup
#                                             study/showreel-x-r1-backup). The old dst MP4 and cover are copied to backup first; src goes to
#                                             v/<dst>.mp4 with the moov atom first (same duration checked) and a new cover (src's cover if it
#                                             has one, else the frame at 1.0 s). Only these keys are written; other reels are untouched
#   bash scripts/r2.sh cover <name> ['<json>']
#                                             a designed cover for a reel in the app (scripts/cover.mjs: a frame of v/<name>.mp4, a band, one or
#                                             two text lines). The recipe is the reel's "cover" in templates/showreels/captions.json, or the JSON
#                                             given here. The automatic cover is kept once as c/study/<name>-cover-auto.jpg (c/ is not deleted)
#   bash scripts/r2.sh migrate [--delete]     copy every asset of the reels, techreel and study releases into the bucket, verify each one
#                                             (downloaded back, same bytes); with --delete, then remove the verified assets from the releases
set -uo pipefail
B=${R2_BUCKET:-aquarii-reels}
RULE=expire-v-30d   # only a backstop since 26 Dec 2026: scripts/store-cleanup.mjs clears v/ after 15 days, but never a film that has not posted yet
OLD_RULE=expire-v-15d
REPO=${REPO:-imshekharsingh/aquariit-templates}
w() { npx --no-install wrangler "$@"; }

keyfor() { # file name, optional folder -> key
  case "$1" in *.mp4|*.png) echo "v/${2:+$2/}$1";; *) echo "c/${2:+$2/}$1";; esac
}
ctype() {
  case "$1" in *.mp4) echo video/mp4;; *.png) echo image/png;; *.jpg|*.jpeg) echo image/jpeg;; *.json) echo 'application/json; charset=utf-8';;
    *.txt) echo 'text/plain; charset=utf-8';; *) echo application/octet-stream;; esac
}

ensure() {
  local out
  out=$(w r2 bucket list 2>&1) || { echo "$out"; echo "::error::R2: could not list buckets (is R2 enabled, and does the token have R2 Edit?)"; return 1; }
  if ! grep -qE "^name:\s+$B\s*$" <<<"$out"; then
    echo "Creating R2 bucket $B"
    w r2 bucket create "$B" || { echo "::error::R2: could not create the bucket $B"; return 1; }
  fi
  out=$(w r2 bucket dev-url get "$B" 2>&1) || { echo "$out"; return 1; }
  if ! grep -q "is disabled" <<<"$out"; then echo "r2.dev access was on: turning it off"; w r2 bucket dev-url disable "$B" --force || return 1; fi
  out=$(w r2 bucket lifecycle list "$B" 2>&1) || { echo "$out"; return 1; }
  if ! grep -qE "^name:\s+$RULE\s*$" <<<"$out"; then
    echo "Adding the lifecycle rule $RULE (objects under v/ expire 30 days after upload)"
    w r2 bucket lifecycle add "$B" "$RULE" v/ --expire-days 30 --force || { echo "::error::R2: could not add the lifecycle rule"; return 1; }
    out=$(w r2 bucket lifecycle list "$B" 2>&1)
  fi
  # a problem here only warns: failing would deploy the app without its video store
  if ! grep -A4 -E "^name:\s+$RULE\s*$" <<<"$out"; then echo "::warning::R2: the 30-day rule is not listed, so the old 15-day rule stays"
  elif grep -qE "^name:\s+$OLD_RULE\s*$" <<<"$out"; then   # only once the new rule is in place
    echo "Removing the old rule $OLD_RULE"
    w r2 bucket lifecycle remove "$B" --name "$OLD_RULE" </dev/null || echo "::warning::R2: could not remove the old 15-day rule: a film can still go before it posts"
  fi
  echo "R2 bucket $B ready (private, v/ expires after 30 days at the latest)"
}

put() { # file [key]
  local f=$1 key=${2:-$(keyfor "$(basename "$1")")} i hold
  if [[ "$key" == v/study/* ]]; then   # the store is full (scripts/store-cleanup.mjs guard): tests of posted reels wait, a reel still to post never does
    hold=$(mktemp); rm -f "$hold"
    if get critical/store-full.json "$hold" && [ -s "$hold" ]; then
      local rc=0; node "$(dirname "${BASH_SOURCE[0]}")/store-hold.mjs" "$key" || rc=$?
      if [ "$rc" -eq 3 ]; then rm -f "$hold"; echo "::error::R2: $key was not uploaded. The video store is at its free limit, so test uploads wait until it is under 9.5 GB (it is looked at every hour)"; return 1; fi
    fi
    rm -f "$hold"
  fi
  for i in 1 2 3; do
    w r2 object put "$B/$key" --file "$f" --content-type "$(ctype "$key")" --remote --force </dev/null >/dev/null 2>"$RUNNER_TMP_ERR" && { echo "R2 put $key ($(stat -c%s "$f") bytes)"; return 0; }
    echo "R2 put $key failed (try $i):"; tail -5 "$RUNNER_TMP_ERR"; sleep $((i * 5))
  done
  echo "::error::R2: could not upload $key"; return 1
}
get() { w r2 object get "$B/$1" --file "$2" --remote </dev/null >/dev/null 2>&1; }

check() {
  ensure || { echo "R2_OK=no"; return 1; }
  local t; t=$(mktemp); echo "r2 check $(date -u +%FT%TZ)" > "$t"
  put "$t" v/_check.txt && get v/_check.txt "$t.back" && cmp -s "$t" "$t.back" || { echo "R2_OK=no (write or read-back failed)"; return 1; }
  w r2 object delete "$B/v/_check.txt" --remote --force </dev/null >/dev/null 2>&1 || true
  echo "R2_OK=yes"
}

migrate() {
  local del=${1:-} tag id total=0 okall=0 dir aid name size at key f n m
  local W; W=$(mktemp -d); : > "$W/stamps.tsv"
  for tag in reels techreel study; do
    id=$(gh api "repos/$REPO/releases/tags/$tag" -q .id 2>/dev/null) || { echo "$tag: no release"; continue; }
    gh api --paginate "repos/$REPO/releases/$id/assets?per_page=100" -q '.[] | [.id, .name, .size, .updated_at] | @tsv' > "$W/$tag.tsv"
    : > "$W/$tag.ok"; dir=""; [ "$tag" = reels ] || dir=$tag
    n=$(wc -l < "$W/$tag.tsv")
    exec 3< "$W/$tag.tsv"
    while IFS=$'\t' read -r -u 3 aid name size at; do
      key=$(keyfor "$name" "$dir"); f="$W/file"
      gh api -H 'Accept: application/octet-stream' "repos/$REPO/releases/assets/$aid" > "$f" || { echo "::warning::$tag/$name: download failed"; continue; }
      [ "$(stat -c%s "$f")" = "$size" ] || { echo "::warning::$tag/$name: downloaded $(stat -c%s "$f") bytes, expected $size"; continue; }
      put "$f" "$key" || continue
      get "$key" "$W/back" && cmp -s "$f" "$W/back" || { echo "::warning::$key: read-back differs"; continue; }
      printf '%s\t%s\n' "$aid" "$key" >> "$W/$tag.ok"
      [ "$tag" = reels ] && printf '%s\t%s\n' "$name" "$at" >> "$W/stamps.tsv"
    done
    exec 3<&-
    m=$(wc -l < "$W/$tag.ok"); total=$((total + n))
    echo "MIGRATED $tag: $m of $n assets copied and verified"
    [ "$m" = "$n" ] && okall=$((okall + m)) || echo "::warning::$tag: $((n - m)) assets were not copied; none of this release's assets are deleted"
    if [ "$del" = "--delete" ] && [ "$m" = "$n" ]; then
      while IFS=$'\t' read -r aid key; do gh api -X DELETE "repos/$REPO/releases/assets/$aid" >/dev/null && echo "deleted release asset -> $key"; done < "$W/$tag.ok"
      echo "RELEASE $tag: $(gh api "repos/$REPO/releases/$id/assets?per_page=100" -q 'length') assets left"
    fi
  done
  # the original render time of each reel (R2 stamps a copy with today's date): the app sorts and dates reels by it
  get c/rendered-at.json "$W/old.json" || echo '{}' > "$W/old.json"
  node -e '
    const fs = require("fs"), [o, s, out] = process.argv.slice(1), m = JSON.parse(fs.readFileSync(o, "utf8") || "{}"), at = {};
    const rows = fs.readFileSync(s, "utf8").split("\n").filter(Boolean).map((l) => l.split("\t"));
    for (const end of ["-cover.jpg", ".mp4"]) for (const [name, t] of rows) if (/^showreel-[a-z0-9-]+$/.test(name.slice(0, -end.length)) && name.endsWith(end)) at[name.slice(0, -end.length)] = t;   // the MP4 time wins
    fs.writeFileSync(out, JSON.stringify(Object.assign(m, at)));' "$W/old.json" "$W/stamps.tsv" "$W/rendered-at.json"
  put "$W/rendered-at.json" c/rendered-at.json
  echo "MIGRATED total: $okall of $total assets"
  [ "$okall" = "$total" ]
}

dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
faststart() { # list.json from /api/showreels (owner, 6 Nov 2026: videos were slow to start in the app)
  local W n up fixed=0 skipped=0 failed=0 at_json; W=$(mktemp -d); at_json="$W/at.json"; echo '{}' > "$at_json"
  node -e '
    const s = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8")).showreels || [], now = Date.now();
    for (const r of s) if (r.video) console.log([r.name, Math.floor((now - Date.parse(r.uploaded || r.at)) / 864e5), r.at].join("\t"));' "$1" > "$W/todo.tsv"
  echo "FASTSTART: $(wc -l < "$W/todo.tsv") reels with a video"
  exec 3< "$W/todo.tsv"
  while IFS=$'\t' read -r -u 3 n up at; do
    if [ "$up" -ge 14 ]; then echo "SKIP $n: uploaded $up days ago, R2 deletes it within a day"; skipped=$((skipped + 1)); continue; fi
    rm -f "$W/in.mp4" "$W/fs.mp4"
    get "v/$n.mp4" "$W/in.mp4" || { echo "::warning::$n: download failed"; failed=$((failed + 1)); continue; }
    local d0 d1
    d0=$(dur "$W/in.mp4")
    if node scripts/showreel/mp4boxes.mjs "$W/in.mp4" | grep -q MOOV_FIRST=yes; then echo "$n: moov already first"; skipped=$((skipped + 1)); continue; fi
    ffmpeg -y -loglevel error -i "$W/in.mp4" -map 0 -c copy -movflags +faststart "$W/fs.mp4" || { echo "::warning::$n: remux failed"; failed=$((failed + 1)); continue; }
    d1=$(dur "$W/fs.mp4")
    if ! node scripts/showreel/mp4boxes.mjs "$W/fs.mp4" --need-moov-first >/dev/null || [ "$(awk -v a="$d0" -v b="$d1" 'BEGIN{print (a-b<0.01 && b-a<0.01)}')" != 1 ]; then
      echo "::warning::$n: remuxed file failed its check (duration $d0 -> $d1)"; failed=$((failed + 1)); continue; fi
    # re-uploading dates the object today: keep its render time for the app's list (c/rendered-at.json, as for the migrated reels)
    node -e 'const fs=require("fs"),[f,n,a]=process.argv.slice(1),m=JSON.parse(fs.readFileSync(f,"utf8"));m[n]=a;fs.writeFileSync(f,JSON.stringify(m))' "$at_json" "$n" "$at"
    put "$W/fs.mp4" "v/$n.mp4" || { failed=$((failed + 1)); continue; }
    echo "FIXED $n: moov moved first, $(stat -c%s "$W/fs.mp4") bytes, ${d0}s"
    fixed=$((fixed + 1))
  done
  exec 3<&-
  if [ "$(cat "$at_json")" != '{}' ]; then
    get c/rendered-at.json "$W/old.json" || echo '{}' > "$W/old.json"
    node -e 'const fs=require("fs"),[o,a]=process.argv.slice(1),m=JSON.parse(fs.readFileSync(o,"utf8")||"{}"),n=JSON.parse(fs.readFileSync(a,"utf8"));for(const k in n) if(!(k in m)) m[k]=n[k];fs.writeFileSync(o,JSON.stringify(m))' "$W/old.json" "$at_json"
    put "$W/old.json" c/rendered-at.json
  fi
  echo "FASTSTART_DONE: fixed $fixed, skipped $skipped, failed $failed"
  [ "$failed" = 0 ]
}

promote() { # src dst [backup]: see the usage line above
  local src=$1 dst=$2 bak=${3:-} W d0 d1 b; W=$(mktemp -d)
  [[ "$src" =~ ^(study/)?showreel-[a-z0-9-]+$ && "$dst" =~ ^(study/)?showreel-[a-z0-9-]+$ && ( -z "$bak" || "$bak" =~ ^study/showreel-[a-z0-9-]+$ ) ]] || { echo "::error::promote: bad names"; return 1; }
  get "v/$src.mp4" "$W/src.mp4" || { echo "::error::promote: v/$src.mp4 not found"; return 1; }
  d0=$(dur "$W/src.mp4")
  if [ -n "$bak" ]; then
    get "v/$dst.mp4" "$W/old.mp4" || { echo "::error::promote: v/$dst.mp4 not found, nothing to back up"; return 1; }
    put "$W/old.mp4" "v/$bak.mp4" || return 1
    if get "c/$dst-cover.jpg" "$W/old.jpg"; then put "$W/old.jpg" "c/$bak-cover.jpg" || return 1; fi
    b=$(dur "$W/old.mp4"); echo "BACKUP v/$dst.mp4 -> v/$bak.mp4 (${b}s, $(stat -c%s "$W/old.mp4") bytes)"
  fi
  ffmpeg -y -loglevel error -i "$W/src.mp4" -map 0 -c copy -movflags +faststart "$W/new.mp4" || { echo "::error::promote: remux failed"; return 1; }
  d1=$(dur "$W/new.mp4")
  if ! node scripts/showreel/mp4boxes.mjs "$W/new.mp4" --need-moov-first >/dev/null || [ "$(awk -v a="$d0" -v b="$d1" 'BEGIN{print (a-b<0.01 && b-a<0.01)}')" != 1 ]; then
    echo "::error::promote: remuxed file failed its check (duration $d0 -> $d1)"; return 1; fi
  if ! get "c/$src-cover.jpg" "$W/cover.jpg"; then
    ffmpeg -y -loglevel error -ss 1.0 -i "$W/new.mp4" -frames:v 1 -q:v 2 "$W/cover.jpg" || { echo "::error::promote: no cover"; return 1; }; fi
  # a designed cover (the reel's "cover" in captions.json) replaces the frame; if it fails the frame stays
  node scripts/cover.mjs "$W/new.mp4" "$W/cover.jpg" --reel "$dst" || echo "::warning::promote: the designed cover failed; the automatic frame is used"
  put "$W/new.mp4" "v/$dst.mp4" || return 1
  put "$W/cover.jpg" "c/$dst-cover.jpg" || return 1
  get "v/$dst.mp4" "$W/back.mp4" && cmp -s "$W/new.mp4" "$W/back.mp4" || { echo "::error::promote: read-back differs"; return 1; }
  echo "PROMOTED v/$src.mp4 -> v/$dst.mp4 (${d1}s, $(stat -c%s "$W/new.mp4") bytes, moov first); cover $(stat -c%s "$W/cover.jpg") bytes"
  echo "PROMOTE_OK=yes"
}

cover() { # name [json]: see the usage line above
  local n=$1 json=${2:-} W; W=$(mktemp -d)
  [[ "$n" =~ ^showreel-[a-z0-9-]+$ ]] || { echo "::error::cover: bad name"; return 1; }
  get "v/$n.mp4" "$W/reel.mp4" || { echo "::error::cover: v/$n.mp4 not found (MP4s are deleted 15 days after upload)"; return 1; }
  if [ -n "$json" ]; then node scripts/cover.mjs "$W/reel.mp4" "$W/cover.jpg" --cover "$json" || return 1
  else node scripts/cover.mjs "$W/reel.mp4" "$W/cover.jpg" --reel "$n" || return 1; fi
  [ -s "$W/cover.jpg" ] || { echo "::error::cover: $n has no \"cover\" in templates/showreels/captions.json and no recipe was given"; return 1; }
  # keep the automatic cover once (a second run must not overwrite it with a designed one)
  if get "c/$n-cover.jpg" "$W/old.jpg"; then
    if get "c/study/$n-cover-auto.jpg" "$W/kept.jpg"; then echo "automatic cover already kept as c/study/$n-cover-auto.jpg"
    else put "$W/old.jpg" "c/study/$n-cover-auto.jpg" || return 1; fi
  fi
  put "$W/cover.jpg" "c/$n-cover.jpg" || return 1
  get "c/$n-cover.jpg" "$W/back.jpg" && cmp -s "$W/cover.jpg" "$W/back.jpg" || { echo "::error::cover: read-back differs"; return 1; }
  echo "COVER_OK=yes ($n, $(stat -c%s "$W/cover.jpg") bytes)"
}

lab() { # key name [seconds]: a small copy (540x960, with sound) and one picture of a stored film, kept for the app's Lab under c/lab/ (c/ is not cleaned up)
  local key=$1 name=$2 at=${3:-3} W; W=$(mktemp -d)
  [[ "$key" =~ ^(v|drafts)/[a-z0-9/-]+\.mp4$ && "$name" =~ ^showreel-[a-z0-9-]+-v[0-9]+$ && "$at" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { echo "::error::lab: bad names"; return 1; }
  get "$key" "$W/in.mp4" || { echo "::error::lab: $key not found"; return 1; }
  ffmpeg -y -loglevel error -i "$W/in.mp4" -vf scale=540:960 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "$W/lab.mp4" || { echo "::error::lab: could not make the copy"; return 1; }
  ffmpeg -y -loglevel error -ss "$at" -i "$W/in.mp4" -frames:v 1 -vf scale=540:960 -q:v 3 "$W/lab.jpg" && [ -s "$W/lab.jpg" ] || { echo "::error::lab: no picture at $at s"; return 1; }
  put "$W/lab.mp4" "c/lab/$name.mp4" && put "$W/lab.jpg" "c/lab/$name.jpg" || return 1
  echo "LAB_OK $key -> c/lab/$name.mp4 ($(stat -c%s "$W/lab.mp4") bytes, picture at $at s)"
}
RUNNER_TMP_ERR=$(mktemp)
cmd=${1:-}; shift || true
case "$cmd" in
  ensure) ensure;;
  check) check;;
  put) put "$@";;
  get) get "$@";;
  migrate) migrate "$@";;
  faststart) faststart "$@";;
  promote) promote "$@";;
  cover) cover "$@";;
  lab) lab "$@";;
  *) sed -n '2,27p' "$0"; exit 2;;
esac
