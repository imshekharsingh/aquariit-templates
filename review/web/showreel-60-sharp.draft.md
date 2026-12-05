DRAFT: PASS c5c106a6 (showreel-60-sharp, 540x960 30 fps, real voice (Kokoro here), 13.2 s, built in 110 s)

# Draft gate: showreel-60-sharp

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-05T05:36Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 37 words in 11.2 s = 3.32 words/s overall; sentences: 0.5s 7w 3.72/s ok; 3.1s 14w 3.52/s ok; 7.6s 10w 4.27/s ok; 10.6s 6w 5.36/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 11.7 s, 1.5 s before the video ends (13.2 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 7x, move 2x, pop 1x, snap 3x, swish 3x, tick 11x, touch 1x,  / SOUND DETAIL: 17 element sounds (from 36 cues); DENSITY max 3 in 1 s, mean 1.57 a second (limit 4 in 1 s); median -17.4 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 9.5 s, over 25% for 0.5 s+: never; cover 0.7 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 5%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 5 Dec: the 59-label template look, judged on frames; SPREAD: captions at 75%, the strip under them is empty by design): solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+ |
| VIBRANCY | WARN | draft size | waived (owner chat 5 Dec: the 59-label template look, judged on frames; SPREAD: captions at 75%, the strip under them is empty by design): coloured pixels (S>0.35, V>0.35) a median 0.9% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.0%, most  |
| SPREAD | WARN | draft size | waived (owner chat 5 Dec: the 59-label template look, judged on frames; SPREAD: captions at 75%, the strip under them is empty by design): the lower third of the safe zone (y 59%-82% of the height) is 17% empty on average (at most 10%; the squeezed 13 Nov list |
| DEMO | WARN | draft size | waived (owner chat 5 Dec: the 59-label template look, judged on frames; SPREAD: captions at 75%, the strip under them is empty by design): inside the subject box the render recorded over 27 samples: saturation 0.03 (at least 0.35; the faded-grey 14 Nov tabs 0. |
| HUE | PASS | draft size | demo main hue 285 deg (23% of its colour, 16 samples in the subject box the render recorded) vs the last 3 web reels 57-inputzoom 105, 56-viewport 235, 55-glide 25 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 27 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 5 of 13 one-second frames look like frame 1 (38%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.265 (gold 0.098), background 0.021 (0.067), dark 65% (68%), grey 6% (2%), contrast 0.375 (0.144); washed-out frames 0 of 26 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 2 spoken numbers (2, 2); 0 large numbers read in 26 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 84% of 0.1 s steps, 135 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 1.8% in 0.2 s at the median (at most 3.5%), 3.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 7.0-7.1 s, 7.3-7.7 s, 10.1-10.5 s |
| MUTE | PASS | draft size | the fix moves 6.7% of the frame in 0.2 s at its most (10.6-12.1 s; at least 2%); the broken "before" 4.3% (1.6-3.1 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 396 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 9.57-9.60 s (7.7), 10.13 s (5.5); one-frame jumps over 5.0 (2.5x the motion around them): 1.27 s (5.3), 2.97 s (11.3), 7.33-7.47 s (119.9), 9.87-10.10 s (129.0), 10 |
| N7 | PASS | draft size | median move 0.30 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 40 % of actions have a hit, 0.15 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | PASS | draft size | 100 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 194 px at 1080 wide, 5.1x the median word (40 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.16
- LAB ticks: 0.15 high-band ticks a second against 3.18 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +0 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +3.4 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 225 deg against 45 deg of the previous reel = 180 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.30 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 40 % of actions have a hit, 0.15 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 16 s, FRAMES (540x960, 30 fps) 33 s, SOUND + MUX 3 s, OUTPUT QA 37 s, LAB (report only) 15 s; total 110 s.
