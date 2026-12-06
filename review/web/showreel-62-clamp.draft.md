DRAFT: PASS 5b8dcf54 (showreel-62-clamp, 540x960 30 fps, real voice (Kokoro here), 18.4 s, built in 155 s)

# Draft gate: showreel-62-clamp

The whole reel at 540x960 and 30 fps with the real voice (Kokoro, Draft workflow run 47644888583), then every Output QA check valid at that size (scripts/draft.mjs). Rebuilt from that run's log by the builder (this session cannot download artifacts; details cut at 150 characters as the log prints them). DRAFT CHECKS for showreel-62-clamp (18.4 s, real voice (Kokoro here))

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | PASS | draft size | 49 words in 15.5 s = 3.17 words/s overall; sentences: 1.4s 5w 4.03/s quick (short line, warning); 3.4s 4w 5.13/s quick (short line, warning); 4.8s 17w |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 16.9 s, 1.5 s before the video ends (18.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, move 2x, snap 5x, swish 6x, tick 5x, whoosh 1x / SOUND DETAIL: 11 element sounds (from |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 16% of the frame at 0.0 s, over 25% f |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat session_01AYvWRiv7tmZ9knZ21bUX4x, 6 Dec: one warm-white product card on black held calm is the subject, the client's 6 Dec brief an |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 6.4% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 6.2%, most 21.5% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 3% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s |
| DEMO | WARN | draft size | waived (owner chat session_01AYvWRiv7tmZ9knZ21bUX4x, 6 Dec: one warm-white product card on black held calm is the subject, the client's 6 Dec brief an |
| HUE | PASS | draft size | demo main hue 45 deg (27% of its colour, 37 samples in the subject box the render recorded) vs the last 3 web reels 61-selectall 156, 57-inputzoom 105 |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.2 s |
| BLACKBG | PASS | draft size | background outside the subject: median brightness 10 of 255 over 37 samples (at most 32) |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | WARN | draft size | waived (owner chat session_01AYvWRiv7tmZ9knZ21bUX4x, 6 Dec: one warm-white product card on black held calm is the subject, the client's 6 Dec brief an |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.275 (gold 0.098), background 0.067 ( |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 4 spoken numbers (2, 2, 3, 2); 34 large numbers read in 52 frames, 2 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 54% of 0.1 s steps, 380 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 0.4% in 0.2 s at the median (at most 3.5%), 2.0% on average (at most 5%; the 15 Nov "too wiggly" form cut  |
| MUTE | PASS | draft size | the fix moves 26.2% of the frame in 0.2 s at its most (2.6-4.1 s; at least 2%); the broken "before" 26.2% (2.2-3.7 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 550 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.17 s (25.1), 2.83-2.90 s (15.9), 9.73-9.77 s (42.5), |
| N7 | PASS | draft size | median move 0.32 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset -40 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 56 % of actions have a hit, 0.16 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 80 px 1.7x, 3.0s 80 px 1.7x, 6.0s 80 p |

## LAB lines (report only)

- LAB keyword jump: largest word 86 px at 1080 wide, 1.7x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 7.0 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.48
- LAB ticks: 0.16 high-band ticks a second against 0.44 picture actions a second; 56 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -40 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.1 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 270 deg against 60 deg of the previous reel = 150 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.32 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset -40 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 56 % of actions have a hit, 0.16 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

18 pass, 0 fail, 6 warn, 14 skipped; VOICE (Kokoro) 16 s, FRAMES (540x960, 30 fps) 39 s, SOUND + MUX 4 s, OUTPUT QA 71 s, LAB (report only) 19 s; total 155 s
