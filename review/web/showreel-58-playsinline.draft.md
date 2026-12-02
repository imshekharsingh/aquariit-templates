DRAFT: PASS 215909ef (showreel-58-playsinline, 540x960 30 fps, real voice (Kokoro here), 18.0 s, built in 83 s)

# Draft gate: showreel-58-playsinline

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-02T23:43Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 46 words in 15.6 s = 2.96 words/s overall; sentences: 0.0s 8w 4.04/s ok; 2.6s 12w 3.37/s ok; 6.5s 5w 3.05/s ok; 8.8s 7w 3.07/s ok; 11.6s 5w 5.81/s quick (short line, warning); 13.1s 3w 4.29/s quick (short line, warning); 14.6s 6w 6.12/s quick (short line, warn |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 15.6 s, 2.4 s before the video ends (18.0 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 8x, hit 5x, move 2x, snap 3x, swish 5x, tick 4x, touch 7x, whoosh 1x / SOUND DETAIL: 22 element sounds (from 55 cues); DENSITY max 3 in 1 s, mean 1.54 a second (limit 4 in 1 s); median -16.4 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 18% of the frame at 7.5 s, over 25% for 0.5 s+: never; cover 1.4 s 10%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 115 px at 14.5 s) |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 13.4% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 10.9%, most 22.3% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 0% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 12% at 2.5 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 36 samples: saturation 0.78 (at least 0.35; the faded-grey 14 Nov tabs 0.21), colourfulness 64 (at least 32), contrast p95-p5 87 (at least 64) |
| HUE | PASS | draft size | demo main hue 285 deg (24% of its colour, 36 samples in the subject box the render recorded) vs the last 3 web reels 57-inputzoom 105, 56-viewport 235, 55-glide 25 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 36 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| VARIETY | PASS | draft size | 9 of 18 one-second frames look like frame 14 (50%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.099 (gold 0.098), background 0.067 (0.067), dark 66% (68%), grey 2% (2%), contrast 0.131 (0.144); washed-out frames 0 of 36 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 86% of 0.1 s steps, 187 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 0.8% in 0.2 s at the median (at most 3.5%), 2.1% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 0.4-0.5 s, 1.3-1.4 s, 1.8-1.9 s, 2.7-2.8 s, 4.3-4.4 s, 5.2-5.3 s, 7.0-7 |
| MUTE | PASS | draft size | the fix moves 2.7% of the frame in 0.2 s at its most (13.4-14.9 s; at least 2%); the broken "before" 11.0% (1.0-2.5 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 540 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 10.37-10.43 s (33.0); one-frame jumps over 5.0 (2.5x the motion around them): 0.30-0.33 s (5.7), 1.33 s (17.4), 1.70-1.73 s (5.7), 2.73 s (17.2), 3.17 s (30.5), 4.2 |
| N7 | PASS | draft size | median move 0.35 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -28 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure) |
| N5 | WARN | draft size | only 14 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 123 px 3.4x, 3.0s 60 px 2.0x, 6.0s 136 px 4.3x, 9.0s 60 px 1.6x, 12.0s 60 px 1.6x, 15.0s 60 px 1.7x (owner 2 Dec, lab line 10 a; read from the scene |

## LAB lines (report only)

- LAB keyword jump: largest word 122 px at 1080 wide, 2.7x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.21
- LAB ticks: 0.00 high-band ticks a second against 2.50 picture actions a second; 14 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -28 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +4.6 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -4.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 260 deg against 300 deg of the previous reel = 40 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.35 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -28 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure)
- OWNERCHECK N5 WARN: only 14 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 16 s, FRAMES (540x960, 30 fps) 34 s, SOUND + MUX 3 s, OUTPUT QA 10 s, LAB (report only) 16 s; total 83 s.
