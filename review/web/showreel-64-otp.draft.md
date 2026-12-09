DRAFT: PASS 4d9cf7b5 (showreel-64-otp, 540x960 30 fps, real voice (Kokoro here), 19.2 s, built in 120 s)

# Draft gate: showreel-64-otp

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-09T08:39Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 42 words in 17.8 s = 2.36 words/s overall; sentences: 0.0s 6w 3.61/s ok; 2.8s 6w 3.70/s ok; 5.5s 8w 3.15/s ok; 9.1s 8w 3.39/s ok; 12.5s 5w 3.52/s ok; 15.1s 9w 3.36/s ok; pauses 1.16, 1.04, 1.08, 1.08, 1.18 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.8 s, 1.4 s before the video ends (19.2 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, click 2x, hit 3x, move 2x, pop 3x, snap 2x, swish 16x, thud 17x, / SOUND DETAIL: 25 element sounds (from 51 cues); DENSITY max 3 in 1 s, mean 1.35 a second (limit 4 in 1 s); median -17.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 6% of the frame at 17.5 s, over 25% for 0.5 s+: never; cover 12.6 s 1%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 10%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 2.2% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.0%, most 7.1% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 8% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 100% at 0.0 s |
| DEMO | WARN | draft size | waived (owner chat 9 Dec 2026, N7: the final lab read a 0.57 s median move at 60 fps with motion blur, the draft 0.37-0.40 s on the same build; by eye the card slide 6.0-6.3 s and dock 7.0-7.3 s are crisp; owner chat 9 Dec 2026: N4, the hero is the six code bo |
| HUE | PASS | draft size | demo main hue 95 deg (30% of its colour, 37 samples in the subject box the render recorded) vs the last 3 web reels 63-tel 224, 62-clamp 42, 61-selectall 156 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 20 of 255 over 39 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 8 of 19 one-second frames look like frame 9 (42%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.130 (gold 0.098), background 0.093 (0.067), dark 32% (68%), grey 3% (2%), contrast 0.123 (0.144); washed-out frames 0 of 38 (none s): dark backgro |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (6); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 80% of 0.1 s steps, 329 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 1.1% in 0.2 s at the median (at most 3.5%), 2.0% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 0.3-0.5 s, 13.5-13.7 s |
| MUTE | PASS | draft size | the fix moves 10.9% of the frame in 0.2 s at its most (12.8-14.3 s; at least 2%); the broken "before" 5.8% (1.1-2.6 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 576 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.67 s (14.4), 4.70-4.77 s (23.0), 7.33 s (6.1), 8.27-8.30 s (8.0), 9.50 s (6.7), 13.03-13.17 s (7.6), 15.93-16.00 s (76.1), 17.50-17.57 s (23.4), 18.10-18.13 s (5. |
| N7 | WARN | draft size | waived (owner chat 9 Dec 2026, N7: the final lab read a 0.57 s median move at 60 fps with motion blur, the draft 0.37-0.40 s on the same build; by eye the card slide 6.0-6.3 s and dock 7.0-7.3 s are crisp; owner chat 9 Dec 2026: N4, the hero is the six code bo |
| N14 | PASS | draft size | median hit offset +17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 105 px 2.4x, 3.0s 101 px 2.1x, 6.0s 100 px 2.3x, 9.0s 100 px 2.3x, 12.0s 103 px 2.1x, 15.0s 100 px 1.8x, 18.0s 100 px 1.8x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 194 px at 1080 wide, 3.6x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.4 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.26
- LAB ticks: 0.00 high-band ticks a second against 2.92 picture actions a second; 63 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +17 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.8 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 210 deg against 225 deg of the previous reel = 15 deg apart - UNDER the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 FAIL: median move 0.52 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset +17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 13 s, FRAMES (540x960, 30 fps) 54 s, SOUND + MUX 4 s, OUTPUT QA 25 s, LAB (report only) 19 s; total 120 s.
