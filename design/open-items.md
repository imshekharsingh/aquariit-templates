# Open items: the studio's single list (started 9 Dec 2026, client: "I cannot keep myself organized without knowing what you have in your bucket")

Every owner chat reads this FIRST, before anything else, and keeps it true.
- Anything paused, waiting on the client, or time-limited has a line here, with a REVIEW DATE.
- On or after its review date, the owner chat ASKS the client in the next message under "Need from you". It never waits to be asked.
- A pause without a resume date is not allowed: the owner chat asks "until when?" and writes the date.
- When an item closes, it moves to "Closed" with the date and the outcome.
- Every client message ends with "Need from you" listing the open decisions here, oldest first.

## >>> TODAY Fri 11 Dec: READ FIRST (written by the baseline session, 11 Dec night; the owner chat keeps it true through the day)
- **Web showreel-65-lazy-v3 (THE FLOOR):** render v1 (run 48634703728) has a faint CI-browser ghost (a dot-grid panel blinks behind the dial at
  18.27-18.35 s; ghost chip-panel copies at 16.2-16.5 s; critic NOT READY v1). Cause found 11 Dec night: uncleared GPU memory in CI's Chromium 141 on
  SwiftShader. Fix on main: capture without the GPU (#2963, `"capture": {"noGpu": true}`); PREFLIGHT-ALL PASS 91f1a18c and the gate passes for render v2
  (#2964). Render v2 is done and the critic wrote READY (v2) (#2969). **By 08:00 IST** the owner chat checks the v2 frames itself and confirms the
  14:00 IST post (else hold and tell the client).
  Nobody else touches scripts/explainer/lazy3.* or seek.mjs.
- **Baseline merged tonight (design/premium-standard.md "Floor (lazy-v3, 10 Dec)", F1-F11):** every reel on every channel is scored against it
  ("FLOOR: n of 11" in the review file). One line per channel in rules-web (W-F), rules-tech (T-F), rules-c3 (C-F).
- **Template upgrade:** new reels from `node scripts/starter.mjs` carry the finish layer (scripts/kit/finish.js: grade, rim, dissolves) ON; reels
  built before it are unchanged. Before / after: review/baseline/{web,tech,c3}-before-after.mp4. New web and Turns Out
  configs capture without the GPU. The finish filter has NOT run on CI yet: the first reel built on it proves it on a CI draft (item 23).
- Tech and Turns Out v2 rebuilds: still HELD (item 22); nothing posts on them today unless the client says so.
- **Due today, Fri 11 Dec (the owner chat asks or acts, unprompted):** 5b (did the 04:45 and 19:41 runs work, or are they still paused by 22?),
  9 (N7 threshold), 13 (calm limits), 15 (skip rule into runbook-studio), 16 (voice check before drafts), 17 (child-session push refusals),
  21 (Kokoro revision pin), 22 (resume the paused triggers channel by channel: ask the client after the web reel decision).

- **Account split (18:15 IST):** builders are owned by the new-account owner chat session_01YGjqKKCncDTZaYfXzTnxw4; first-account scheduled fires do not start or nudge builders (owner-handover-current.md section 2). Review: Mon 14 Dec, whether the split still holds.
- **Look reset decided (client, 11 Dec 18:45 IST):** Web C, Tech C, Turns Out C (design/colour-reset-2026-12-11.md). Apply before any final render; review date Sat 12 Dec (first reel in the new look).

## Waiting on the client (decide)
| # | item | since | review date | owner chat's recommendation |
|---|---|---|---|---|

## Running now

**Client, 10 Dec 11:25 IST: "build better versions because improvements and making them baseline are primary here"; "first we target the right results, we worry about posting time later."** Today's three are HELD (hidden true) and rebuilt under the new ground rules (design/ground-rules.md; web first, then tech, then Turns Out; client-approved about $25-35, web builder session_01AYvWRhoC9i9mHBWoFCXBxz). Each posts in the next free slot once its rebuild is CRITIC READY and becomes the baseline. No time pressure on improvements. Review: daily until all three are posted.
| # | item | started | due | cap |
|---|---|---|---|---|
| 5b | Scheduled tasks, all bound to the owner chat session_01AYvWRiq348XQsnHwaMWPqF (runbook-studio item 8): 04:45 morning check, 13:27 post call, 16:23 refs + market, 16:53 refs check, 19:41 evening build, 2-hourly stall + cost check, Wed 04:51 reach audit. The old 04:11 fresh-session start is disabled. | 10 Dec | daily; review Fri 11 Dec that the 04:45 and 19:41 runs worked | per task |

## Scheduled changes (who does it, when)
| # | item | who | when |
|---|---|---|---|
| 7 | Every owner chat checks its own cost every 2 hours and asks before passing an estimate (9 Dec: $115 spent against $54 estimated). | every owner chat | daily |


| 13 | The calm check (web) limits (3 beats, 1.5 s holds) conflict with the 9 Dec reach rule (a change every 1.5-2 s); 64-otp and 65-lazy are exempt. | owner chat | Fri 11 Dec: re-tune or retire the calm limits; 10 Dec: the three v2 rebuilds are exempt too (alive targets), so retire or re-tune from the alive study |


## Time-limited tests and rules (review on the date)
| # | item | started | review date | what to decide |
|---|---|---|---|---|
| 8 | Tech length test: up to 22 s when the extra time shows design in motion. | 9 Dec | Wed 16 Dec | Compare watch time and reach with the 19.5 s reels; keep or end. |
| 9 | N7 motion check is report-only. Detail reveals take 0.6-0.9 s with holds (client 9 Dec). | 9 Dec | after 3 new reels (about Fri 11 Dec) | Re-tune the threshold from the new reels. |
| 10 | Turns Out first sentence up to 9 words (rule V3; was 6). | 9 Dec | Wed 16 Dec | Check pace and reach on the week's Turns Out reels. |
| 11 | Week plan Wed 9 - Tue 15 Dec. | 8 Dec | Mon 14 Dec | Draft next week's plan with the reach audit; client approves it before Wed 16. |
| 12 | 4th channel idea (ref 28), on hold. | 8 Dec | Wed 16 Dec | Ask the client: still on hold? |
| 15 | Only the client skips a reel before the 13:30 cut-off (client 10 Dec: "Who's giving you authority to skip?"). The owner chat may stop extra drafts at a cap, but it asks the client before calling a skip; the 13:30 rule itself is unchanged. | 10 Dec | Fri 11 Dec (fold into runbook-studio) | Write it into runbook-studio and the builder brief. |
| 16 | Script timing against the real voice BEFORE the first draft (10 Dec: tech and Turns Out needed 5-11 drafts on PACE, pauses and a masked last word). The evening build runs the voice check on every script line and keeps effect cues off the last word. | 10 Dec | Fri 11 Dec | Check the Thu 10 evening build did it; then add it to builder-brief step 3. |
| 17 | Reviewer and builder sessions often cannot push (permission refusal), so the owner chat commits their blocks (10 Dec: 4 times, 20-40 min each). | 10 Dec | Fri 11 Dec | Find out why the push is refused and fix it for child sessions. |
| 18 | GitHub render runner stalls: web lazy's 1-part render hung 100 min on 10 Dec (local capture 13 min). Renders now go as 3 parts by default for reels at 60 fps. | 10 Dec | Wed 16 Dec | Keep the 3-part default if no more stalls. |
| 20 | HARMONY H7 (light tilt: warm key / cool shadow, C 0.010+ each, 120+ deg apart) is report-only (design/colour-system.md section 6; scripts/qa/harmony.py). | 10 Dec | Thu 24 Dec | Make H7 a FAIL or keep it report-only, from the reels built since. |
| 21 | Voice drift: the narration is regenerated on every Draft and render; the Kokoro weights download unpinned and voice.py trims trailing silence. On 10 Dec tech ear-note v2 Drafts 3-4 rushed and clipped the last word ("written"), same script; fixed for that reel by voice.speeds 0.92 on the last line (owner chat). Risk for every channel. 10 Dec tooling: voice.py now has a pin hook (scripts/voice/kokoro-revision.txt or KOKORO_REVISION; EMPTY until the hash is read from a Draft log: Hugging Face is not reachable from the tooling session), a tail pad (merged separately, #2880: 150 ms after the last sample above 0.05 % of peak + 40 ms fade; start and word times unchanged) and a voice-hash printed in Draft and render logs and written to words.json. Reuse of the Draft voice at render: not done. | 10 Dec | Fri 11 Dec | Read the "weights revision served" line of the next Draft log, put the 40-hex in scripts/voice/kokoro-revision.txt (small PR), then compare voice-hash Draft vs render on the next reel. |
| 22 | Paused 10 Dec (client: rejected web and Turns Out v2 motion): the evening build, morning check, studio daily and refs check triggers. One web reel (lazy loading) is rebuilt to the new bar (ground rules 3: cause-travel-reaction, reference side by side, 9/10) with $50. | 10 Dec | Fri 11 Dec | Show the client the web end result; on their go, resume the daily triggers with the new bar, channel by channel. |
| 23 | Finish layer (scripts/kit/finish.js, 11 Dec) is proven only on the local Chromium; CI's Chromium 141 misdrew masked layers on lazy-v3. | 11 Dec | the first reel built from the new starter (about Sat 12 Dec) | Its CI draft vs the local stills: same grade, no ghost frames (flash detector, F10). If it fails, the starter turns the grade off (grade: false) until fixed. |
| 19 | c3 paper look is the GRADE/LOOK baseline (client yes, 10 Dec; branch claude/c3-paper-baseline, scripts/qa/gold_look.py PAPER bands). Bands come from draft and style-frame numbers, not a real final MP4. | 10 Dec | at the next c3 final (map-heads-up-v2) | Re-measure GRADE and LOOK on that final; tighten the bands if they sit loose; the next c3 reel needs no GRADE/LOOK waiver. |
| 24 | Turns Out showreel-c3-last-step: held 11 Dec (critic NOT READY v4: fall and 55 mm unreadable, floor band, loop). Rebuild 12 Dec for the 14:00 post: critic fixes 1-6 (review file 'Critic final'), one Draft, one render. Fix 3 ruling: the floor band reads as lit floor (luma 35-45, visible joints) over LOOK's dark share; if LOOK then fails, "WAIVED: LOOK (owner chat 11 Dec: floor band lifted so the bottom of the frame is not an empty band; HARMONY must still pass)"; HARMONY is never waived. captions.json stays hidden: true. | 11 Dec | 12 Dec 09:00 IST | Rebuild in the 11 Dec evening build by a fresh builder; ask the client nothing unless the rebuild misses 13:00 IST on 12 Dec. |
| 25 | A. Draft video in the app (11 Dec): after each Draft PASS the 540x960 MP4 plays at the top of the reel's page with Good / Not yet + a note, one push (design/draft-check.md). The client's 10 seconds on the video is the check no model can do. | 11 Dec | Wed 16 Dec | Is the client reacting to drafts (how many Good / Not yet, how fast)? Cost per day of the whole draft-check set (A-D, with the probe at about $3.50 a day). Keep, change or drop. |
| 26 | B. Client section + gate (11 Dec): the client's draft reactions are written verbatim into each review file's CLIENT section, each Not yet becomes a LOCKED line, and the render is refused until the latest client line is Good (or an OWNER CHAT CALL) and the reviewer wrote CLIENT NOTES n of n hold (design/client-gate.md). Covers reels posting from 12 Dec; the Tech HDMI, web lazy-v3 and Turns Out last-step reels are exempt. Scorecard "Client vs reviewer" line weekly. | 11 Dec | Wed 16 Dec | Did the gate block anything wrongly? Where did the client and the critic disagree (scorecard line, critic changelog)? Keep, loosen or drop. |
| 27 | C. Skills studio-handover (reel card + 3-line read-back before any change) and studio-draft-check (draft in the app, stop until the client reacts, 2 Not yet rounds then stop and report) (11 Dec). `npm run check` asks a covered reel with a draft in progress for the card. | 11 Dec | Wed 16 Dec | Did hand-overs keep the context? How many reels hit 2 Not yet rounds, and what did it cost? |
| 28 | D. Probe, the client's cheaper mix (11 Dec): a fresh haiku session reads only new client Feedback (DRAFT reactions included) every 30 min 19:00-09:00 IST and hourly 09:00-19:00 IST (38 a day, about $3.50 a day), via `gh api` and the "Owner answers" workflow, no checkout (design/probe.md, design/probe-schedule.json). The owner chat creates the three scheduled tasks and test-fires one (does the fresh session have send_message?). | 11 Dec | Wed 16 Dec | Did the probe catch every note within its window? Cost per day. Keep the mix, or change it on the client's words. |
| 29 | Client decision 11 Dec: fewer reels until the cost per reel falls. From 12 Dec web daily, tech Mon/Wed/Fri, Turns Out Tue/Thu/Sat (14:00 IST). CLAUDE.md, runbook-studio, slots.json, rules-tech A5 and the 9-15 Dec week plan updated; the Sat 12 / Mon 14 / Tue 15 rows of the other days are marked NOT POSTED. | 11 Dec | Wed 16 Dec (with the reach audit) | Compare reach and cost per reel with the daily weeks; keep, change or go back to daily on the client's words. |
| 30 | Client decision 11 Dec: tech may use free-licence real photos (CC0 / public domain, licence per file in sources.json) for its objects alongside drawn ones (rules-tech.md, safety.md). | 11 Dec | Wed 16 Dec | Did the first reel with a real photo read as premium and pass LICENCE? Keep or narrow. |
| 31 | NOT approved yet (client 11 Dec): the "now" changes: idea gate, object first, the critic's gut verdict first. We keep the current flow; the client decides later. | 11 Dec | Wed 16 Dec | Ask the client: approve, change or drop. |
| 32 | Grade under the draft (client ask, 11 Dec): the owner chat grades each draft out of 78 and the client sees it under the video (`scripts/draft-grade.mjs`, design/draft-check.md). | 11 Dec | Wed 16 Dec | Is the grade read and does it match the client's Good / Not yet? Cost of grading per draft. |
| 33 | WEEKEND TEST (client 11 Dec): 9 reels Fri 11 - Sun 13 (web focus-visible / details-name / download; tech HDMI / phone-tilt / tap-to-pay; Turns Out last-step / popcorn / shampoo), cost ledger design/weekend-test-2026-12-11.md, budget $175-315 for the 7 new reels plus HDMI and last-step already running. The fewer-reels cadence starts Mon 14 Dec. | 11 Dec | Mon 14 Dec | Show the client the ledger (cost per reel, reactions, posted); decide the cadence and the per-reel budget. |
| 34 | ALIVE checks (11 Dec, client: "the detailing is an initial miss; things coming alive should be default"): scripts/qa/alive.py (Output QA lines ALIVE ENTRANCE / HOLD LIFE / REACT) is REPORT-ONLY (WARN) for the first 3 reels built from the new starter, calibrated on popcorn draft #1 (known FAIL: hero core still 3.40 s) and 65-lazy-v3 (known PASS: 1.07 s). ENTRANCE on pixels is an info line only (pixels cannot tell a fade from a flow-in on this pair); the strict "no fade or pop" test is `PA.problems()` in the scene (scripts/kit/alive.js). REACT is calibrated on sentence-start key times, not real key words. | 11 Dec | Wed 16 Dec | Read the ALIVE lines of the first 3 reels against the client's Good / Not yet: flip `HARD = True` in scripts/qa/alive.py (HOLD LIFE and REACT FAIL) or re-tune; decide whether ENTRANCE stays info. Pass the real word times (`--words words.json`) to REACT. |
| 35 | Lazy-v3 anchor grade (11 Dec, design/anchor-lazy-v3.md, scripts/qa/anchor-strip.mjs): the owner chat grades every draft with the strip, the 35-item checklist and a gut score (lazy-v3 = 8/10; below 8 goes back to the builder before the client sees it). GAP: the Draft workflow uploads and pushes the draft to the client at once (.github/workflows/draft.yml), so today the grade can land after the push. | 11 Dec | Wed 16 Dec | Is the grade happening before the client reacts? If not, ask the client to approve a `hold` input on the draft upload (a workflow change, the pipeline deploys it). Keep, tune or drop the checklist. |
| 36 | Studio daily 11 Dec: (a) idle-loop kit default `PA.loop` (fade at the wrap) held back so tech-tap-pay's inlined kit is not staled mid-build; (b) N14 level now on effect hits only (ref-lab.py), unverified on a real draft; (c) script gate hard from 14 Dec (scripts/script-gate.mjs). | 11 Dec | Mon 14 Dec | (a) add `PA.loop` to scripts/kit/alive.js and re-inline every scene when no builder is mid-scene; (b) read the LEVEL line of the next web draft, then decide the 66-focus N14 waiver; (c) check no Monday draft was stopped wrongly. |

## Closed
- 11 Dec: open-items 5 and the "Thu 10 Dec reels" T1-T3 (web 65-lazy, tech ear-note, Turns Out map-heads-up): superseded by the client's hold of
  10 Dec 11:25 (rebuild to the new bar). Web became 65-lazy-v3 (the floor; render v1 decision today); tech and Turns Out v2 wait on item 22.
  The 9 Dec composition scores and the style-frame step stay in their review files and design/builder-brief.md.
- 11 Dec: baseline: premium-standard.md "Floor (lazy-v3, 10 Dec)" and the finish layer in the starter (scripts/kit/finish.js), about $15.
- 10 Dec: open-items 1 (chain restarted: refs + market 16:23, refs check 16:53, stall check now 2-hourly with the cost check), 3 (weekly reach audit Wed 04:51, sonnet, about $3), 6 (19:41 evening build), 6b (morning check 04:45; the 04:11 task disabled because a fresh session per firing has no repo and no session tools; all tasks now bound to the owner chat). 
- 10 Dec: open-items 14, performance API: healthy again; the deploy smoke test reads HTTP 200 (database ready) on every run since 06:17 IST. The 9 Dec failures were temporary; Growth figures not affected.
- 9 Dec 23:30: reach audit (design/reach-audit-2026-12-09.md) and market study (design/market-study-2026-12-09.md), about $2. Findings: web reach about halved (median 800 vs 1,500-2,200 mid-Nov; the hits show one fault happening in frame 0, the flops are "N fixes" lists); tech and Turns Out split at skip-in-3s 46 % (under = 1,000+ reach, over = about 120); sends per reach matter most; the market favours a visual change every 1.5-3 s. Next builds use them.
- 9 Dec: premium kit built and merged (scripts/kit/premium.js, design/premium-kit.md, demo review/kit/premium-kit.stills.jpg), about $10; new reels start from it with shutter 0.1 and grain 1. Limit: tech's three.js scenes use it only for labels and timing.
- 9 Dec: three reels reworked to the new baseline and posted (web otp v3, tech three-cams v2, Turns Out stove-knobs v3).
- 9 Dec: app Today screen simplified (#2648).
- 9 Dec: 7 Dec play-button reel dropped (client).
