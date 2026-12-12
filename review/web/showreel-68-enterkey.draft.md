DRAFT: PASS 96bd0034 (showreel-68-enterkey, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 15.6 s, built in 210 s)

# Draft gate: showreel-68-enterkey

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-12T04:54Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 38 words in 14.2 s = 2.68 words/s overall; sentences: 0.0s 8w 4.21/s ok; 3.1s 9w 4.37/s ok; 6.3s 7w 3.72/s ok; 9.4s 7w 4.27/s ok; 12.6s 7w 4.43/s ok; pauses 1.18, 1.18, 1.18, 1.58 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 14.2 s, 1.4 s before the video ends (15.6 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 4x, hit 1x, move 3x, pop 3x, swish 5x, tick 3x, whoosh 1x / SOUND DETAIL: 10 element sounds (from 19 cues); DENSITY max 3 in 1 s, mean 0.69 a second (limit 4 in 1 s); median -17.4 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 10.0 s, over 25% for 0.5 s+: never; cover 1.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 3%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.13 / 0.2 %, H3 3.7 %, H4 0.71, H5 0.017, H6 0.21; H7 ok 0.049 at 80 deg / 0.017 at 255 deg (C 0.010+ each, 120+ deg apart; report only); 32 samples; palette: the web channel palette (design/colour-system.md section 4); hero: the hero zone ( |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 3.7% of the frame, p99 C 0.127, C over 0.15 on 0.2% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 26 px at 12.5 s) |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 6% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 11.5 s |
| DEMO | PASS | draft size | inside the hero zone (no recorded box) over 32 samples: contrast p95-p5 190 (at least 64); saturation 0.26 and colourfulness 26 reported only (HARMONY judges colour) |
| HUE | WARN | draft size | waived (owner chat 12 Dec: sand keyboard 35 vs 42 deg, channel support colour, HARMONY passes): demo main hue 35 deg (22% of its colour, 32 samples in the hero zone (no recorded box)) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 40 deg  |
| FOCUS | PASS | draft size | 0.3-2.3 s, 5 samples: 1 hues in the demo (at most 3), colourfulness subject 25 vs the rest 24 (the subject must be higher) |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 27 of 255 over 32 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 6 of 16 one-second frames look like frame 5 (38%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.211 (gold 0.098), background 0.100 (0.067), dark 24% (68%), grey 19% (2%), contrast 0.218 (0.144); washed-out frames 0 of 31 (none s): brightness  |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 60% of 0.1 s steps, 199 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 0.6% in 0.2 s at the median (at most 3.5%), 3.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 2.8-3.1 s, 9.2-9.7 s, 11.1-11.9 s, 12.3-12.5 s |
| MUTE | PASS | draft size | the fix moves 4.6% of the frame in 0.2 s at its most (0.6-2.1 s; at least 2%); the broken "before" 24.3% (1.6-3.1 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 468 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.17-0.27 s (26.3), 0.53-0.63 s (28.3), 0.90-1.17 s (34.8), 7.67 s (23.9); one-frame jumps over 5.0 (2.5x the motion around them): 0.13 s (5.6), 0.60-0.77 s (8.5),  |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | WARN | draft size | median move 0.28 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset -24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 80 px 1.0x, 3.0s 66 px 1.0x, 6.0s 66 px 1.4x, 9.0s 66 px 1.0x, 12.0s 52 px 1.2x, 15.0s 52 px 1.2x (owner 2 Dec, lab line 10 a; read from the scene D |
| LOOKKIT | WARN | draft size | part badge flies over the text "p" at 5.40 s (route the path around text, or lift the text out of the way); part badge flies over the text "m" at 5.53 s (route the path around text, or lift the text out of the way); text on a fractional pixel at rest: i.key "s |

## LAB lines (report only)

- LAB keyword jump: largest word 80 px at 1080 wide, 1.5x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.47
- LAB ticks: 0.06 high-band ticks a second against 2.18 picture actions a second; 32 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -24 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.1 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 214 deg against 220 deg of the previous reel = 6 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 WARN: median move 0.28 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (1080x1920, 30 fps, crf 18) 146 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 13 s, LAB (report only) 23 s; total 210 s.
