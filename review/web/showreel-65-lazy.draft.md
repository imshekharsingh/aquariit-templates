DRAFT: FAIL 4a510f93 PACE 1.46s 1 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: pause too long: 1.46 s (at most 1.2 s, one payoff pause up 

# Draft gate: showreel-65-lazy

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-10T02:13Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | SKIP | n/a for this reel | no real media in the config |
| PACE | FAIL | draft size | 1 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: pause too long: 1.46 s (at most 1.2 s, one payoff pause up to 1.6 s) / 47 words in 18.0 s = 2.61 words/s overall; sentences: 0.0s 10w 3.40/s ok; 4.4s 8w 3.88/s |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 18.0 s, 1.4 s before the video ends (19.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, pop 2x, snap 1x, swish 19x, thud 2x, whoosh 1x / SOUND DETAIL: 17 element sounds (from 28 cues); DENSITY max 3 in 1 s, mean 0.89 a second (limit 4 in 1 s); median -16.4 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 10.0 s, over 25% for 0.5 s+: never; cover 1.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | WARN | draft size | waived (owner chat 10 Dec: LIGHT day (rules-web item 8, opposite of the dark 9 Dec otp; precedent 6 Dec light reel); BLACKBG/BULK/DEMO = white page and paper panel by design; HUE 245 is the violet accent, 155 deg from 64-otp as the direction card plans; VARIET |
| VIBRANCY | PASS | draft size | coloured pixels (S>0.35, V>0.35) a median 1.8% of the frame (at least 1.4%; the dull 13 Nov grid 1.2%), least 0.4%, most 5.4% |
| SPREAD | PASS | draft size | the lower third of the safe zone (y 59%-82% of the height) is 1% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 12% at 0.0 s |
| DEMO | WARN | draft size | waived (owner chat 10 Dec: LIGHT day (rules-web item 8, opposite of the dark 9 Dec otp; precedent 6 Dec light reel); BLACKBG/BULK/DEMO = white page and paper panel by design; HUE 245 is the violet accent, 155 deg from 64-otp as the direction card plans; VARIET |
| HUE | PASS | draft size | demo main hue 355 deg (15% of its colour, 39 samples in the subject box the render recorded) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 40 deg from each) |
| FOCUS | WARN | draft size | no samples with a coloured demo and a subject box in 0.3-2.0 s |
| BLACKBG | WARN | draft size | waived (owner chat 10 Dec: LIGHT day (rules-web item 8, opposite of the dark 9 Dec otp; precedent 6 Dec light reel); BLACKBG/BULK/DEMO = white page and paper panel by design; HUE 245 is the violet accent, 155 deg from 64-otp as the direction card plans; VARIET |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) tech only |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 9 of 19 one-second frames look like frame 1 (47%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (owner chat 10 Dec: LIGHT day (rules-web item 8, opposite of the dark 9 Dec otp; precedent 6 Dec light reel); BLACKBG/BULK/DEMO = white page and paper panel by design; HUE 245 is  |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (40); 0 large numbers read in 10 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 90% of 0.1 s steps, 359 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | PASS | draft size | the frame outside the subtitle band changes 2.4% in 0.2 s at the median (at most 3.5%), 3.3% on average (at most 5%; the 15 Nov "too wiggly" form cut 7.0% / 8.3%); busy moments (over 10%): 7.4-7.7 s, 9.5-9.8 s, 11.3-11.4 s, 17.5-17.8 s |
| MUTE | PASS | draft size | the fix moves 27.4% of the frame in 0.2 s at its most (6.1-7.6 s; at least 2%); the broken "before" 5.3% (4.7-6.2 s) |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 581 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.43-0.77 s (7.1), 1.27 s (4.1), 8.60-8.63 s (5.7), 10.50 s (7.7), 14.03 s (5.6), 15.83-15.87 s (9.5), 17.40 s (4.4), 18.97 s (5.5); one-frame jumps over 5.0 (2.5x  |
| N7 | PASS | draft size | median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only) |
| N14 | PASS | draft size | median hit offset +33 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | WARN | draft size | 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 100 px 2.7x, 3.0s 100 px 2.7x, 6.0s 100 px 2.8x, 9.0s 100 px 2.7x, 12.0s 100 px 2.8x, 15.0s 100 px 2.7x, 18.0s 100 px 2.8x (owner 2 Dec, lab line 10 |

## LAB lines (report only)

- LAB keyword jump: largest word 136 px at 1080 wide, 3.2x the median word (42 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.12
- LAB ticks: 0.05 high-band ticks a second against 6.13 picture actions a second; 25 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +33 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.1 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 40 deg against 213 deg of the previous reel = 173 deg apart - inside the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +33 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 13 s, FRAMES (540x960, 30 fps) 137 s, SOUND + MUX 4 s, OUTPUT QA 24 s, LAB (report only) 22 s; total 206 s.
