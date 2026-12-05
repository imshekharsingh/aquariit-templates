DRAFT: PASS 41eb3a2f (showreel-c3-push-door, 540x960 30 fps, real voice (Kokoro here), 18.3 s, built in 312 s)

# Draft gate: showreel-c3-push-door

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-05T22:44Z. Draft run 47577948223 (claude/c3-push-door-pace3).

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 48 words in 16.9 s = 2.83 words/s overall; sentences: 0.0s 4w 5.71/s quick (short line, warning); 1.5s 4w 4.55/s quick (short line, warning); 2.9s 5w 3.38/s ok; 5.2s 10w 4.42/s ok; 8.3s 7w 4.27/s ok; 10.7s 6w 3.66/s ok; 13.3s 9w 4.50/s ok; 16.3s 3w 4.84/s quic |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.9 s, 1.4 s before the video ends (18.3 s) |
| LOUD | PASS | draft size | -14.5 LUFS, true peak -4.2 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): click 2x, move 1x, rustle 2x, snap 6x, swish 4x, tick 2x / SOUND DETAIL: 14 element sounds (from 47 cues); DENSITY max 3 in 1 s, mean 0.85 a second (limit 4 in 1 s); median -17.2 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 7% of the frame at 17.5 s, over 25% for 0.5 s+: never; cover 0.0 s 5%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%; left/right/top/bottom 0.0-18.3 s declared (the shop door fills the frame by design (t |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) waived (builder, 6 Dec 2026, told to the owner chat: v2 is a full-frame door at dusk by the client's brief (P3 suspended, the hero fills 88 %); LOOK compares light with the dark grey-text gold, |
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
| VARIETY | PASS | draft size | 6 of 18 one-second frames look like frame 0 (33%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (builder, 6 Dec 2026, told to the owner chat: v2 is a full-frame door at dusk by the client's brief (P3 suspended, the hero fills 88 %); LOOK compares light with the dark grey-tex |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 348 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 95% of the zone over the captions (extent across x extent down); samples under 80%: 0% (at most 25%; the centred framed 15 Nov Mona Lisa cut 80%): none |
| ELEMENTS | PASS | draft size | 18 new elements land (9.8 per 10 s), 6 picture changes; longest stretch with nothing new 1.4 s at 4.5-5.9 s (at most 3.0 s); pictures per 10 s: at least 3 (from 0.0 s; not required: one design changed in place, engine design) |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 549 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.70 s (5.7), 1.43 s (4.0), 3.33-3.37 s (18.6), 9.33 s (10.7), 17.60-18.00 s (29.6); one-frame jumps over 5.0 (2.5x the motion around them): 4.10 s (7.8), 4.40 s (7 |
| N7 | PASS | draft size | median move 0.43 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | WARN | draft size | hits +7.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | only 17 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.11 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 288 px 2.2x, 3.0s 278 px 3.0x, 6.0s 225 px 2.5x, 9.0s 290 px 3.2x, 12.0s 282 px 3.1x, 15.0s 304 px 3.7x, 18.0s 280 px 2.1x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 320 px at 1080 wide, 3.1x the median word (104 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.09
- LAB ticks: 0.11 high-band ticks a second against 3.39 picture actions a second; 17 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +33 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.8 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -19 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 47 deg against 49 deg of the previous reel = 2 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 WARN: hits +7.8 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 17 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.11 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 14 s, FRAMES (540x960, 30 fps) 262 s, SOUND + MUX 4 s, OUTPUT QA 12 s, LAB (report only) 16 s; total 312 s.
