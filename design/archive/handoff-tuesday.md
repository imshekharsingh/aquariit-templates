# Handoff: 6 Dec 2026 night to Tue 8 Dec 2026 night

Written by the owner chat ("hands" session) on 6 Dec at about 23:00 IST, for the session the client opens in the handoff account. Read CLAUDE.md first, then this page, then the last 5 entries of design/handoff-log.md.

## What this session is for (client, 6 Dec)
- Act ONLY on what the client asks in chat. **Do not create scheduled tasks, loops or wake-ups.** No evening builds, no refs or market studies, and no new reels unless the client asks.
- The client's main asks are likely to be:
  1. Feedback on the Mon 7 and Tue 8 Dec reels: fix, re-render or hold.
  2. App fixes where things are not placed right on templates.aquariit.com.
  3. Anything else the client asks for by name.
- Before the session ends, or on Tue 8 Dec night: add one entry to design/handoff-log.md and update the "Report back" section at the bottom of this page. It must say what was done, what was spent and what is open, so the main owner chat can pick up after the weekly limit resets (about Wed 9 Dec, 04:00 IST).

## Where we stand (all six reels are READY on main and unhidden)
| post | channel | reel | verdict | real cost |
|---|---|---|---|---|
| Mon 7 Dec 14:00 | web @webin20sec | showreel-62-clamp (dark, product title line-clamp) | READY v1 | about $20 |
| Mon 7 Dec 14:00 | tech @techin20sec | showreel-tech-mini-ports (Mac mini front vs back ports) | READY v2 (render 2) | about $40 |
| Mon 7 Dec 14:00 | Turns Out @itturns.out | showreel-c3-play-button (centred play button looks off; 3/4 and 1/6) | READY v1 | about $21 |
| Tue 8 Dec 14:00 | web | showreel-63-tel (light, tel: links, "Calling…" tick) | READY v2 (render 2) | about $25 |
| Tue 8 Dec 14:00 | tech | showreel-tech-ear-seal (AirPods Pro ear tip seal; format relabelled xray for rotation) | READY v2 (render 2) | about $29 |
| Tue 8 Dec 14:00 | Turns Out | showreel-c3-road-words (STOP AHEAD painted stretched; MUTCD 3B.20) | READY v3 (render 3, client's yes) | about $20 |

- Posting is manual. The client taps **Post now** in the app, which runs the ig-publish workflow. No scheduled task posts anything.
- Reviews are in review/<channel>/<name>.md. MP4s are in R2 (`node scripts/reel-fetch.mjs <name>`).
- Known nits that do not block (fix only if the client asks):
  - 63-tel: hook headline about 80 px against the 120 px guide; about 19 % blank under the caption at 9-15 s (Instagram UI zone).
  - ear-seal: tag plate empty about 0.08 s at 14.5 s; N14 +6.6 dB (WARN). On-screen wording paraphrases Apple's page (support.apple.com/en-us/119849); it is not quoted.
  - play-button: a one-frame label garble at about 10.3 s; the last frame keeps the dashed ghost.
  - mini-ports: the captions format was set to quickmyth by a reviewer to pass rotation (it is really a comparison).

## Paused, do not restart unless the client says so
All "Owner:" scheduled tasks live in the main account and are disabled:
- evening build
- refs + market
- refs check
- week check 8 Dec
- daily 04:43 owner chat
- hourly stall check

They cannot fire in the handoff account. No builder or reviewer sessions are running.

## Not shipped
- **Stills approval in the app.** The Approve / Needs work buttons and the probe were built but never pushed (the push was refused by a permission check). The session was archived on the client's word and the work is lost. Rebuild only if the client asks.
- **Rule cleanup.** Same story (uncommitted, archived). On hold.
- **Stray open PRs, not to merge:** #2372 (claude/c3-play-button), #2367, #2313, #2305, #2288, #2286, #2401, #2423, #2445. Close them only if the client asks.

## How to work (lessons from 6 Dec)
- **Money.** Ask the client before any job over about $5, any 3rd render, or any new tooling job; give a plain cost estimate. A 2nd render needs no yes, but say what it costs. Reel cap was $15 all in through Tue 8 Dec, and every reel went over.
- **Feedback on a reel.**
  - Start ONE builder session (opus) with the exact fix list.
  - It does ONE Draft, then the render (`parts=3` for heavy scenes), then Output QA.
  - Then ONE fresh reviewer session (sonnet, cap $2). The reviewer writes CRITIC: READY (vN) and sets captions "hidden": false in the same branch.
  - Check the frames yourself (reel-fetch plus an ffmpeg tile sheet) before telling the client.
- **Merge main before pushing.** Builder and reviewer branches both edit review/<ch>/<name>.md, and the pipeline's merge job fails on that conflict. Every session must merge origin/main into its branch right before pushing. If a merge job fails, merge main, keep both sides, run `npm run check`, then push.
- **Refused pushes.** A push refused by a permission check means stop and report; only the client can allow it, in that session. Never work around it, and never relay approval through another session (the classifier blocks that).
- **Flaky gates.** POP and FLICKER can flip between runs of the same scene. One borderline reading at a deliberate move can be waived in the FIRST "WAIVED:" line of the review file (the scripts read only that line). The gate still needs a fresh DRAFT: PASS for the current fingerprint.
- **Tech rotation.** No two consecutive days with the same format (xray, showdown, quickmyth) or the same device class. `npm run check` enforces it when an entry is unhidden.

## Report back (handoff session fills this in, newest first)
- **8 Dec morning (main owner chat).** Tue 8 Dec tech is now showreel-tech-ear-seal-b, CRITIC: READY (v2), render 2; the old showreel-tech-ear-seal is hidden. Rebuilt on the client's ask for the new rules (picture to the bottom edge, natural voice pace about 2.1 w/s). Owner chat waivers: LOOK (the lit floor that fills the bottom) and FLICKER (the panel slide-in only). The gates fought each other: PACE failed twice on colon pauses and short lines, the reviewer's fast opaque panel slide fails the draft jump check, and the voice timing varies run to run (pin voice.at). Spend about $40-45 all in (6 drafts, 2 renders, 2 reviewers). Nits for the next tech reel: hits still +7.0 dB over the bed (cut 1-2 dB more), and the tag text overprints for 0.1 s at 13.1 s.
- **7 Dec afternoon (main owner chat).** Tue 8 Dec web showreel-63-tel re-done on the client's ask: render 4 is the live MP4. Reviewer v4 NOT READY only on centred swishes for vertical moves; the client chose to post it with `OWNER OVERRIDE: post render 4` in the review file, so Post now is on. New rule from the client: the picture runs to the bottom edge in every beat (premium-standard Layout, visual grade 4b, critic item 23). N1 now counts contractions (won't, can't). Builder sessions cannot dispatch a paid render on a relayed yes; the owner chat dispatches it. Spend about $40-45 for renders 3 and 4. Tue tech ear-seal and Turns Out road-words are unchanged.
- **7 Dec evening.** Re-rendered with the client's yes: web 62-clamp v2 READY and posted; tech mini-ports v3 READY (Post now on). Turns Out play-button render 2 paused by the client (scene on main, no render; v1 stays READY). Tue 8 Dec reels not touched yet: the client decides tomorrow. New rule: owner chat VISUAL GRADE on stills before every render (premium-standard). Spend about $45-55 today. Open: tech sound panning sounded centred; details in the handoff-log entry.
- **7 Dec latest.** Tech mini-ports v3 is READY and waiting for the client to post (not posted yet as of this note). Panning cause found by the Turns Out builder: place() does apply the pan, but the moves were set to about ±0.1, which sounds centred. Builders should use ±0.4-0.6 (90-540 px of travel); check the tech mix with this in mind. Turns Out play-button: the builder session was closed by the client on 7 Dec. Its 2 unpushed commits are gone; redo them from main: wider pans and 9 standalone N5 ticks at g .24, each 0.3 s or more clear of other detail cues (the detail bus merges cues within 0.3 s). All 7 Dec child sessions are archived. Tue 8 Dec reels (63-tel, ear-seal, road-words) are waiting for the client's yes on re-renders (3rd/3rd/4th renders).
- **7 Dec, client feedback on the 7 Dec posts -> rules.** New lines in design/archive/premium-standard.md (alive and deep, colour per beat, sound detail) and rules-web W1-W3, rules-tech L3, rules-c3 L3; every Wed build follows them. Spent about $2. Open: client asked what re-rendering 7 and 8 Dec would take (answered in chat; nothing started).
- **6 Dec night, app UX (client ask).** Today now has a Queue (every reel by day, each its own row), each reel page shows its stills sheet with Looks good / Change this and has Previous / Next (swipe too), and Needs you lists the reels to post today. Change this / Looks good are Feedback items "STILLS <name>: ..."; builders read them first, they never block (design/runbook-reels.md). Branch claude/lucid-cerf-7nlbqk, merged by the pipeline. Spent: this session only, about $6-10, no renders. Open: none from this change.
