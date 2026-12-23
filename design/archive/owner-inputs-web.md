# Owner inputs: web and all channels (tracker, 2 Dec 2026)

Every owner input about web, or about all channels, taken from design/archive/owner-feedback.md, design/archive/critic.md, design/archive/direction.md and the owner-chat
lines of design/handoff-log.md. Tech-only, Turns Out-only and app-only inputs are left out (they get their own trackers; about 60 such lines).
Read with design/archive/owner-bar.md (the 20 rules; the "bar #" column points there).

"Enforced by" means what stops a bad reel today:
- QA <NAME>: an automatic Output QA check in scripts/qa/output-qa.py that FAILS the reel (names as in its OQA lines).
- CRITIC Qn / Fn: a numbered question in design/archive/critic.md. A person must look; nothing is measured.
- REPORT: scripts/qa/lab-lines.py prints a LAB line, always exit 0, never fails a reel.
- NOTHING: no check, no numbered question. The rule exists only as text.
Earliest gate: story / stills / draft / final (the 3-gate rule, design/runbook-reels.md). Where a QA check is only partial, the missing half has its own NOTHING row.

## Former NOTHING rows: all 14 now enforced (owner go, 2 Dec 2026; "drop none")
New automatic checks start as WARN for the first 3 web reels that post on or after 2026-12-03, then FAIL (scripts/story-gate.mjs `modeFor`; other channels stay WARN).
Exceptions that FAIL at once on web: N7 and N14 (they split tabwiggle from viewport clearly: median move 0.37 against 0.63 s, sound offset -9 against +45 ms).
| # | date | input | enforced by now | earliest gate |
|---|---|---|---|---|
| N1 | 2 Dec | Full plain sentences, no shorthand openers | story-gate.mjs N1 (4+ words a line, a verb, first line not a 1-3 word question; a heuristic: it flags fragments, a person still reads the script) | story |
| N2 | 2 Dec | Owner's go before a build | story-gate.mjs N2: "GO: owner, <date>" line in the direction card, read by review-gate.mjs before the render | story |
| N3 | 2 Dec | Props look real | CRITIC Q53 | stills |
| N4 | 2 Dec | Lab (a): key word 180+ px, 4-10x body | scripts/qa/keyword-size.mjs (scene DOM, no OCR), run by the Draft workflow as check N4; both gold and viewport fail today (hook 108 px), so it WARNs first | stills (draft run) |
| N5 | 2 Dec | Lab (c): ticks on small changes | lab-lines.py OWNERCHECK N5 (20 % of actions with a hit in 80 ms, 0.15 high ticks a second; thresholds from 2 reels), WARN then FAIL | draft |
| N6 | 20 Nov | Colour pairing with a reason | CRITIC Q54 (plus QA HUE, GRADE) | stills |
| N7 | 28 Nov | Moves 0.3-0.4 s | lab-lines.py OWNERCHECK N7 (median move 0.45 s or less); FAIL at once on web | draft |
| N8 | 5 and 11 Nov | Words said right | CRITIC Q55 | draft |
| N9 | 21 Nov | No false claims about viewers | CRITIC Q56 | story |
| N10 | 25 and 29 Nov | Banned looks | story-gate.mjs N10 (scene-source scan for a keyword bar, selection box with handles, grey-older-words transcript; class-name heuristic) | stills |
| N11 | 2 Dec | Reviewer signs stills and draft | story-gate.mjs N11: "REVIEWER STILLS: SIGNED <session> <date>" and "REVIEWER DRAFT: SIGNED ..." in the review file, read by review-gate.mjs | stills |
| N12 | 27 Nov | Whole-frame plan per beat | CRITIC Q57 | story |
| N13 | 26 Nov | HIGH upgrades go into the fix | CRITIC Q58 | final |
| N14 | 2 Dec | Lab (d): sound timing and level | lab-lines.py OWNERCHECK N14 (final MP4 offset -60 to +45 ms, draft report-only; hits at most 6.5 dB over the bed); FAIL at once on web; read by the Draft and Showreel workflows | draft |

Original text of these rows (what was missing) stays in the handoff-log entry of 2 Dec.

## Every other input
| date | input (short) | where it lives | enforced by | earliest gate | bar # |
|---|---|---|---|---|---|
| 2 Dec | Lab line 10 filled on every card | direction.md 10 | stills check text ("refuses a card without it"); no script | story | 2 |
| 2 Dec | Lab (b): nothing still over 1.5 s | direction.md 10 | REPORT (lab GAPS); QA DEAD (dead runs); mandatory 15 | draft | 2, 16 |
| 2 Dec | Lab (e): ground hue 40+ deg from last reel | direction.md 10 | QA HUE (demo-hues.json); REPORT | stills | 13 |
| 2 Dec | Tech: wallet-level topic, 5-7 different worlds (all-channel part: "Not even 10% of the gold") | owner-feedback 118 | CRITIC Q43 (side by side with gold), Q44 STOP/REWATCH | stills | 19 |
| 1 Dec | First-second checklist F1-F7; rules A1-A7 in rules-web | critic.md top | CRITIC F1-F7 (5 of 7, F1-F3 must) | stills | 7 |
| 29 Nov | Fewer tick sounds, softer, under the voice | owner-feedback 10 | QA SOUND (SOUND DETAIL) | draft | 17 |
| 29 Nov | Ending cut off ("Web post is cut off in the end") | owner-feedback 11 | QA ENDING, QA PACE (last-sentence waivers refused) | draft | 4 |
| 28 Nov | Color grading same as the previous reel | owner-feedback 117 | QA HUE, QA GRADE | stills | 13 |
| 27 Nov | Zero glitches: no flicker, pop or jump at 60 fps | owner-feedback 109 | QA FLICKER | draft | 15 |
| 27 Nov | Open on the real-life moment the topic is about | owner-feedback 116 | CRITIC F3, F6 | story | 7 |
| 27 Nov | Focus, structure, reason (R-ref system map) | direction.md, references.md | CRITIC Ambition pass 4 (unnumbered) and Q44 | story | 9 |
| 27 Nov | Moves card to card 0.4-0.6 s (2.5D tech map) | owner-feedback 108 | CRITIC Ambition 5 (tech only; for web see N7) | draft | 15 |
| 26 Nov | Overlapped text, align the design | owner-feedback 100 | CRITIC Q47; QA STRAY, EDGES; review-gate OVERLAP | stills | 18 |
| 26 Nov | Judge against the owner's references, not our past reels | critic Ambition 1 | CRITIC Ambition 1 (unnumbered), Q52 | stills | 19 |
| 25 Nov | No skip days: a failed reel is fixed and posted | owner-feedback 89 | CRITIC (unnumbered "EXACT FIX" rule) | final | - |
| 25 Nov | Premium = one continuous world, real artifacts | owner-feedback 95 | CRITIC Premium check (PREMIUM 7+) | stills | 11, 19 |
| 24 Nov | One object on screen all reel is a fail | owner-feedback 80, 91 | QA VARIETY; CRITIC Q45 | draft | 16 |
| 24 Nov | "1,000 safe choices, one boring video": direction card before the build | owner-feedback 82 | CRITIC Q44 (STOP and REWATCH 7+); scripts/direction.mjs; review-gate | story | 19 |
| 24 Nov | Gold side-by-side decides | owner-feedback 81, critic Q43 | CRITIC Q43; QA LOOK | stills | - |
| 24 Nov | Whole hook question on frame 0 | critic Q42 | CRITIC Q42 | stills | 7 |
| 23 Nov | Plain black reels beat framed coloured ones | owner-feedback 75 | QA BLACKBG | stills | 13 |
| 22 Nov | Hue count in the focus window, read on every 0.1 s | critic Q37 | QA FOCUS; CRITIC Q37 | draft | 13 |
| 21 Nov | Idle element on screen: everything visible takes part | owner-feedback 73 | QA DEAD; mandatory 15; CRITIC Q23 | draft | 16 |
| 21 Nov | A weak illusion at phone size: test it on the frame first | owner-feedback 72 | QA MUTE; CRITIC Q11 | stills | 10 |
| 21 Nov | Doesn't look aligned | owner-feedback 66 | CRITIC Q47; align.mjs (scripts/qa) | stills | 18 |
| 21 Nov | A countdown label reads as a counter ahead of the voice | owner-feedback 68 | QA ELEMENTS, NUMBERS | draft | 6 |
| 16 Nov | Cover element inside the video | owner-feedback 63 | QA COVER | stills | - |
| 15 Nov | Too wiggly; similar colour grading | owner-feedback 58 | QA CALM, QA HUE; CRITIC Q32 | draft | 15, 13 |
| 15 Nov | Before and after must show the effect in a still | owner-feedback 56 | QA SPLIT, QA MUTE; CRITIC Q30 | stills | 10 |
| 14 Nov | Squeezed in one place of the screen | owner-feedback 52 | QA SPREAD; CRITIC Q23 | stills | 12 |
| 14 Nov | Demo frame faded grey, make it radiant | owner-feedback 55 | QA VIBRANCY, QA COLOUR; CRITIC Q28 | stills | 13 |
| 14 Nov | Web main elements more vibrant | owner-feedback 52 | QA VIBRANCY | stills | 13 |
| 13 Nov | Finger too bulky | owner-feedback 44 | QA BULK; CRITIC Q18 | stills | - |
| 13 Nov | Menu grid dull | owner-feedback 45 | QA VIBRANCY | stills | 13 |
| 13 Nov | Big type inside the safe zone; an item named is on screen when said | owner-feedback 51 | QA EDGES; CRITIC Q3 (voice vs picture) | stills | 6 |
| 12 Nov | Button press: the payoff was invisible | owner-feedback 37 | QA MUTE; CRITIC Q11 | stills | 10 |
| 12 Nov | Voice slowed and long | owner-feedback 41 | QA PACE; CRITIC Q5 | draft | 4 |
| 12 Nov | Sound effects feel cheap, toy-like | owner-feedback 40, 67 | QA SOUND (real samples, fallback warning); CRITIC Q6 | draft | 17 |
| 11 Nov | Sample and preview clean-up in the app | owner-feedback 35 | app check in scripts/check.mjs (app work: left to the app tracker) | - | - |
| 8 Nov | Tick sounds must be audible | owner-feedback 23 | QA SOUND, QA SYNC | draft | 17 |
| 8 Nov | Whooshes and swells too much | owner-feedback 25 | QA SOUND (SOUND DETAIL) | draft | 17 |
| 8 Nov | Too much packed into 20 s | owner-feedback 21 | QA PACE (words a second) | draft | 8 |
| 8 Nov | Natural pace 20-22 s, clear sentences | owner-feedback 31 | QA PACE | draft | 3, 4 |
| 8 Nov | A check that measures the input is not a check | owner-feedback 33 | runbook "Verify the output" + QA on the MP4 | final | - |
| 7 Nov | Reel barely moved | owner-feedback 15 | QA VARIETY, QA DEAD; mandatory FLOW | draft | 16 |
| 7 Nov | Developer-only topic | owner-feedback 16 | CRITIC F3 | story | 7 |
| 7 Nov | Text over text, labels over UI, subtitles slicing the subject | owner-feedback 17 | QA STRAY, EDGES; CRITIC Q2 | stills | 18 |
| 7 Nov | Motion jumps, dead stretches, no premium feel | owner-feedback 18 | mandatory FLOW 14-17; Premium check | draft | 15, 19 |
| 7 Nov | Report posted by reading the post check, never ask | owner-feedback 19 | process (runbook-daily), not a reel rule | - | - |
| 7 Nov | Read the trend lines every day | owner-feedback 20 | process (runbook-daily), not a reel rule | - | - |
