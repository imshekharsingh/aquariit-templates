DRAFT: PASS a8299f6d (showreel-c3-stretched-photo, 540x960 30 fps, real voice (Kokoro here), 17.4 s, built in 299 s)

# Draft gate: showreel-c3-stretched-photo

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). Draft workflow run 47527031288 on main 54d0bda, 5 Dec 2026. Written from the run log (the session cannot download the run's artifact).

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 47 words in 16.3 s = 2.88 words/s overall; sentences: 0.0s 5w 3.57/s ok; 2.0s 5w 3.79/s ok; 3.5s 6w 3.61/s ok; 6.0s 6w 4.17/s quick (short line, warni |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.3 s, 1.1 s before the video ends (17.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): move 1x, rustle 8x, snap 2x, swish 7x / SOUND DETAIL: 17 element sounds (from 68 cues); DENSITY max 3 i |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 1.5 s, over 25% fo |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) waived (builder, 5 Dec 2026: Turns Out look v2 is a light paper desk by rule, rules |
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
| VARIETY | PASS | draft size | 4 of 17 one-second frames look like frame 2 (24%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (builder, 5 Dec 2026: Turns Out look v2 is a light paper desk by rule |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 99% of 0.1 s steps, 311 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 82% of the zone over the captions (extent across x extent down); samples under 80%: 0% (at most 25%; the centred framed 15  |
| ELEMENTS | PASS | draft size | 11 new elements land (6.3 per 10 s), 0 picture changes; longest stretch with nothing new 2.3 s at 0.0-2.3 s (at most 3.0 s); pictures per 10 s: at lea |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 521 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 6.77 s (9.7), 10.00 s (4.9); one-frame jumps over 5.0  |
| N7 | PASS | draft size | median move 0.40 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | WARN | draft size | hits +7.1 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 48 % of actions have a hit, 0.17 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 224 px 2.0x, 3.0s 224 px 2.0x, 6.0s 22 |
