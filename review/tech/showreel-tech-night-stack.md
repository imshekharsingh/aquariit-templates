# showreel-tech-night-stack (tech)

## REEL CARD
IDEA: Tech buyer's question, verdict series (no series name): is night mode real, or faked? Neither: the phone takes up to 15 quick grainy shots, lines them up, drops what moved and stacks them so the random grain fades; it only picks the brightness and colour. Verdict: skip paying more just for night mode (the budget Pixel 10a has Night Sight).
CLIENT: 23 Dec 10:33 IST: topics too premium/boring; any topic is fine if the story and the inside animation are good. Our best Tech reel ever was night mode (15 Nov, 1,468), retold here as a question with an answer and a verdict. Rethink thread: board 40/50, series rules (one stamp at the verdict, a new thing after the midpoint, plain words), v5 cuts (S7 gone, S5 the reveal).
STEP: scene + config built 23 Dec (local frames checked); next the voice-only run, draft-local, full-size look, then the rethink thread reviews the draft.
NEXT: no post date until the draft passes review (hidden true). When final and reviewed: add to templates/lab/lab.json.
TRIED AND REJECTED: "Nothing is fake" (too strong: ML picks colour); "mid-range phones match a Pro at night" (not sourced); sensor-size buy line (second idea late, cut by series review); iPhone frame count (Apple gives none).

## SCOUT
FACTS: Google Research "Night Sight: Seeing in the Dark on Pixel Phones" (2018): up to 15 frames handheld, up to 333 ms each; rejects pieces of frames it can't align; merging reduces noise; tone mapped "brighter than reality" on purpose; learning-based white balance. Google Store Pixel 10a specs: Night Sight listed; from $549 (US page).
DO NOT SAY: "we tested"; that iPhone takes 15 photos; that cheap phones match a Pro at night; "nothing is fake".
SCOUT: DONE 23 Dec

## CLIENT
CURRENT DRAFT: #0 (scene built, local frames only)
CLIENT NOTES: 0 of 0 hold (draft #0) (no client notes under the posting plan)

## LOCKED
- house look tech-graphite-cobalt; our own drawn phone and street (no logos, no copied UI).
- frame 0 finished: tag, the fixed title question, the phone up on a dark street with "Hold still" and its ring counting.
- the 15 shots fan out, line up, stack into the screen: grain really averages (noise / sqrt(count)), never a fake blur-off.
- shared series pieces from scripts/kit/payorskip.js (tag, ONE SKIP stamp at the verdict, NEXT end card), never hand-set.
- the phone acts on every line (HERO ACTS).

## SCRIPT
SCRIPT: Your phone says hold still. Is it photographing the dark, or faking it? / Google says Pixel phones can take up to fifteen quick, grainy photos. / The phone lines them up, and drops any part that moved. / The grain changes in every photo. The street doesn't. So stacking them fades the grain. / It isn't one photo. It's many, stacked together. Then the phone picks the brightness and colour. / Even the budget Pixel does this. So skip paying more just for night mode. / Send this to someone who's buying a phone.
SCRIPT: VOICE CHECK 23 Dec 2026: sample runs 51274537249 and 51295721101 at speed .9 (lines 1-4 heard as written; "fifteen" heard as 15). Lines 5-7 changed after: heard in the voice-only run before draft-local.

SCRIPT: TIMED 23 Dec 2026 89 words, 34.6 s, 2.57 w/s (real voice, voice-only run 51304828496, every word heard; then breaths of 0.35 s+ between sentences and speed .8 on "Then the phone picks..." and the send line after PACE; reel 36.8 s)

References used (design/references.md): RS-49-1

## GATE (design/mandatory.md; builder, 23 Dec 2026)
1. Topic: PASS: a buyer's question every phone owner meets ("hold still" at night), retold from our best Tech topic as a question with a late reveal and a verdict
2. Frame 0: PASS: tag, the fixed title question, the phone up on a dark street with "Hold still" and its ring counting from 0.0 s (3 things)
3. Safe zone: PASS: AUTO SAFE ZONE: ok (preflight 23 Dec); title y 156 css, phone y 250-698 css, captions / chip y 742 css, send y 800 css, source y 852 css
4. No overlap: PASS: AUTO OVERLAP: none; the captions end where the Pixel 10a chip takes their slot; the send pill and source sit under it
5. Motion: PASS: still camera with a 3 % push; the phone acts on every sentence (sweep while the ring counts, recoil per shot, nod as they line up, dip on "moved", lean, pull into the stack, step forward, turn on "isn't one photo", jolt on the stamp, rise on "send")
6. Subtitles: PASS: kit word captions, 30 css, from 0.0 s to the verdict
7. Voice: PASS: 13 timed sentences, 88 words, one fact per line, breaths of 0.35 s+, ends ~34.6 s (reel 36.8 s): fits
8. Sound: PASS: one cue per event (direction card 7); bed ducked under the voice
9. Payoff: PASS: keep frame: SKIP stamp on the phone, Pixel 10a chip, source, send pill; end card over the dimmed phone
10. Facts: PASS: Google Research Night Sight (2018) and Google Store Pixel 10a specs (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-tech-night-stack, channel tech, postOn 2026-12-25 postAt 20:00, hidden true until LEARNING PASS + final render
12. Review file: PASS: this file, reel card at the top
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 79% (median step 1.1)
17. Strobes: PASS: AUTO FLOW: strobes 0

PREMIUM: animation 7/10 (t 18.5 s the 15 shots stack into the screen and the grain melts away), cleanliness 7/10 (t 0.0 s one phone on a dark street under one question), premium 7/10 (t 29 s the phone with the SKIP stamp and the Pixel 10a chip)

LOCAL DRAFT: PASS ddf6eab1 voice c9c58522b526 (showreel-tech-night-stack; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-23T12:42Z, 780 s)
UI CLEAN: PASS (showreel-tech-night-stack; 2026-12-23T12:33Z)
SCRIPT CLEAR: PASS (showreel-tech-night-stack; 2026-12-23T12:33Z)
HERO IDLE: PASS (showreel-tech-night-stack; 2026-12-23T12:36Z)
HERO ACTS: PASS (showreel-tech-night-stack; 2026-12-23T12:37Z)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 100 px at 1080 wide, 1.8x the median word (56 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.14
- LAB ticks: 0.24 high-band ticks a second against 2.39 picture actions a second; 10 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -10.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.1 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -17 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 223 deg, saturation 44 %))
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 10 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
