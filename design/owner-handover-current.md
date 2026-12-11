# Owner chat hand-over: CURRENT (the one file another account's owner chat needs to take over cold)

Kept current by the owner chat at every milestone (CLAUDE.md "Owner chat"). Last updated: **Fri 11 Dec 2026, 16:00 IST** (owner chat session_01AYvWRk3RDU1x72TdjxFB4z, handing over: context too large).

## 1. How to start
Read in this order, then stop reading and act: (1) this file, (2) CLAUDE.md, (3) design/ground-rules.md (rule 0: points are never shrunk; rules are held fixed and only built on), (4) design/premium-bar-69.md (the bar, points 1-78), (5) design/open-items.md (the TODAY block first, then any review date due). Then the last 5 entries of design/handoff-log.md. Do not re-read old transcripts.
- You write tasks, read progress, never build. You talk to the client in Done / In progress / Need from you only, and end every message with the open decisions from open-items, oldest first. You give a view on any request; the client's comments are reactions, not specs.
- Keep your own context small (hand over when it passes about 150k): the old owner chat spent $121 in 2 days mostly re-reading its history. Wake rarely, no polling.
- Your own session id goes into every builder brief as OWNER_CHAT (design/builder-brief.md). Builders push each change on a NEW branch from latest main.

## 2. Live reels and builder session ids (Fri 11 Dec, 16:00 IST)
Weekend test = client's 9 reels (3 a day Fri-Sun, one per channel). Honest state: Fri delivers 1 (HDMI). Client 16:00: "continue building, we'll see how things progress and post accordingly". Never move or skip a reel without asking the client (only the client skips).
GRADING (client 11 Dec): every draft is graded by the owner chat within minutes: `node scripts/qa/anchor-strip.mjs <reel>#<n>` (side by side with lazy-v3 + 35-item checklist design/anchor-lazy-v3.md), `python3 scripts/qa/alive.py <mp4>`, look at the strip and full-size frames yourself, then `node scripts/draft-grade.mjs <reel> <n> --score x/81 --gut n/10 --status waiting|sent-back --verdict ".." --weak "a|b|c"`. lazy-v3 = 8/10; below 8 = sent-back (client sees no buttons). Only 8+ = "Waiting on you" (push + buttons). Critics: start them yourself as separate sessions after each render (never builder subagents).
| channel | reel | post | state | builder |
|---|---|---|---|---|
| Tech | showreel-tech-hdmi-price | TONIGHT (client: post as is, 16:00) | render 4 dispatched ~15:45 IST (draft 21, gut 7/10, 60/81). Builder ARCHIVED ($98.65). Next: when the render lands, Output QA, start an independent critic, then set captions.json postOn 2026-12-11 hidden false (small PR) and tell the client to post; if the critic says NOT READY, tell the client and let them decide (they chose to post as is) | - |
| Web | showreel-66-focus | Sat 12 | draft #2 WAITING ON CLIENT (gut 8/10, 69/81). Render blocked by N14 (hits over bed +7.7 dB > 6.5, web hard FAIL; measure seems dominated by voice syllables). Ask the client for an N14 waiver for this reel; fix the check Monday. TEXT CLEAR flaky at card corners | session_01AYvWRkge5XRepJmyzqZ2Qv (blocked, waiting) |
| Web | showreel-67-faq (details name) | Sun 13 | concept approved 15:55, building; ONE draft then stop | session_01AYvWRkMqVdp1wiW43RxUTt (cap $30) |
| Tech | showreel-tech-phone-tilt | Mon 14 (or Sat if the client asks) | draft #1 sent back 7/10; one fix pass running (client "continue building"; owner chat said up to ~$50, client to confirm) | session_01AYvWRhV2WHrsqnbU2RJHDa (~$41) |
| Tech | tap to pay | Sun 13 | fresh builder started 15:46, hero + script first | session_01AYvWRkcXn8PraAkBcnK6pY (cap $30) |
| Turns Out | showreel-c3-last-step | Sat 12 | draft #3 WAITING ON CLIENT (gut 8/10). Final v7 critic NOT READY (loop wipe triple line 17.47 s, AD M card fade and stair over text, double shoe 14.83 s, caption letters outside pill, ? on rail). Another render needs the CLIENT'S YES (~$5-8; asked, unanswered) | session_01AYvWRjwqrPmDKt4t9wy2uP (idle) |
| Turns Out | showreel-c3-popcorn-decoy | Sun 13 | draft #5 WAITING ON CLIENT (gut 8/10, 71/81). Builder must not work until the client reacts. draft.md for 017d50b9 (run 48758016969) must be committed by a session that can download run artifacts before its render | session_01AYvWRgv57XPn7Hcoqp3zy9 (~$21.5) |
| Turns Out | shampoo | - | dropped (popcorn took Sun) | - |
Open client questions: N14 waiver for 66-focus; one more last-step render (yes/no); confirm tilt up to ~$50; reactions on 3 drafts waiting in the app.

Studio daily 17:20 IST (11 Dec): N14 now reads effect hits only (scripts/qa/ref-lab.py `effect_level`): re-run the 66-focus lab or next draft and read the LEVEL line BEFORE asking the client for the N14 waiver. From 14 Dec a draft refuses to build without a real-voice `SCRIPT: TIMED` line (scripts/script-gate.mjs). Grade with design/anchor-lazy-v3.md section G before any 8/10 (the client said Not yet to all three 8s today). Misses: design/studio/miss-log.md.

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
| Probe: client feedback (2 tasks: trig_017PLUNx5Qrovj1faAZ87q9s hourly at :02; trig_01KFiNUgTynuencqgEyA2vcb at :32 19:32-08:32) | 38 fires a day, about $3.50 | fresh haiku session per fire (create_new_session_on_fire, model claude-haiku-5-5). The 14:02 fire failed (no GitHub in a fresh session); fixed 11 Dec: it now reads GET /api/probe-feedback with curl (stage key added by the proxy), prompt in design/probe.md. Update the owner chat session id in both prompts on a hand-over. send_message from a fresh session is still unproven (fallback "PROBE ALERT" reply) |
| Check probe fire | one-shot 15:10 | confirms the 15:02 fire read the app and logged |
The 04:11 fresh-session start is disabled (a fresh session has no repo and no session tools).

## 4. The client's open questions (ask again at the next message if unanswered)
1. The "now" changes: idea gate, hero object first at full size beside a real photo, critic's gut verdict first, one quick client reaction per draft video, checks as scripts. NOT approved (open-items 31, review Wed 16 Dec).
2. Fewer reels until cost per reel falls: decided 11 Dec (web daily, tech Mon/Wed/Fri, Turns Out Tue/Thu/Sat from 12 Dec); the weekend test runs first, cadence starts Mon 14 Dec (open-items 29, 33).
3. Free-licence (CC0) real photos for Tech objects: approved 11 Dec (open-items 30).
4. Still open in open-items: 4th channel on hold (12), tech length test (8), next week's plan before Wed 16 Dec (11).

## 5. Money approved and spent
- Money rule (CLAUDE.md): any job over about $5, any 3rd render of a reel, any new side or tooling job: ask the client first with a plain estimate.
- Real meters at 14:40 IST 11 Dec: HDMI builder $89.8 (not posted); last-step $71 before today + $16.1 today; web focus $15.5; tech tilt $2.8; popcorn about $13; owner chat (this) $12.6; tooling 11 Dec about $5 (four parts, grade, channel blocks, probe fix).
- Approved: weekend test $175-315 for 7 new reels; render 4 HDMI (about $10-15) and one more last-step render (about $5-8), both client yes 11 Dec; tooling caps $18 + $8 + $3. Ledger: design/weekend-test-2026-12-11.md.

## 6. Rules of the new flow (11 Dec)
- **Draft video in the app:** after every Draft PASS the builder uploads the 540x960 MP4 (`node scripts/draft-upload.mjs <reel> <file.mp4>`); it plays at the top of the reel's page with Good / Not yet + a note (Feedback `DRAFT <name> #<n>: Good` / `Not yet: <note>`) and one push goes out. (design/draft-check.md)
- **Your grade:** you score each draft out of the 78 points and post it with `node scripts/draft-grade.mjs <reel> <n> --score 61/78 --verdict "..." --weak "a|b|c"`; the client sees it under the video.
- **Your checklist (client 11 Dec: questions inside the draft in the app):** with the grade, put every open question and each earlier client note into the draft: `node scripts/draft-checks.mjs <reel> <n> --checks <file.json>` (items `{id, kind: fixed|yesno|choice|text, text, options?}`, max 20; format and the `CHECK <id>: <answer> — <details>` reply lines in design/draft-check.md). The client's Send comes back as one Feedback item.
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
