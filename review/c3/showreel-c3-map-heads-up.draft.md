DRAFT: PASS ce0f775a (showreel-c3-map-heads-up, 540x960 30 fps, real voice (Kokoro here), 19.4 s, built in 279 s)

# Draft gate: showreel-c3-map-heads-up

The whole reel at 540x960 and 30 fps with the real voice (Kokoro, Draft workflow run 48464067789 on main c85aa707), then every Output QA check valid at that size (scripts/draft.mjs). Rebuilt from the run log: the artifact host cannot be reached from a session, so each detail is the log row (non-FAIL rows are cut at 150 characters by the log). 2026-12-10

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | WARN | draft size | waived (owner chat 10 Dec: the gap rule only, draft 5 run 48461487599 fingerprint 1a54fd49: pauses 1.30 s before the payoff and 1.24 s, both under the |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.8 s, 1.6 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): move 1x, rustle 3x, snap 1x, swish 5x / SOUND DETAIL: 17 element sounds (from 52 cues); DENSITY max 3 i |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 8.5 s, over 25% fo |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) cover 1.2 s: subject vs its surroundings 0.05 (at least 0.2; the fogged Taj 0.03);  |
| BULK | SKIP | n/a for this reel | web only |
| VIBRANCY | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 3 of 19 one-second frames look like frame 0 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-c3-grey-text: bright 0.808 (gold 0.352), background 0.850 ( |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 279 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 86% of the zone over the captions (extent across x extent down); samples under 80%: 3% (at most 25%; the centred framed 15  |
| ELEMENTS | PASS | draft size | 15 new elements land (7.7 per 10 s), 1 picture changes; longest stretch with nothing new 2.7 s at 16.1-18.8 s (at most 3.0 s); pictures per 10 s: at l |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 2.20-2.23 s (5.8), 3.30 s (7.3), 18.80-19.17 s (59.1); |
| N7 | PASS | draft size | median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | WARN | draft size | hits +7.1 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 189 px 2.6x, 3.0s 183 px 2.7x, 6.0s 18 |
