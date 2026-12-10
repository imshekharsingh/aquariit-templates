DRAFT: PASS 91f1a18c (showreel-65-lazy-v3, 540x960 30 fps, real voice (Kokoro here), 19.4 s, built in 100 s)

# Draft gate: showreel-65-lazy-v3

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-10T23:21Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 18.0 s, 1.4 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 5x, hit 2x, move 1x, pop 7x, snap 1x, swish 22x, thud 7x, whoosh 2x / SOUND DETAIL: 24 element sounds (from 45 cues); DENSITY max 3 in 1 s, mean 1.26 a second (limit 4 in 1 s); median -17.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 12.5 s, over 25% for 0.5 s+: never; cover 1.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 39%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.11 / 0.0 %, H3 2.1 %, H4 0.65, H5 0.012, H6 0.13; H7 ok 0.023 at 76 deg / 0.011 at 256 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.1% of the frame, p99 C 0.109, C over 0.15 on 0.0% |
| BULK | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 38 samples: contrast p95-p5 189 (at least 64); saturation 0.19 and colourfulness 21 reported only (HARMONY judges colour) |
| HUE | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 22 of 255 over 39 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| VARIETY | PASS | draft size | 3 of 19 one-second frames look like frame 17 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.176 (gold 0.098), background 0.082 (0.067), dark 49% (68%), grey 8% (2%), contrast 0.204 (0.144); washed-out frames 0 of 39 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (40); 11 large numbers read in 10 frames, 3 places, 2 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 94% of 0.1 s steps, 373 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| MUTE | PASS | draft size | the fix moves 20.4% of the frame in 0.2 s at its most (6.1-7.6 s; at least 2%); the broken "before" 20.5% (4.7-6.2 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.07-0.13 s (5.1), 0.47-1.70 s (24.8), 1.93-2.17 s (64.2), 2.50 s (4.6), 4.13-4.50 s (73.7), 5.50-6.07 s (23.6), 6.37 s (4.3), 6.80-7.00 s (7.5), 7.37-7.43 s (32.3) |
| N7 | PASS | draft size | median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset -3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |
| N4 | WARN | draft size | waived (owner chat 10 Dec: N4 = the 180 px keyword-every-3-s rule; this reel's client-approved restraint pass keeps one hero number (the dial) and no shouting type, so a giant word per window would be a downgrade; N5 = tick density, the client-approved pass B  |

## LAB lines (report only)

- LAB keyword jump: largest word 260 px at 1080 wide, 4.2x the median word (52 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.09
- LAB ticks: 0.10 high-band ticks a second against 2.32 picture actions a second; 37 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -3 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.0 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -6.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -14 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 220 deg against 213 deg of the previous reel = 7 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 FAIL: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 15 s, FRAMES (540x960, 30 fps) 30 s, SOUND + MUX 4 s, OUTPUT QA 26 s, LAB (report only) 16 s; total 100 s.
