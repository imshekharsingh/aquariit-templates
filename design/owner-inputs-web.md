# Owner inputs: web and all channels (tracker, 2 Dec 2026)

Every owner input about web, or about all channels, taken from design/owner-feedback.md, design/critic.md, design/direction.md and the owner-chat
lines of design/handoff-log.md. Tech-only, Turns Out-only and app-only inputs are left out (they get their own trackers; about 60 such lines).
Read with design/owner-bar.md (the 20 rules; the "bar #" column points there).

"Enforced by" means what stops a bad reel today:
- QA <NAME>: an automatic Output QA check in scripts/qa/output-qa.py that FAILS the reel (names as in its OQA lines).
- CRITIC Qn / Fn: a numbered question in design/critic.md. A person must look; nothing is measured.
- REPORT: scripts/qa/lab-lines.py prints a LAB line, always exit 0, never fails a reel.
- NOTHING: no check, no numbered question. The rule exists only as text.
Earliest gate: story / stills / draft / final (the 3-gate rule, design/runbook-reels.md). Where a QA check is only partial, the missing half has its own NOTHING row.

## NOTHING rows (14): the rules no check and no question enforces
| # | date | input | where it lives | what is missing | earliest gate |
|---|---|---|---|---|---|
| N1 | 2 Dec | Full plain sentences, no shorthand openers ("Wet iPhone?") | owner-feedback 119, owner-bar 3 | a script check on the voice text: every line has a verb and 4+ words (build in the STORY gate) | story |
| N2 | 2 Dec | Topic and story shown to the owner before any build | owner-feedback 120, owner-bar 1 | only daily-run text; no file proves the owner's go (build: a `go` line in the direction card the gate reads) | story |
| N3 | 2 Dec | Props look real | owner-feedback 118, owner-bar 11 | web critic questions cover look vs gold only; no question asks "would this pass as a real page" | stills |
| N4 | 2 Dec | Lab (a): key word 180+ px, 4-10x body | direction.md line 10 | lab-lines prints "not measured" (no tesseract on the runner) and the critic has no numbered question | stills |
| N5 | 2 Dec | Lab (c): a high tick on every small change | direction.md line 10 | REPORT only, and it cannot tell a tick on a small change from any other hit | draft |
| N6 | 20 Nov | A colour combination that shows thought (palette with a reason per hue) | owner-feedback 64 | HUE counts hues and GRADE compares frames; neither judges whether the pairing was chosen | stills |
| N7 | 28 Nov | Focus hand-over and transitions 0.3-0.4 s, crisp ease-out, no wait over 0.5 s | owner-feedback 117 | no QA measures move duration (lab MOVES shows it, report only); critic Ambition 5 covers 2.5D maps only | draft |
| N8 | 5 and 11 Nov | A technical word or plural read wrong ("Wi-Fi", "photos") | owner-feedback 14, 36 | only "listen" text; the voice check measures speed, not pronunciation | draft |
| N9 | 21 Nov | Never claim a viewer asked for something ("You asked us") | owner-feedback 70 | critic Q3 compares voice to picture, not to truth about viewers | story |
| N10 | 25 and 29 Nov | No giant keyword bar, no selection box with handles, no one-line transcript with grey older words | owner-feedback 87, 97, safety.md 20 | safety.md item, no script and no critic number | stills |
| N11 | 2 Dec | Reviewer signs the stills and the draft, not only the final | owner (2 Dec task) | new: the review file has no STILLS and DRAFT verdict lines yet (added to review/TEMPLATE.md by this push's runbook rule) | stills |
| N12 | 27 Nov | Whole-frame map: a per-beat plan for top band, middle subject, edges and background | owner-feedback 112 | direction card text only; SPREAD measures a final outcome, not the plan | story |
| N13 | 26 Nov | "When we know what's missing, why not fix it": HIGH upgrades go into the same fix | owner-feedback 107, critic Ambition 3 | a line of critic text, nothing checks that the fix list contains the HIGH items | final |
| N14 | 2 Dec | Lab (d): sound on the frame or up to 20 ms before; hits at most 6 dB over the bed | direction.md line 10 | REPORT only (viewport: +45 ms late, never failed anything) | draft |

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
