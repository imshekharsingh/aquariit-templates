DRAFT: PASS eb96c3ca (showreel-71-buttontype, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 17.1 s, built in 259 s)

# Draft gate: showreel-71-buttontype

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-12T14:19Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 40 words in 15.4 s = 2.60 words/s overall; sentences: 0.0s 9w 3.98/s ok; 3.4s 9w 3.88/s ok; 6.9s 7w 3.80/s ok; 9.9s 8w 3.64/s ok; 13.6s 7w 3.85/s ok; pauses 1.16, 1.16, 1.14, 1.48 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 15.4 s, 1.7 s before the video ends (17.1 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -3.0 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 10x, hit 3x, move 6x, pop 2x, swish 10x, tick 4x, whoosh 1x / SOUND DETAIL: 16 element sounds (from 36 cues); DENSITY max 3 in 1 s, mean 1.02 a second (limit 4 in 1 s); median -18.2 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 8% of the frame at 1.0 s, over 25% for 0.5 s+: never; cover 1.4 s 4%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.10 / 0.0 %, H3 25.4 %, H4 0.78, H5 0.018, H6 0.51; H7 WARN 0.079 at 164 deg / 0.019 at 212 deg (C 0.010+ each, 120+ deg apart; report only); 35 samples; palette: the config's qa.palette; hero: the config's qa.subject) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 25.4% of the frame, p99 C 0.095, C over 0.15 on 0.0% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 4% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 9.0 s |
| DEMO | PASS | draft size | inside the config's qa.subject over 35 samples: contrast p95-p5 161 (at least 64); saturation 0.70 and colourfulness 52 reported only (HARMONY judges colour) |
| HUE | PASS | draft size | demo main hue 165 deg (28% of its colour, 35 samples in the config's qa.subject) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 40 deg from each) |
| FOCUS | PASS | draft size | 0.3-2.3 s, 5 samples: 2 hues in the demo (at most 3), colourfulness subject 98 vs the rest 68 (the subject must be higher) |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 12 of 255 over 35 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 4 of 17 one-second frames look like frame 4 (24%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.183 (gold 0.098), background 0.054 (0.067), dark 65% (68%), grey 1% (2%), contrast 0.257 (0.144); washed-out frames 0 of 34 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 95% of 0.1 s steps, 229 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.3% in 0.2 s at the median (at most 3.5%), 3.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 3.1-3.5 s, 8.1-8.3 s, 11.9-12.1 s |
| MUTE | PASS | draft size | the fix moves 10.8% of the frame in 0.2 s at its most (10.3-11.8 s; at least 2%); the broken "before" 8.8% (1.2-2.7 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 513 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.83 s (4.2), 3.27 s (13.9), 5.70-5.80 s (6.4), 12.73 s (8.5), 14.53 s (8.6), 15.80 s (9.1); one-frame jumps over 5.0 (2.5x the motion around them): 0.57 s (10.5),  |
| SCRIPT | WARN | draft size | no "SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s" line in review/web/showreel-71-buttontype.md: time every line on the real voice first (Voice check sample, then x 1.25 for a statement and x 1.4 for a question or a comma pause; studio-scriptwrit |
| N7 | PASS | draft size | median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset -47 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 80 px 1.0x, 3.0s 80 px 1.2x, 6.0s 66 px 1.5x, 9.0s 66 px 1.4x, 12.0s 66 px 1.6x, 15.0s 46 px 1.1x (owner 2 Dec, lab line 10 a; read from the scene D |
| LOOKKIT | WARN | draft size | text on a fractional pixel at rest: #shA "Show" from 0.00 s; text on a fractional pixel at rest: #sbtn "Sign in" from 0.00 s; text scaled at rest (x1.070): #shA "Show" from 0.00 s; text scaled at rest (x1.070): #sbtn "Sign in" from 0.00 s; text on a fractional |

## LAB lines (report only)

- LAB keyword jump: largest word 66 px at 1080 wide, 1.1x the median word (62 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.15
- LAB ticks: 0.00 high-band ticks a second against 2.81 picture actions a second; 35 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -47 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +4.6 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -1.6 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -10 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 173 deg against 228 deg of the previous reel = 55 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -47 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 15 s, FRAMES (1080x1920, 30 fps, crf 18) 184 s, SOUND + MUX 8 s, CHECK COPY (540x960) 2 s, OUTPUT QA 17 s, LAB (report only) 24 s; total 259 s.
