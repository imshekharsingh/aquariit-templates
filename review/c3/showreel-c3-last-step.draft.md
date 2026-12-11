DRAFT: PASS b2f36bae (showreel-c3-last-step, 540x960 30 fps, real voice (Kokoro here), 19.3 s, built in 99 s)

# Draft gate: showreel-c3-last-step

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-11T01:09Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 47 words in 17.7 s = 2.66 words/s overall; sentences: 0.0s 7w 2.99/s ok; 3.4s 13w 4.28/s ok; 7.9s 11w 3.33/s ok; 12.2s 7w 3.24/s ok; 15.5s 9w 4.21/s ok; pauses 1.10, 1.40, 1.06, 1.12 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.7 s, 1.6 s before the video ends (19.2 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): click 3x, rustle 9x, snap 3x, swish 8x / SOUND DETAIL: 24 element sounds (from 99 cues); DENSITY max 3 in 1 s, mean 1.27 a second (limit 4 in 1 s); median -16.7 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 14.5 s, over 25% for 0.5 s+: never; cover 0.9 s 1%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 14%; left/top/bottom 11.3-14.3 s declared (the camera is in close (1.75) on the last nosi |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) cover 0.9 s: subject vs its surroundings 0.38 (at least 0.2; the fogged Taj 0.03); washed-out frames (black point over 0.3) 0 of 39 (0%, at most 20%) |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.13 / 0.0 %, H3 1.8 %, H4 0.70, H5 0.026, H6 0.36; H7 ok 0.021 at 85 deg / 0.023 at 209 deg (C 0.010+ each, 120+ deg apart; report only); 39 samples; palette: the config's qa.palette; hero: the subject box the render recorded) |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.8% of the frame, p99 C 0.131, C over 0.15 on 0.0% |
| BULK | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 5 of 19 one-second frames look like frame 3 (26%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-c3-grey-text: bright 0.256 (gold 0.352), background 0.177 (0.233), dark 23% (32%), grey 22% (5%), contrast 0.220 (0.343); washed-out frames 0 of 38 (none s): washed-out  |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (55); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 87% of 0.1 s steps, 300 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 95% of the zone over the captions (extent across x extent down); samples under 80%: 5% (at most 25%; the centred framed 15 Nov Mona Lisa cut 80%): 15.0-15.5 s, 16.5-17.0 s |
| ELEMENTS | PASS | draft size | 15 new elements land (7.8 per 10 s), 0 picture changes; longest stretch with nothing new 1.9 s at 1.0-2.9 s (at most 3.0 s); pictures per 10 s: at least 1 (from 0.0 s; not required: one design changed in place, engine design) |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 577 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 9.33 s (4.4), 12.10 s (4.6); one-frame jumps over 5.0 (2.5x the motion around them): 7.80 s (8.3), 9.00 s (30.0), 9.40 s (12.3), 10.63 s (19.1) (tap-to-pay test ren |
| N7 | PASS | draft size | median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | WARN | draft size | hits +6.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 210 px 2.5x, 3.0s 200 px 2.4x, 6.0s 200 px 2.4x, 9.0s 200 px 2.4x, 12.0s 70 px 1.0x, 15.0s 200 px 2.4x, 18.0s 200 px 2.4x (owner 2 Dec, lab line 10  |

## LAB lines (report only)

- LAB keyword jump: largest word 138 px at 1080 wide, 2.4x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.23
- LAB ticks: 0.05 high-band ticks a second against 3.28 picture actions a second; 36 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +20 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.8 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -14 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 177 deg against 38 deg of the previous reel = 138 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hits +6.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (540x960, 30 fps) 40 s, SOUND + MUX 4 s, OUTPUT QA 22 s, LAB (report only) 15 s; total 99 s.
