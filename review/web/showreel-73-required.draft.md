DRAFT: PASS 5c21480e (showreel-73-required, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 16.7 s, built in 312 s)

# Draft gate: showreel-73-required

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-12T14:56Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 39 words in 14.9 s = 2.61 words/s overall; sentences: 0.0s 8w 3.96/s ok; 3.1s 9w 3.31/s ok; 6.8s 7w 3.50/s ok; 10.0s 8w 4.40/s ok; 13.2s 7w 4.12/s ok; pauses 1.08, 1.02, 1.16, 1.40 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 14.9 s, 1.8 s before the video ends (16.7 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 9x, hit 3x, move 6x, pop 3x, swish 9x, tick 3x, whoosh 1x / SOUND DETAIL: 15 element sounds (from 29 cues); DENSITY max 3 in 1 s, mean 0.98 a second (limit 4 in 1 s); median -15.9 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 7% of the frame at 2.0 s, over 25% for 0.5 s+: never; cover 1.4 s 1%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.12 / 0.0 %, H3 26.1 %, H4 0.78, H5 0.026, H6 0.54; H7 WARN 0.071 at 12 deg / 0.024 at 314 deg (C 0.010+ each, 120+ deg apart; report only); 34 samples; palette: the config's qa.palette; hero: the config's qa.subject) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 26.1% of the frame, p99 C 0.122, C over 0.15 on 0.0% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 9.5 s |
| DEMO | PASS | draft size | inside the config's qa.subject over 34 samples: contrast p95-p5 176 (at least 64); saturation 0.52 and colourfulness 47 reported only (HARMONY judges colour) |
| HUE | PASS | draft size | demo main hue 345 deg (30% of its colour, 34 samples in the config's qa.subject) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 40 deg from each) |
| FOCUS | PASS | draft size | 0.3-2.3 s, 5 samples: 2 hues in the demo (at most 3), colourfulness subject 96 vs the rest 69 (the subject must be higher) |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 8 of 255 over 34 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 5 of 17 one-second frames look like frame 5 (29%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.144 (gold 0.098), background 0.028 (0.067), dark 69% (68%), grey 1% (2%), contrast 0.239 (0.144); washed-out frames 0 of 33 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 86% of 0.1 s steps, 130 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.0% in 0.2 s at the median (at most 3.5%), 3.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 1.3-1.4 s, 2.8-3.1 s, 8.5-8.8 s, 12.3-12.6 s |
| MUTE | PASS | draft size | the fix moves 6.2% of the frame in 0.2 s at its most (10.5-12.0 s; at least 2%); the broken "before" 15.1% (1.4-2.9 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 501 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.93 s (9.8); one-frame jumps over 5.0 (2.5x the motion around them): none (tap-to-pay test render 2: panel vanish 7.5, token scramble 12.7) |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset -4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 80 px 1.0x, 3.0s 66 px 1.0x, 6.0s 66 px 1.5x, 9.0s 66 px 1.4x, 12.0s 46 px 1.1x, 15.0s 46 px 1.1x (owner 2 Dec, lab line 10 a; read from the scene D |
| LOOKKIT | WARN | draft size | text on a fractional pixel at rest: #em "Mia Hart" from 0.00 s; text on a fractional pixel at rest: #pw "you@fernway.dev" from 0.00 s; text on a fractional pixel at rest: #shA "optional" from 0.00 s; text on a fractional pixel at rest: #sbtn "Sign up" from 0.0 |

## LAB lines (report only)

- LAB keyword jump: largest word 72 px at 1080 wide, 1.2x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.28
- LAB ticks: 0.00 high-band ticks a second against 3.41 picture actions a second; 45 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -4 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +3.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -0.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -9 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 330 deg against 228 deg of the previous reel = 102 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 17 s, FRAMES (1080x1920, 30 fps, crf 18) 238 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 16 s, LAB (report only) 24 s; total 312 s.
