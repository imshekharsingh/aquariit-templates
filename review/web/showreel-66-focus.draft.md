DRAFT: PASS d460a107 (showreel-66-focus, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 19.4 s, built in 121 s)

# Draft gate: showreel-66-focus

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-11T18:06Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 43 words in 16.5 s = 2.60 words/s overall; sentences: 0.0s 9w 3.36/s ok; 3.8s 12w 3.85/s ok; 8.1s 8w 3.64/s ok; 11.5s 5w 3.42/s ok; 14.3s 9w 4.02/s ok; pauses 1.14, 1.18, 1.16, 1.34 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.5 s, 2.9 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -3.0 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): hit 3x, move 7x, pop 5x, snap 3x, swish 5x, touch 2x, whoosh 1x / SOUND DETAIL: 10 element sounds (from 15 cues); DENSITY max 2 in 1 s, mean 0.87 a second (limit 4 in 1 s); median -16.8 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 13.5 s, over 25% for 0.5 s+: never; cover 1.2 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.12 / 0.0 %, H3 5.4 %, H4 0.72, H5 0.012, H6 0.14; H7 ok 0.047 at 76 deg / 0.011 at 258 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 5.4% of the frame, p99 C 0.119, C over 0.15 on 0.0% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 50% at 0.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 39 samples: contrast p95-p5 197 (at least 64); saturation 0.30 and colourfulness 33 reported only (HARMONY judges colour) |
| HUE | WARN | draft size | waived (owner chat 11 Dec: the locked web floor (W-F) sets a sand hero, so the main hue repeats; the same conflict as 65-lazy-v3. The focus-blue ring and terracotta give this reel its own accent. HARMONY must still pass.): demo main hue 35 deg (23% of its colo |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 13 of 255 over 39 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 4 of 19 one-second frames look like frame 5 (21%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.174 (gold 0.098), background 0.055 (0.067), dark 58% (68%), grey 2% (2%), contrast 0.235 (0.144); washed-out frames 0 of 39 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 77% of 0.1 s steps, 354 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.1% in 0.2 s at the median (at most 3.5%), 3.8% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 0.2-0.4 s, 3.5-3.7 s, 5.0-5.3 s, 8.7-9.0 s, 11.5-12.0 s, 14.2-14.6 s, 1 |
| MUTE | PASS | draft size | the fix moves 8.1% of the frame in 0.2 s at its most (14.9-16.4 s; at least 2%); the broken "before" 3.7% (1.8-3.3 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 9.30-9.57 s (8.4), 11.57-11.60 s (9.9), 14.40 s (14.2), 14.73 s (5.9), 14.97 s (5.6); one-frame jumps over 5.0 (2.5x the motion around them): 1.00 s (7.6), 1.70 s ( |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | WARN | draft size | hits +9.4 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | only 11 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 188 px 3.2x, 3.0s 188 px 3.3x, 6.0s 188 px 3.3x, 9.0s 188 px 3.4x, 12.0s 188 px 3.3x, 15.0s 188 px 3.4x, 18.0s 188 px 3.4x (owner 2 Dec, lab line 10 |
| LOOKKIT | SKIP | n/a for this reel | look kit not on for this reel (config "look") |

## LAB lines (report only)

- LAB keyword jump: largest word 212 px at 1080 wide, 3.3x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.20
- LAB ticks: 0.10 high-band ticks a second against 3.35 picture actions a second; 11 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -45 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +9.4 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: -7.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 218 deg against 220 deg of the previous reel = 2 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hits +9.4 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 11 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 14 s, FRAMES (1080x1920, 30 fps, crf 18) 56 s, SOUND + MUX 5 s, CHECK COPY (540x960) 2 s, OUTPUT QA 15 s, LAB (report only) 23 s; total 121 s.
