DRAFT: PASS 227a1a03 (showreel-59-label, 540x960 30 fps, real voice (Kokoro here), 12.5 s, built in 65 s)

# Draft gate: showreel-59-label

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-04T19:07Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 36 words in 11.0 s = 3.26 words/s overall; sentences: 0.0s 5w 4.31/s quick (short line, warning); 1.8s 12w 3.43/s ok; 6.0s 13w 4.09/s ok; 9.9s 6w 5.26/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 11.0 s, 1.5 s before the video ends (12.5 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 2x, hit 15x, move 2x, pop 1x, snap 1x, swish 2x, tick 7x, touch 7x,  / SOUND DETAIL: 18 element sounds (from 45 cues); DENSITY max 3 in 1 s, mean 1.70 a second (limit 4 in 1 s); median -16.8 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 9.5 s, over 25% for 0.5 s+: never; cover 0.8 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 2%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames; SPREAD: captions raised to 75% per the market study, the 79-82% strip is empty by design, not the 14 Nov squeezed layout): solid near-white shapes (a 7x7 core at 270x480: a finger, a white |
| VIBRANCY | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames; SPREAD: captions raised to 75% per the market study, the 79-82% strip is empty by design, not the 14 Nov squeezed layout): coloured pixels (S>0.35, V>0.35) a median 0.2% of the frame (at l |
| SPREAD | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames; SPREAD: captions raised to 75% per the market study, the 79-82% strip is empty by design, not the 14 Nov squeezed layout): the lower third of the safe zone (y 59%-82% of the height) is 16% |
| DEMO | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames; SPREAD: captions raised to 75% per the market study, the 79-82% strip is empty by design, not the 14 Nov squeezed layout): inside the subject box the render recorded over 25 samples: satur |
| HUE | WARN | draft size | waived (owner chat 4 Dec: calm-base premium standard, judged on frames; SPREAD: captions raised to 75% per the market study, the 79-82% strip is empty by design, not the 14 Nov squeezed layout): demo main hue 35 deg (32% of its colour, 14 samples in the subjec |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.3 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 6 of 255 over 25 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 7 of 13 one-second frames look like frame 5 (54%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.279 (gold 0.098), background 0.021 (0.067), dark 65% (68%), grey 5% (2%), contrast 0.387 (0.144); washed-out frames 0 of 25 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 78% of 0.1 s steps, 153 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 0.8% in 0.2 s at the median (at most 3.5%), 3.1% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 5.6-6.0 s, 8.1-8.6 s, 12.2-12.5 s |
| MUTE | PASS | draft size | the fix moves 23.8% of the frame in 0.2 s at its most (7.7-9.2 s; at least 2%) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 375 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.10-2.13 s (10.4), 2.40-2.57 s (5.4), 3.40-3.57 s (5.4), 5.27 s (9.8), 5.67-5.77 s (14.9), 8.13 s (4.4), 8.37 s (5.6), 8.63-8.70 s (8.1); one-frame jumps over 5.0  |
| N7 | PASS | draft size | median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -19 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 160 px 4.0x, 3.0s 160 px 2.7x, 6.0s 160 px 5.7x, 9.0s 160 px 4.0x, 12.0s 160 px 4.3x (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 156 px at 1080 wide, 4.1x the median word (39 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.22
- LAB ticks: 0.08 high-band ticks a second against 2.72 picture actions a second; 65 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -19 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +4.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 45 deg against 300 deg of the previous reel = 105 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -19 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (540x960, 30 fps) 23 s, SOUND + MUX 2 s, OUTPUT QA 9 s, LAB (report only) 13 s; total 65 s.
