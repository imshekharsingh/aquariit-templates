DRAFT: PASS f8bad887 (showreel-59-label, 540x960 30 fps, real voice (Kokoro here), 15.0 s, built in 93 s)

# Draft gate: showreel-59-label

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-04T15:39Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 36 words in 11.1 s = 3.25 words/s overall; sentences: 0.0s 5w 4.31/s quick (short line, warning); 1.8s 12w 3.43/s ok; 6.0s 13w 4.11/s ok; 9.9s 6w 5.17/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 11.1 s, 3.9 s before the video ends (15.0 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 15x, move 2x, pop 1x, snap 1x, swish 2x, tick 7x, touch 9x,  / SOUND DETAIL: 19 element sounds (from 47 cues); DENSITY max 3 in 1 s, mean 1.49 a second (limit 4 in 1 s); median -16.9 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 9.5 s, over 25% for 0.5 s+: never; cover 0.8 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 3%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames): solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: 0.0-14.5 s (largest 25680 px at 4.0 s) |
| VIBRANCY | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames): coloured pixels (S>0.35, V>0.35) a median 0.3% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.0%, most 0.9% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 5% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 14.5 s |
| DEMO | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames): inside the subject box the render recorded over 30 samples: saturation 0.05 (at least 0.35; the faded-grey 14 Nov tabs 0.21), colourfulness 14 (at least 32), contrast p95-p5 209 (at least |
| HUE | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames): demo main hue 35 deg (32% of its colour, 23 samples in the subject box the render recorded) vs the last 3 web reels 57-inputzoom 105, 56-viewport 235, 55-glide 25 (at least 40 deg from ea |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 30 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 9 of 15 one-second frames look like frame 5 (60%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.283 (gold 0.098), background 0.021 (0.067), dark 64% (68%), grey 5% (2%), contrast 0.388 (0.144); washed-out frames 0 of 30 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 164 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 1.5% in 0.2 s at the median (at most 3.5%), 3.6% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 5.6-6.0 s, 8.1-8.6 s, 14.3-14.8 s |
| MUTE | PASS | draft size | the fix moves 22.7% of the frame in 0.2 s at its most (7.7-9.2 s; at least 2%); the broken "before" 15.9% (8.6-10.1 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 450 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 1.57 s (8.6), 2.10-2.13 s (9.8), 2.40-2.57 s (11.1), 3.40-3.57 s (11.2), 4.90 s (5.2), 5.27 s (9.9), 8.63-8.70 s (6.1), 9.10 s (8.7), 9.30 s (4.5); one-frame jumps  |
| N7 | PASS | draft size | median move 0.43 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -59 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure) |
| N5 | WARN | draft size | only 20 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 161 px 4.0x, 3.0s 161 px 3.1x, 6.0s 161 px 4.6x, 9.0s 161 px 4.0x, 12.0s 161 px 4.1x (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 150 px at 1080 wide, 4.2x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.05
- LAB ticks: 0.13 high-band ticks a second against 3.00 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -59 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +3.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -4.8 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 220 deg against 300 deg of the previous reel = 80 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -59 ms, level inside the rule (owner 2 Dec, lab line 10 d; speech syllables count as hits in this measure)
- OWNERCHECK N5 WARN: only 20 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.13 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 16 s, FRAMES (540x960, 30 fps) 34 s, SOUND + MUX 4 s, OUTPUT QA 14 s, LAB (report only) 19 s; total 93 s.
