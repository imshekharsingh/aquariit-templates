DRAFT: PASS 52d1416e (showreel-65-lazy-v2, 540x960 30 fps, real voice (Kokoro here), 19.4 s, built in 387 s)

# Draft gate: showreel-65-lazy-v2

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-10T07:50Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 18.0 s, 1.4 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, pop 2x, snap 1x, swish 23x, thud 2x, whoosh 1x / SOUND DETAIL: 17 element sounds (from 27 cues); DENSITY max 3 in 1 s, mean 0.89 a second (limit 4 in 1 s); median -16.0 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 4.0 s, over 25% for 0.5 s+: never; cover 1.4 s 2%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 52%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 14.4% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.9%, most 19.8% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 0% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 0% at 0.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 39 samples: saturation 0.35 (at least 0.35; the faded-grey 14 Nov tabs 0.21), colourfulness 55 (at least 32), contrast p95-p5 221 (at least 64) |
| HUE | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 16 of 255 over 39 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 9 of 19 one-second frames look like frame 10 (47%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.314 (gold 0.098), background 0.114 (0.067), dark 43% (68%), grey 7% (2%), contrast 0.342 (0.144); washed-out frames 0 of 39 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (40); 1 large numbers read in 10 frames, 1 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 90% of 0.1 s steps, 362 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| MUTE | PASS | draft size | the fix moves 34.0% of the frame in 0.2 s at its most (6.1-7.6 s; at least 2%); the broken "before" 8.8% (4.7-6.2 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.37 s (5.1), 1.33 s (4.0), 1.70 s (4.4), 2.03-2.47 s (133.5), 8.60-8.63 s (5.9), 10.10 s (4.6), 11.37 s (6.9), 11.67-12.20 s (97.4), 13.37 s (6.1), 13.67-14.13 s ( |
| N7 | PASS | draft size | median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset +16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 106 px 2.9x, 3.0s 100 px 2.6x, 6.0s 100 px 2.5x, 9.0s 100 px 2.5x, 12.0s 100 px 2.5x, 15.0s 100 px 2.6x, 18.0s 100 px 2.6x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 214 px at 1080 wide, 5.9x the median word (39 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.10 high-band ticks a second against 2.73 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +16 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.2 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -2.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -14 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 260 deg against 213 deg of the previous reel = 47 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +16 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 18 s, FRAMES (540x960, 30 fps) 293 s, SOUND + MUX 6 s, OUTPUT QA 35 s, LAB (report only) 28 s; total 387 s.
