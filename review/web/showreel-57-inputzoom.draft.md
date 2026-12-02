DRAFT: PASS 122250fa (showreel-57-inputzoom, 540x960 30 fps, real voice (Kokoro here), 19.0 s, built in 126 s)

# Draft gate: showreel-57-inputzoom

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-02T11:49Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 59 words in 17.8 s = 3.31 words/s overall; sentences: 0.0s 13w 4.19/s ok; 3.8s 23w 3.46/s ok; 10.9s 17w 3.39/s ok; 16.7s 6w 5.56/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.8 s, 1.2 s before the video ends (19.0 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 3x, hit 8x, move 2x, snap 3x, swish 5x, tick 20x, touch 3x, whoosh 1 / SOUND DETAIL: 29 element sounds (from 70 cues); DENSITY max 3 in 1 s, mean 1.54 a second (limit 4 in 1 s); median -16.1 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 0.5 s, over 25% for 0.5 s+: never; cover 0.8 s 4%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 3.8% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 2.7%, most 14.1% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 5% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 38 samples: saturation 0.51 (at least 0.35; the faded-grey 14 Nov tabs 0.21), colourfulness 44 (at least 32), contrast p95-p5 112 (at least 64) |
| HUE | PASS | draft size | demo main hue 105 deg (20% of its colour, 38 samples in the subject box the render recorded) vs the last 3 web reels 56-viewport 235, 55-glide 25, 54-accent 335 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 38 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| VARIETY | PASS | draft size | 5 of 19 one-second frames look like frame 6 (26%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.097 (gold 0.098), background 0.073 (0.067), dark 68% (68%), grey 2% (2%), contrast 0.132 (0.144); washed-out frames 0 of 38 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 2 spoken numbers (16, 16); 13 large numbers read in 26 frames, 1 places, 1 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 96% of 0.1 s steps, 396 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.0% in 0.2 s at the median (at most 3.5%), 4.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 0.3-0.6 s, 1.2-1.9 s, 3.6-4.4 s, 5.6-6.1 s, 13.6-14.0 s, 16.3-16.6 s |
| MUTE | PASS | draft size | the fix moves 16.4% of the frame in 0.2 s at its most (15.5-17.0 s; at least 2%); the broken "before" 18.3% (1.8-3.3 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 570 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.53 s (4.6), 3.97 s (10.6), 5.70-6.00 s (16.9), 10.67 s (9.6), 15.83 s (8.3); one-frame jumps over 5.0 (2.5x the motion around them): 3.53 s (40.7), 4.00-4.07 s (1 |

## LAB lines (report only)

- LAB keyword jump: largest word 200 px at 1080 wide, 3.9x the median word (46 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.03
- LAB ticks: 0.11 high-band ticks a second against 2.84 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -8 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.4 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -17 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 201 deg against 300 deg of the previous reel = 99 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt

Timing: VOICE (Kokoro) 21 s, FRAMES (540x960, 30 fps) 33 s, SOUND + MUX 4 s, OUTPUT QA 43 s, LAB (report only) 17 s; total 126 s.
