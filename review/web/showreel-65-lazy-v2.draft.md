DRAFT: PASS b569a60f (showreel-65-lazy-v2, 540x960 30 fps, real voice (Kokoro here), 19.4 s, built in 279 s)

# Draft gate: showreel-65-lazy-v2

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-10T09:37Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 18.0 s, 1.4 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -13.9 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, pop 2x, snap 1x, swish 23x, thud 2x, whoosh 1x / SOUND DETAIL: 17 element sounds (from 27 cues); DENSITY max 3 in 1 s, mean 0.89 a second (limit 4 in 1 s); median -16.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 10.0 s, over 25% for 0.5 s+: never; cover 1.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 20%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| HARMONY | PASS | draft size | (H1 97 %, H2 p99 0.11 / 0.1 %, H3 2.7 %, H4 0.81, H5 0.017, H6 0.64; H7 WARN 0.008 at 77 deg / 0.016 at 262 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.7% of the frame, p99 C 0.110, C over 0.15 on 0.1% |
| BULK | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s |
| DEMO | PASS | draft size | inside the subject box the render recorded over 39 samples: contrast p95-p5 216 (at least 64); saturation 0.22 and colourfulness 33 reported only (HARMONY judges colour) |
| HUE | WARN | draft size | waived (owner chat 10 Dec, on the critic's round-2 advice: BULK = 0-7.5 s only, the shop page's light header and nav strip on the dark stage; HUE = the red fault, locked line 5; PACE = the 1.44 s pause of the locked CLEAR script and v1's measured voice.at, wai |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 23 of 255 over 39 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 9 of 19 one-second frames look like frame 10 (47%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.319 (gold 0.098), background 0.102 (0.067), dark 42% (68%), grey 7% (2%), contrast 0.338 (0.144); washed-out frames 0 of 39 (none s): brightness 0 |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (40); 1 large numbers read in 10 frames, 1 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 90% of 0.1 s steps, 371 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.8% in 0.2 s at the median (at most 3.5%), 4.8% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 2.4-2.7 s, 7.4-7.7 s, 9.5-9.8 s, 11.2-11.7 s, 13.3-13.5 s, 16.8-17.6 s, |
| MUTE | PASS | draft size | the fix moves 32.8% of the frame in 0.2 s at its most (6.1-7.6 s; at least 2%); the broken "before" 9.0% (4.7-6.2 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.03-2.07 s (127.0), 2.30-2.47 s (49.2), 8.60-8.63 s (6.1), 10.10 s (4.7), 11.37 s (5.5), 11.70 s (5.9), 11.93-12.20 s (99.6), 13.37 s (5.8), 13.67-13.77 s (138.9), |
| N7 | PASS | draft size | median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset +13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 106 px 2.9x, 3.0s 100 px 2.6x, 6.0s 100 px 2.5x, 9.0s 100 px 2.5x, 12.0s 100 px 2.5x, 15.0s 100 px 2.6x, 18.0s 100 px 2.6x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 344 px at 1080 wide, 8.2x the median word (40 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.10
- LAB ticks: 0.10 high-band ticks a second against 3.14 picture actions a second; 36 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +13 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.2 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -14 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 219 deg against 213 deg of the previous reel = 5 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 13 s, FRAMES (540x960, 30 fps) 209 s, SOUND + MUX 5 s, OUTPUT QA 25 s, LAB (report only) 21 s; total 279 s.
