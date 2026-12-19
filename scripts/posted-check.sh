#!/usr/bin/env bash
# Posted check for sessions (client, 19 Dec 2026: "It had been posted for a while now, is no one checking on this?").
# The client posts every reel himself. Right after a reel's slot (and whenever a session wants to know), run:
#   bash scripts/posted-check.sh            start the read-only post check (ig-collect.yml post_check=true) and print its POSTED / NOT POSTED lines
#   bash scripts/posted-check.sh --last     only print the lines of the newest finished post check (the app's timer starts one every 30-60 min)
# A POSTED line with "(marked)" means the app already shows the reel as Posted at Instagram's time. Nothing is ever posted; needs the gh CLI.
set -euo pipefail
R=imshekharsingh/aquariit-templates W=ig-collect.yml
lines() { local job; job=$(gh api "repos/$R/actions/runs/$1/jobs" -q '.jobs[0].id'); gh api "repos/$R/actions/jobs/$job/logs" | sed -E 's/^[0-9TZ:.-]+ //' | grep -E '^(NOT POSTED|POSTED|⚠|✗)' || echo "no POSTED lines in run $1"; }
if [ "${1:-}" != "--last" ]; then
  since=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  gh api -X POST "repos/$R/actions/workflows/$W/dispatches" -f ref=main -F 'inputs[post_check]=true' >/dev/null
  echo "post check started; waiting (about 1-2 min)..."
  for i in $(seq 1 40); do
    sleep 10
    id=$(gh api "repos/$R/actions/workflows/$W/runs?event=workflow_dispatch&per_page=5" -q "[.workflow_runs[] | select(.created_at >= \"$since\")] | last | .id // empty")
    [ -n "$id" ] || continue
    st=$(gh api "repos/$R/actions/runs/$id" -q '.status')
    [ "$st" = completed ] && { echo "run $id"; lines "$id"; exit 0; }
  done
  echo "the post check did not finish in time; run: bash scripts/posted-check.sh --last"; exit 1
fi
for id in $(gh api "repos/$R/actions/workflows/$W/runs?status=success&per_page=6" -q '.workflow_runs[].id'); do   # the nightly full collect prints no POSTED lines: skip it
  out=$(lines "$id"); case "$out" in "no POSTED lines"*) continue;; esac
  echo "run $id ($(gh api "repos/$R/actions/runs/$id" -q '.run_started_at'))"; echo "$out"; exit 0
done
echo "no recent post check found"
