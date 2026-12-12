DRAFT: PASS 0b595827 (showreel-67-faq, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 18.2 s, built in 275 s)

# Draft gate: showreel-67-faq

The whole reel at 1080x1920 and 30 fps (checks run on a 540x960 copy) with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-12T07:44Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 42 words in 16.2 s = 2.60 words/s overall; sentences: 0.0s 7w 3.10/s ok; 3.3s 11w 3.72/s ok; 7.3s 7w 4.07/s ok; 10.5s 8w 3.51/s ok; 13.9s 9w 3.95/s ok; pauses 1.00, 1.08, 1.44, 1.14 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.2 s, 2.0 s before the video ends (18.2 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): hit 4x, move 3x, pop 1x, swish 12x, touch 3x / SOUND DETAIL: 4 element sounds (from 10 cues); DENSITY max 2 in 1 s, mean 0.40 a second (limit 4 in 1 s); median -17.1 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 12.5 s, over 25% for 0.5 s+: never; cover 1.2 s 1%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 16%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.14 / 0.6 %, H3 7.6 %, H4 0.73, H5 0.026, H6 0.50; H7 ok 0.044 at 81 deg / 0.025 at 259 deg (C 0.010+ each, 120+ deg apart; report only); 37 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 7.6% of the frame, p99 C 0.141, C over 0.15 on 0.6% |
| BULK | PASS | draft size | solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s) |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 17.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 37 samples: contrast p95-p5 187 (at least 64); saturation 0.31 and colourfulness 42 reported only (HARMONY judges colour) |
| HUE | WARN | draft size | waived (owner chat session_01AYvWRhykdyMDYDGccKVe5a, 11 Dec: same reason as 66-focus; the locked web floor (W-F) sets a sand hero, so the main hue repeats; this reel's own accent, the focus-blue tags and pulse with terracotta on the fault, must carry it. HARMO |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 30 of 255 over 37 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 6 of 18 one-second frames look like frame 4 (33%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.236 (gold 0.098), background 0.111 (0.067), dark 36% (68%), grey 3% (2%), contrast 0.264 (0.144); washed-out frames 0 of 36 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 79% of 0.1 s steps, 293 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | WARN | draft size | waived (owner chat session_01AYvWRhykdyMDYDGccKVe5a, 11 Dec: same reason as 66-focus; the locked web floor (W-F) sets a sand hero, so the main hue repeats; this reel's own accent, the focus-blue tags and pulse with terracotta on the fault, must carry it. HARMO |
| MUTE | PASS | draft size | the fix moves 18.6% of the frame in 0.2 s at its most (11.7-13.2 s; at least 2%); the broken "before" 4.5% (1.6-3.1 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 546 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 6.83-6.87 s (22.6), 8.97 s (13.1), 9.37 s (24.0), 9.90-9.93 s (12.9), 10.70-11.03 s (22.0), 11.60 s (5.0), 15.10 s (43.3); one-frame jumps over 5.0 (2.5x the motion |
| SCRIPT | PASS | draft size | timed on the real voice (SCRIPT: TIMED line) |
| N7 | PASS | draft size | median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset +23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 33 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 175 px 2.7x, 3.0s 188 px 2.9x, 6.0s 188 px 2.9x, 15.0s 175 px 4.0x (owner 2 Dec, lab line 10 a; read from the scene DOM) |
| LOOKKIT | WARN | draft size | part code flies over the text "3" at 7.33 s (route the path around text, or lift the text out of the way); part code flies over the text "POPULAR QUESTIONS" at 7.33 s (route the path around text, or lift the text out of the way); part code flies over the text  |

## LAB lines (report only)

- LAB keyword jump: largest word 190 px at 1080 wide, 3.3x the median word (58 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.30
- LAB ticks: 0.05 high-band ticks a second against 2.14 picture actions a second; 27 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +23 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.9 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 221 deg against 220 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 13 s, FRAMES (1080x1920, 30 fps, crf 18) 203 s, SOUND + MUX 6 s, CHECK COPY (540x960) 2 s, OUTPUT QA 16 s, LAB (report only) 25 s; total 275 s.
