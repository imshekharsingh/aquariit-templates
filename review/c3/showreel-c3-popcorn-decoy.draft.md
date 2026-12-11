DRAFT: PASS 7caf19e1 (showreel-c3-popcorn-decoy, 540x960 30 fps, real voice (Kokoro here), 18.6 s, built in 156 s)

# Draft gate: showreel-c3-popcorn-decoy

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-11T13:07Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 46 words in 17.2 s = 2.68 words/s overall; sentences: 0.0s 9w 4.09/s ok; 3.3s 9w 3.52/s ok; 7.0s 9w 3.52/s ok; 11.0s 11w 3.77/s ok; 15.0s 8w 3.74/s ok; pauses 1.10, 1.12, 1.50, 1.08 |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 17.2 s, 1.4 s before the video ends (18.6 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.4 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): click 9x, move 3x, snap 4x, swish 4x / SOUND DETAIL: 18 element sounds (from 84 cues); DENSITY max 3 in 1 s, mean 1.03 a second (limit 4 in 1 s); median -16.3 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 10.0 s, over 25% for 0.5 s+: never; cover 0.9 s 1%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%; left/right/top 0.0-2.4 s declared (frame 0 is a close-up on the large tub (camera 1.4 |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) cover 0.9 s: subject vs its surroundings 0.25 (at least 0.2; the fogged Taj 0.03); washed-out frames (black point over 0.3) 0 of 38 (0%, at most 20%) |
| HARMONY | PASS | draft size | (H1 100 %, H2 p99 0.13 / 0.5 %, H3 38.1 %, H4 0.79, H5 0.054, H6 0.32; H7 WARN 0.035 at 79 deg / 0.042 at 0 deg (C 0.010+ each, 120+ deg apart; report only); 38 samples; palette: the config's qa.palette; hero: the subject box the render recorded; look c3-burgu |
| VIBRANCY | PASS | draft size | alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 38.1% of the frame, p99 C 0.131, C over 0.15 on 0.5% |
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
| VARIETY | PASS | draft size | 3 of 19 one-second frames look like frame 4 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-c3-grey-text: bright 0.218 (gold 0.352), background 0.093 (0.233), dark 45% (32%), grey 2% (5%), contrast 0.271 (0.343); washed-out frames 0 of 37 (none s) |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 99% of 0.1 s steps, 256 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 99% of the zone over the captions (extent across x extent down); samples under 80%: 0% (at most 25%; the centred framed 15 Nov Mona Lisa cut 80%): none |
| ELEMENTS | PASS | draft size | 11 new elements land (5.9 per 10 s), 3 picture changes; longest stretch with nothing new 2.0 s at 4.5-6.5 s (at most 3.0 s); pictures per 10 s: at least 2 (from 0.0 s; not required: one design changed in place, engine design) |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 558 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 1.50 s (6.7), 6.77 s (4.2), 12.57 s (8.6), 14.37-14.43 s (10.8), 17.03-17.10 s (39.3); one-frame jumps over 5.0 (2.5x the motion around them): 9.30 s (5.8), 9.63 s  |
| SCRIPT | WARN | draft size | no "SCRIPT: TIMED <date> <words> words, <span> s, <overall> w/s" line in review/c3/showreel-c3-popcorn-decoy.md: time every line on the real voice first (Voice check sample, then x 1.25 for a statement and x 1.4 for a question or a comma pause; studio-scriptwr |
| N7 | PASS | draft size | median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset -17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 33 % of actions have a hit, 0.27 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 191 px 2.4x, 3.0s 183 px 2.7x, 6.0s 183 px 2.7x, 9.0s 183 px 2.7x, 12.0s 183 px 2.7x, 15.0s 183 px 2.5x, 18.0s 112 px 2.4x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 204 px at 1080 wide, 3.5x the median word (76 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.02
- LAB ticks: 0.27 high-band ticks a second against 3.55 picture actions a second; 33 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -17 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.5 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: -0.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 350 deg against 38 deg of the previous reel = 49 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset -17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 33 % of actions have a hit, 0.27 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 13 s, FRAMES (540x960, 30 fps) 99 s, SOUND + MUX 3 s, OUTPUT QA 17 s, LAB (report only) 17 s; total 156 s.
