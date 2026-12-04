DRAFT: PASS 02c8b60f (showreel-59-label, 540x960 30 fps, real voice (Kokoro here), 15.0 s, built in 80 s)

# Draft gate: showreel-59-label

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-04T06:27Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 36 words in 11.1 s = 3.25 words/s overall; sentences: 0.0s 5w 4.31/s quick (short line, warning); 1.8s 12w 3.43/s ok; 6.0s 13w 4.11/s ok; 9.9s 6w 5.17/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 11.1 s, 3.9 s before the video ends (15.0 s) |
| LOUD | PASS | draft size | -13.9 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 9x, move 2x, snap 2x, swish 2x, tick 10x, touch 6x, whoosh 1 / SOUND DETAIL: 19 element sounds (from 49 cues); DENSITY max 3 in 1 s, mean 1.50 a second (limit 4 in 1 s); median -17.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 8% of the frame at 8.0 s, over 25% for 0.5 s+: never; cover 0.8 s 3%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 3.6% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 2.4%, most 9.8% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 8% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 12.5 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 30 samples: saturation 0.67 (at least 0.35; the faded-grey 14 Nov tabs 0.21), colourfulness 47 (at least 32), contrast p95-p5 151 (at least 64) |
| HUE | PASS | draft size | demo main hue 165 deg (26% of its colour, 30 samples in the subject box the render recorded) vs the last 3 web reels 57-inputzoom 105, 56-viewport 235, 55-glide 25 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 30 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| VARIETY | PASS | draft size | 5 of 15 one-second frames look like frame 14 (33%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.106 (gold 0.098), background 0.090 (0.067), dark 47% (68%), grey 1% (2%), contrast 0.136 (0.144); washed-out frames 0 of 30 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 171 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.0% in 0.2 s at the median (at most 3.5%), 3.3% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 2.1-2.3 s, 5.3-5.5 s, 8.2-8.5 s, 9.7-10.0 s |
| MUTE | PASS | draft size | the fix moves 20.5% of the frame in 0.2 s at its most (7.7-9.2 s; at least 2%) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 450 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.07-0.13 s (24.1), 0.83-0.87 s (26.4), 8.17 s (21.2), 8.60-8.73 s (14.9), 9.23-9.30 s (13.3), 10.37-10.40 s (21.9), 11.47 s (22.0), 12.57-12.60 s (22.2); one-frame |
| N7 | PASS | draft size | median move 0.37 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -39 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure) |
| N5 | WARN | draft size | 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | PASS | draft size | 100 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 196 px at 1080 wide, 4.5x the median word (42 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.1 s - inside the rule (1.5 s); references about 2.3 s; still share 0.07
- LAB ticks: 0.13 high-band ticks a second against 3.93 picture actions a second; 21 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -39 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +4.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -4.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 180 deg against 300 deg of the previous reel = 120 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.37 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -39 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure)
- OWNERCHECK N5 WARN: 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (540x960, 30 fps) 36 s, SOUND + MUX 3 s, OUTPUT QA 9 s, LAB (report only) 15 s; total 80 s.
