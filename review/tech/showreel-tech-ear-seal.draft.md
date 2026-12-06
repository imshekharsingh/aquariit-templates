DRAFT: FAIL 8a833544 PACE 2.4s 1 sentence(s) over 4.5 words/s (full) or not heard: "It may just be the ear tip." 6.25 words/s at 2.4 s | 34 words in 14.1 s = 2.41 words/s overall; sentences:  (+1 more)

# Draft gate: showreel-tech-ear-seal

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-06T12:56Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | FAIL | draft size | 1 sentence(s) over 4.5 words/s (full) or not heard: "It may just be the ear tip." 6.25 words/s at 2.4 s / 34 words in 14.1 s = 2.41 words/s overall; sentences: 0.0s 3w 1.52/s ok; 2.4s 7w 6.25/s FAST; 4.5s 9w 3.60/s ok; 8.2s 8w 2.68/s ok; 12.3s 7w 3.85/s ok |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 14.1 s, 3.3 s before the video ends (17.4 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, move 1x, pop 2x, snap 1x, swish 3x, tick 7x / SOUND DETAIL: 11 element sounds (from 15 cues); DENSITY max 3 in 1 s, mean 0.65 a second (limit 4 in 1 s); median -16.7 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 9.5 s, over 25% for 0.5 s+: never; cover 0.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 5%) |
| GRADE | SKIP | final only | (final only: the colour grade is measured on the render's colours) Turns Out only |
| BULK | SKIP | n/a for this reel | web only |
| VIBRANCY | SKIP | n/a for this reel | web only |
| SPREAD | SKIP | n/a for this reel | web only |
| DEMO | SKIP | n/a for this reel | web only |
| HUE | SKIP | n/a for this reel | web only |
| FOCUS | SKIP | n/a for this reel | web only |
| BLACKBG | SKIP | n/a for this reel | web only |
| GUESS | SKIP | n/a for this reel | not a guess reel |
| GLOW | SKIP | final only | (final only: 3D look only, judged on the render) 3D look only |
| HERO | SKIP | final only | (final only: tech only, judged on the render) a 2.5D map built as a seekable scene (27 Nov 2026): the subject is the whole map, not one object that opens up (rules-tech.md K2 is the object-topic rule); FLOW, DEAD, VARIETY and FLICKER judge its motion |
| POP | PASS | draft size | no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames |
| VARIETY | PASS | draft size | 9 of 17 one-second frames look like frame 2 (53%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.219 (gold 0.154), background 0.117 (0.076), dark 24% (51%), grey 7% (11%), contrast 0.245 (0.172); washed-out frames 0 of 35 (none s): dark back |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 92% of 0.1 s steps, 188 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 0 (at none; best line score 0.63, a sweep over 0.7 for 3+ steps; the 15 Nov glass sheen: 15 sweeps) |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | FAIL | draft size | 521 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 7.67-7.87 s (31.9), 11.83-11.97 s (18.9); one-frame jumps over 5.0 (2.5x the motion around them): 7.63-7.70 s (152.0), 11.87-12.03 s (104.5) (tap-to-pay test render |
| N7 | PASS | draft size | median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | WARN | draft size | hits +6.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | WARN | draft size | 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | PASS | draft size | 100 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 116 px at 1080 wide, 2.2x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.17
- LAB ticks: 0.00 high-band ticks a second against 1.38 picture actions a second; 30 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -30 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +6.7 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 216 deg, saturation 14 %))
- OWNERCHECK N7 PASS: median move 0.33 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 WARN: hits +6.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (540x960, 30 fps) 84 s, SOUND + MUX 3 s, OUTPUT QA 9 s, LAB (report only) 13 s; total 126 s.
