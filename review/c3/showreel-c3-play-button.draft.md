DRAFT: PASS 4f50f4aa (showreel-c3-play-button, 540x960 30 fps, real voice (Kokoro here), 17.4 s, built in 212 s)

# Draft gate: showreel-c3-play-button

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-06T12:55Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | PASS | draft size | 44 words in 15.9 s = 2.77 words/s overall; sentences: 0.0s 5w 4.90/s quick (short line, warning); 2.0s 3w 4.05/s quick (short line, warning); 3.5s 8w 3.51/s ok; 6.4s 9w 3.72/s ok; 9.7s 9w 4.25/s ok; 12.5s 5w 4.72/s quick (short line, warning); 14.2s 5w 2.94/s  |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 15.9 s, 1.5 s before the video ends (17.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): move 1x, rustle 7x, snap 2x, swish 11x / SOUND DETAIL: 14 element sounds (from 77 cues); DENSITY max 3 in 1 s, mean 0.81 a second (limit 4 in 1 s); median -16.8 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 5% of the frame at 10.0 s, over 25% for 0.5 s+: never; cover 0.0 s 2%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 0%; left/right/top/bottom 0.0-19.0 s declared (look v2: full-bleed paper desk by design ( |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) cover 0.0 s: subject vs its surroundings 0.57 (at least 0.2; the fogged Taj 0.03); washed-out frames (black point over 0.3) 0 of 35 (0%, at most 20%) |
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
| VARIETY | PASS | draft size | 7 of 17 one-second frames look like frame 3 (41%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) waived (builder, 6 Dec 2026: Turns Out look v2 is a light paper desk by rule, rules-c3 L2 C1; LOOK and GRADE compare brightness with the dark gold reel grey-text, so a paper ground fails |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | 1 spoken numbers (3); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 88% of 0.1 s steps, 257 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) tech only |
| FILL | PASS | draft size | the picture fills a median 87% of the zone over the captions (extent across x extent down); samples under 80%: 0% (at most 25%; the centred framed 15 Nov Mona Lisa cut 80%): none |
| ELEMENTS | PASS | draft size | 14 new elements land (8.0 per 10 s), 0 picture changes; longest stretch with nothing new 1.9 s at 13.1-15.0 s (at most 3.0 s); pictures per 10 s: at least 1 (from 0.0 s; not required: one design changed in place, engine design) |
| REUSE | SKIP | n/a for this reel | not an Echoes config |
| COVER | SKIP | n/a for this reel | not an Echoes reel with a cover moment |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | 521 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: none; one-frame jumps over 5.0 (2.5x the motion around them): 1.03-1.17 s (11.5), 4.13-4.23 s (23.9) (tap-to-pay test render 2: panel vanish 7.5, token scramble 12. |
| N7 | PASS | draft size | median move 0.35 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | PASS | draft size | median hit offset +12 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | PASS | draft size | 100 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 78 px at 1080 wide, 1.5x the median word (48 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.24
- LAB ticks: 0.06 high-band ticks a second against 4.66 picture actions a second; 31 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +12 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +5.5 dB over the median level - inside the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -14 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: 38 deg against 47 deg of the previous reel = 9 deg apart - UNDER the rule (40+ deg) (one ground is nearly neutral, so hue says little: judge by the palettes); palette sameness is in lab-full.txt
- OWNERCHECK N7 PASS: median move 0.35 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 PASS: median hit offset +12 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.06 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 14 s, FRAMES (540x960, 30 fps) 152 s, SOUND + MUX 3 s, OUTPUT QA 25 s, LAB (report only) 14 s; total 212 s.
