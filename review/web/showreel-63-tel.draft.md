DRAFT: PASS 6df3b1b3 (showreel-63-tel, 540x960 30 fps, real voice (Kokoro here), 16.6 s, built in 109 s)

# Draft gate: showreel-63-tel

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-06T13:12Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 41 words in 13.6 s = 3.01 words/s overall; sentences: 1.5s 5w 3.62/s ok; 3.5s 9w 4.41/s ok; 6.3s 5w 3.42/s ok; 8.3s 12w 3.70/s ok; 12.1s 4w 3.45/s ok; 13.9s 6w 5.26/s quick (short line, warning) |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 15.1 s, 1.5 s before the video ends (16.6 s) |
| LOUD | PASS | draft size | -14.1 LUFS, true peak -2.6 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 2x, hit 2x, move 3x, snap 1x, swish 4x, tick 5x, touch 1x, whoosh 1x / SOUND DETAIL: 9 element sounds (from 16 cues); DENSITY max 3 in 1 s, mean 0.55 a second (limit 4 in 1 s); median -15.0 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 8% of the frame at 12.0 s, over 25% for 0.5 s+: never; cover 3.8 s 2%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 5%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 6 Dec: light day, rules-web 8; white card and call sheet on a cream ground; the push-in on the number runs the card to the edges; calm holds): solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 2.8% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.3%, most 9.0% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s |
| DEMO | WARN | draft size | waived (owner chat 6 Dec: light day, rules-web 8; white card and call sheet on a cream ground; the push-in on the number runs the card to the edges; calm holds): inside the subject box the render recorded over 34 samples: saturation 0.01 (at least 0.35; the fa |
| HUE | PASS | draft size | demo main hue 225 deg (35% of its colour, 34 samples in the subject box the render recorded) vs the last 3 web reels 62-clamp 42, 61-selectall 156, 57-inputzoom 105 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.2 s |
| BLACKBG | WARN | draft size | waived (owner chat 6 Dec: light day, rules-web 8; white card and call sheet on a cream ground; the push-in on the number runs the card to the edges; calm holds): background outside the subject: median brightness 236 of 255 over 34 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 7 of 17 one-second frames look like frame 8 (41%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (owner chat 6 Dec: light day, rules-web 8; white card and call sheet on a cream ground; the push-in on the number runs the card to the edges; calm holds): vs gold showreel-46-tabw |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 51% of 0.1 s steps, 323 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 0.4% in 0.2 s at the median (at most 3.5%), 3.5% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 2.7-3.3 s, 8.3-8.6 s, 15.4-15.7 s, 15.9-16.3 s |
| MUTE | PASS | draft size | the fix moves 44.4% of the frame in 0.2 s at its most (2.6-4.1 s; at least 2%); the broken "before" 44.4% (2.6-4.1 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 498 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.90-3.00 s (23.4), 8.37 s (14.6), 15.43 s (28.9), 15.93-16.07 s (35.8); one-frame jumps over 5.0 (2.5x the motion around them): 0.53-0.60 s (19.2), 8.40 s (6.7), 1 |
| N7 | PASS | draft size | median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | WARN | draft size | hits +7.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 94 px 2.4x, 3.0s 124 px 2.1x, 6.0s 124 px 2.1x, 9.0s 124 px 2.1x, 12.0s 124 px 2.1x, 15.0s 124 px 2.1x (owner 2 Dec, lab line 10 a; read from the sc |

## LAB lines (report only)

- LAB keyword jump: largest word 108 px at 1080 wide, 1.9x the median word (68 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.58
- LAB ticks: 0.06 high-band ticks a second against 0.78 picture actions a second; 40 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -17 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.8 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -16 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 180 deg against 60 deg of the previous reel = 120 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 FAIL: hits +7.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 19 s, FRAMES (540x960, 30 fps) 45 s, SOUND + MUX 4 s, OUTPUT QA 14 s, LAB (report only) 21 s; total 109 s.
