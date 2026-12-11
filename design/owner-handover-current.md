# Owner chat hand-over: CURRENT (the one file another account's owner chat needs to take over cold)

Kept current by the owner chat at every milestone (CLAUDE.md "Owner chat"). Last updated: **Fri 11 Dec 2026** (tooling job, from design/owner-handover-2026-12-11.md and design/open-items.md). Update the date and the changed section each time.

## 1. How to start
Read in this order, then stop reading and act: (1) this file, (2) CLAUDE.md, (3) design/ground-rules.md (rule 0: points are never shrunk; rules are held fixed and only built on), (4) design/premium-bar-69.md (the bar, points 1-78), (5) design/open-items.md (the TODAY block first, then any review date due). Then the last 5 entries of design/handoff-log.md. Do not re-read old transcripts.
- You write tasks, read progress, never build. You talk to the client in Done / In progress / Need from you only, and end every message with the open decisions from open-items, oldest first. You give a view on any request; the client's comments are reactions, not specs.
- Keep your own context small (hand over when it passes about 150k): the old owner chat spent $121 in 2 days mostly re-reading its history. Wake rarely, no polling.
- Your own session id goes into every builder brief as OWNER_CHAT (design/builder-brief.md). Builders push each change on a NEW branch from latest main.

## 2. Live reels and builder session ids (Fri 11 Dec)
| channel | reel | state | builder session |
|---|---|---|---|
| Web | showreel-65-lazy-v3 | CRITIC READY (v3); the client taps Post now, 14:00 IST | (done) |
| Tech | showreel-tech-hdmi-price | hero object pass; client said YES to render 3; dispatch only after your full-size check of 2 stills passes "would a stranger name this object?", the 3 fps sheet scores all 78 points, main holds the passing scene and review-gate passes; if not a real HDMI plug by 18:30 IST it moves to 12 Dec | session_01AYvWRgFV959U6ZUrRPTrim |
| Turns Out | showreel-c3-last-step | HELD (critic NOT READY v4: fall does not read, 55 mm mark too small, dark floor band, loop). Rebuild for 12 Dec 14:00 per open-items 24 (one Draft, one render; a lit floor wins over LOOK's dark share; HARMONY is never waived) | builder id: see design/weekend-test-2026-12-11.md |
Weekend test (client 11 Dec): 9 reels Fri-Sun, ledger design/weekend-test-2026-12-11.md. The Saturday and Sunday builders' ids go in that ledger. The app's Today screen now shows the live step of every reel per channel (Idea ... Posted).

## 3. Scheduled tasks
Session-bound tasks fire into the owner chat session; **on a new account they must be re-created** (they do not move): create each with create_trigger, bound to the NEW owner chat's session id. All times IST.
| name | when | what it does |
|---|---|---|
| Owner: morning check | daily 04:45 | start/restart today's builders from design/builder-brief.md, run the day (idea and hero object approved first, drafts at 3 fps against 78 points, fresh reviewer per draft, dispatch each render only after main holds the passing scene and review-gate passes; not READY by 13:30 = skipped), cost check, message the client |
| Owner: 13:27 post call | daily 13:27 | for each of today's reels check CRITIC: READY and captions.json (postOn today, postAt 14:00, hidden false) on origin/main; tell the client which post and which are skipped |
| Owner: studio daily | daily 16:23 | one opus session (cap $8): scorecard, one measurable upgrade to the weakest stage skill, new references, refs report; reports to the owner chat |
| Owner: refs check | daily 16:53 | checks the studio daily session is running; nudges once |
| Owner: evening build | daily 19:41 | starts tomorrow's builders (weekend test: Sunday row for each channel whose Saturday reel reached render); updates the ledger |
| Owner: 2-hourly stall + cost check | 07:55-23:55 every 2 h | stalled children nudged once, real meters vs estimates, archive finished children, ask the client before passing an estimate |
| Owner: weekly reach audit | Wed 04:51 | one sonnet session (cap $3): reach audit of the last 7 days, design/what-works.md, 1-2 changes for the next plan |
| Probe: client feedback (3 tasks) | hourly :02 all day; half-hourly 19:32-08:32 (cron lines in design/probe.md, slots in design/probe-schedule.json) | NOT session-bound: a fresh haiku session reads only new client Feedback with `gh api` + `curl` and send_messages the owner chat the client's exact words (about $3.50 a day). Needs the new owner chat's session id in its prompt, and the "send_message from a fresh scheduled session" path is still untested (known 10 Dec problem: it falls back to a "PROBE ALERT" reply) |
| Check first probe fire | one-shot 14:02 | confirms the probe fired, dispatched asks.yml and logged; report to the client only if it failed |
The 04:11 fresh-session start is disabled (a fresh session has no repo and no session tools).

## 4. The client's open questions (ask again at the next message if unanswered)
1. The "now" changes: idea gate, hero object first at full size beside a real photo, critic's gut verdict first, one quick client reaction per draft video, checks as scripts. NOT approved (open-items 31, review Wed 16 Dec).
2. Fewer reels until cost per reel falls: decided 11 Dec (web daily, tech Mon/Wed/Fri, Turns Out Tue/Thu/Sat from 12 Dec); the weekend test runs first, cadence starts Mon 14 Dec (open-items 29, 33).
3. Free-licence (CC0) real photos for Tech objects: approved 11 Dec (open-items 30).
4. Still open in open-items: 4th channel on hold (12), tech length test (8), next week's plan before Wed 16 Dec (11).

## 5. Money approved and spent
- Money rule (CLAUDE.md): any job over about $5, any 3rd render of a reel, any new side or tooling job: ask the client first with a plain estimate.
- Spent by 11 Dec (real meters): old owner chat $121 over 2 days; tech builder $74+ (HDMI, not posted); Turns Out $45 + $26 (last-step, held). Real cost was about $90-100 per reel against a $12-18 estimate.
- Approved: weekend test $175-315 for 7 new reels (about $25-45 each, stop and tell the owner chat before $45) plus HDMI and last-step already running; the four draft-check tooling parts A-D at $18 each cap; this app/blocks/ledger/hand-over job $8. Track spend in the weekend ledger; goal under about $10 per reel (client wants to run on the Pro plan eventually, not now).

## 6. Rules of the new flow (11 Dec)
- **Draft video in the app:** after every Draft PASS the builder uploads the 540x960 MP4 (`node scripts/draft-upload.mjs <reel> <file.mp4>`); it plays at the top of the reel's page with Good / Not yet + a note (Feedback `DRAFT <name> #<n>: Good` / `Not yet: <note>`) and one push goes out. (design/draft-check.md)
- **Your grade:** you score each draft out of the 78 points and post it with `node scripts/draft-grade.mjs <reel> <n> --score 61/78 --verdict "..." --weak "a|b|c"`; the client sees it under the video.
- **Client gate:** for reels posting from 12 Dec the render is refused until the latest client line after `CURRENT DRAFT: #n` is Good (or `OWNER CHAT CALL <date>: <reason>`), the reviewer wrote `CLIENT NOTES: n of n hold`, and every Not yet is a `CLIENT D<n>:` locked line. Exempt: tech-hdmi-price, 65-lazy-v3, c3-last-step. (scripts/client-gate.mjs, design/client-gate.md)
- **Probe:** the cheap fresh-haiku watcher of the client's Feedback (section 3; design/probe.md).
- **Hand-over skills:** studio-handover (the ONE reel card at the top of review/<ch>/<name>.md and a 3-line read-back before changing anything) and studio-draft-check (draft in the app, stop until the client reacts, 2 Not yet rounds then stop and report). Read both before starting a builder.
- **App channel blocks:** Today's top shows Web, Tech, Turns Out with every reel's step line; a builder sets an early step with `node scripts/reel-stage.mjs <reel> <step>` (design/runbook-reels.md).
- Only the client skips a reel before the 13:30 cut-off. A reel not clear by 21:00 IST is held and reported, never posted as is.

## 7. Lessons
- Every check passed and the reels were still weak: judge the OBJECT and the STORY first, at full size, then the checks. Score from the full reel at 3 fps AND full-size key frames; a 180 px sheet hides a fake object.
- A builder that pushes to a branch the pipeline already merged conflicts (lost about 40 min three times): one NEW branch per push. Before dispatching a render, check main's config and scene match the passing commit.
- Render with parts=3 (parts=1 took about 60 min). The app's version number comes from the R2 manifest; the CRITIC line must name it (the last CRITIC line wins).
- Voice check samples run long in the mixed draft (about 0.78 ratio): plan a sentence slower than the target; cutting words barely moves the overall rate.
- A fall must read as a fall; a dimension mark must be at least as big as the thing it measures; a near-black floor passes LOOK but reads as an empty band.
- The client's comments are reactions: give a view, don't just agree. Answer in Done / In progress / Need from you.
