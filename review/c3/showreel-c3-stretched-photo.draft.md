DRAFT: PASS 59553ccf (showreel-c3-stretched-photo, 540x960 30 fps, real voice (Kokoro here), 19.0 s, built in 170 s)

# Draft gate: showreel-c3-stretched-photo

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). Draft workflow run 47552752161 on main 34e46b1 (#2272, the poster redesign), 2026-12-05; written from the run log (the artifact host is blocked in sessions).

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 52 words in 17.4 s = 3.00 words/s overall; sentences: 0.0s 6w 3.53/s ok; 2.2s 6w 4.05/s quick (short line, warning); 4.1s 7w 3.98/s ok; 6.7s 7w 4.02/s |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.4 s, 1.6 s before the video ends (19.0 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): move 1x, rustle 10x, snap 3x, swish 10x / SOUND DETAIL: 22 element sounds (from 89 cues); DENSITY max 3 |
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
| VARIETY | PASS | draft size | 5 of 19 one-second frames look like frame 9 (26%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (builder, 5 Dec 2026: Turns Out look v2 is a light paper desk by rule |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 291 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 84% of the zone over the captions (extent across x extent down); samples under 80%: 0% (at most 25%; the centred framed 15  |
| ELEMENTS | PASS | draft size | 18 new elements land (9.5 per 10 s), 0 picture changes; longest stretch with nothing new 1.6 s at 12.4-14.0 s (at most 3.0 s); pictures per 10 s: at l |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 570 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 7.60 s (5.2), 8.57 s (7.4), 10.80 s (5.9); one-frame j |
| N7 | PASS | draft size | median move 0.40 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset +3 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 224 px 3.5x, 3.0s 224 px 3.6x, 6.0s 22 |
