---
name: studio-draft-check
description: 'Builder step after every Draft: put the draft video in the app, tell the owner chat "draft #n of <name> is in the app", stop until the client reacts (Good / Not yet) or the owner chat makes the cut-off call; on Not yet apply the note with the reviewer''s fix list, re-check the locked list, make the next draft; stop after 2 Not yet rounds and report. Our own skill (11 Dec 2026).'
---

# Studio draft check, skill v1.2 (12 Dec 2026)

Why: the client cannot judge motion from stills, and no model here can watch video in real time or hear sound. The client's 10 seconds on the DRAFT VIDEO on a phone is
the strongest check we have (design/archive/draft-check.md). The gate that enforces it before the render: design/archive/client-gate.md (scripts/client-gate.mjs). Hand-overs: studio-handover.

## Finish draft (client, 18 Dec 2026; design/runbook-reels.md "Turnaround")
The likely-last draft (every client note locked, CLIENT NOTES n of n hold and CRITIC: READY on the fixed quick draft) is made with the Showreel workflow `finish=yes` and sent as the next draft (`look-board.yml cmd=draft arg="<reel> <render run id> <n>"` after its full-size look). The client's Good on it posts that file: no second render.

## Before any draft: the look board and 5 s clip (client, 16 Dec 2026, every channel)
No draft runs on an unpicked look. `node scripts/look-board.mjs board <spec.json>` -> stop; `status <reel>` reads the pick; then `clip <reel> <n> <clip.mp4>` -> stop;
draft only after `CLIP #m GOOD`. Rules: design/archive/storyboard-first.md rule 6.

Hearing the client (20 Dec 2026, replaces timer-only checking): every board, clip and draft job prints `INBOX PR #<n>`; subscribe to that
pull request with subscribe_pr_activity and end your turn. Each answer the client taps in the app is commented there within a minute or two and
wakes you (design/runbook-reels.md "App verdicts"). Close the inbox when the reel is done.
Backup (20 Dec): until App verdict runs with cmd=verdict show up in Actions (the GH_WAKE_TOKEN key is in), ALSO check cmd=status every 15 minutes while waiting.
Hearing the client fast (17 Dec 2026): while waiting on a pick, a clip answer or Good / Not yet, run the Look board workflow with cmd=status
(arg=<reel>) every ~10 minutes (send_later), never only when the client asks. Its log has the STATUS line (samples, clip) and the DRAFT line
(newest draft in the app and the client's answer). Act on the first change; stop checking once it is answered.

Draft numbers (17 Dec 2026): the APP numbers only drafts that reached it (a Draft workflow PASS uploads; a FAIL does not), so its "#4" can be the
thread's sixth run. Always call a draft by the number in the run's line "draft #<n> of <reel> is in the app", never by a count of runs.

## Before the client sees it: the anchor strip (11 Dec 2026, design/anchor-lazy-v3.md)
Run `node scripts/qa/anchor-strip.mjs <draft.mp4> --keys <key-word times>` on your own draft first and tick the checklist it prints: any item below web 65-lazy-v3 is yours to fix before you
report. The owner chat grades the same way with a gut score (lazy-v3 = 8/10; below 8 goes back to the builder, design/archive/draft-check.md).

## After each Draft that PASSES (the scripts first, the client second)
1. The Draft workflow uploads the 540x960 MP4 itself (step "Draft video to the app"). Check its summary line: `draft #<n> of <name> is in the app`.
   If the line is missing or the upload failed: `node scripts/draft-upload.mjs <name> <file.mp4>` (download the artifact `draft` with `gh run download`; tech reels:
   the draft MP4 your kit made). A draft that FAILS a check is never uploaded.
2. Write `CURRENT DRAFT: #<n>` in the reel's review file (CLIENT section) and update the card's STEP and NEXT (studio-handover).
3. Message the owner chat (send_message, one plain line): `draft #<n> of <name> is in the app`. The app sends the client one push.
   The owner chat then GRADES the draft (the 78 points of design/archive/premium-bar-69.md) and posts the grade, which the client sees under the video: `node scripts/draft-grade.mjs <name> <n> --score 61/78 --verdict "one line, gut" --weak "first|second|third" --gut 8/10 [--sections "Core 8/10|Layout 20/27|..."] [--status waiting|sent-back]`. You do not grade your own draft.
   The grade sets the draft's STATUS in the app: gut 8/10 or better = "Waiting on you" (the client gets the one push and taps Good / Not yet); below 8 = "Sent back by owner chat" with the reason and "draft #n+1 in progress" (no push). If the owner chat sends a draft back, make draft #n+1 at once; the client sees that it is being re-worked.
4. **STOP.** Do not render, do not start the next stage, do not poll. The reaction comes as a Feedback item `DRAFT <name> #<n>: Good` or `...: Not yet: <note>` (read by the
   probe, which messages the owner chat; the owner chat or a session reading `ACTION=feedback node scripts/asks.mjs` writes it VERBATIM into CLIENT with the draft number and date).
   The only other way forward is the owner chat's line `OWNER CHAT CALL <date>: <reason>` (the cut-off passed with no reply; CLAUDE.md: a reel not clear by 21:00 IST is held).

## The reviewer
The reviewer (design/archive/critic.md "Client first") scores every client note before its own list and writes `CLIENT NOTES: n of n hold (draft #<n>)`. The render gate needs: the latest
client line is Good for the current draft (or an OWNER CHAT CALL), and n of n. A client Not yet on the current draft blocks the render even when the critic wrote READY.

## On Not yet
1. The client's note goes into CLIENT verbatim and into LOCKED as `CLIENT D<n>: <the note as a rule>`.
2. Apply the note TOGETHER with the reviewer's fix list for that draft (one list, one pass), re-check the WHOLE locked list ("LOCKED: n of n hold"), run the gates and make the next draft.
   The client is not a designer: their note is a reaction, not a spec; if the literal fix would break a locked line or the premium bar, ask the owner chat for one ruling instead of guessing.
3. After the next draft passes: back to step 1 (upload, CURRENT DRAFT: #<n+1>, message, stop).
4. **After 2 Not yet rounds on one reel: stop** and report to the owner chat (what the client said each time, what you changed, what you think is wrong). It takes a view and tells the client the cost.
   A third round, like a third render, needs the client's yes with a cost estimate (CLAUDE.md "Money").

## The step line in the app (11 Dec 2026)
The app's Today screen shows each reel as Idea, Script, Look, Build, Draft, Render, Review, Posted. Draft, Render, Review and Posted come from what exists (your draft upload, the client's reaction, the grade, the render, the reviewer's READY, posted). Before a draft exists, set the step you are on with ONE command (pushed like any change, on a new branch):
`node scripts/reel-stage.mjs <reel name> <idea|script|look|build>` (clear it with `none`). It only moves a reel forward; once real evidence exists the app ignores it.

## Self-check
- [ ] The draft passed the scripted gates before the client saw it; the video is in the app (the line `draft #n of <name> is in the app`).
- [ ] CURRENT DRAFT, card STEP / NEXT updated; owner chat told; I stopped.
- [ ] A Not yet is verbatim in CLIENT and in LOCKED; the next draft applied it with the reviewer's list; the whole locked list holds.
- [ ] Not yet round 2 on this reel: I stopped and reported.

## Changelog
- v1 11 Dec 2026: first version.
- v1.2 12 Dec 2026: each draft has a STATUS in the app (Waiting for you / Sent back by owner chat / Replaced by draft #n / Good / Not yet), set with the grade (--gut, --status); the push goes only for Waiting for you.
- v1.1 11 Dec 2026: the owner chat grades each draft and the client sees the grade next to the video (client's ask).
