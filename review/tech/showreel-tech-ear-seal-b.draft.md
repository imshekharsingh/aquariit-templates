DRAFT: FAIL 6e1ad9a9 PACE 6.5s 2 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "You lose quiet, and you lose bass." 4.67 words/s at 6.5 s;

# Draft gate: showreel-tech-ear-seal-b

The whole reel at 540x960 and 30 fps with real voice (Kokoro here), then every Output QA check that is valid at that size (scripts/draft.mjs; "final only" checks wait for the render). 2026-12-07T21:23Z.

| Check | Result | Valid at | Detail |
|---|---|---|---|
| LICENCE | WARN | draft size | no real media in the config (tech and Turns Out are built on real media from 14 Nov 2026) |
| PACE | FAIL | draft size | 2 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "You lose quiet, and you lose bass." 4.67 words/s at 6.5 s; pause too long: 1.74 s (at most 1.2 s, one payoff pause up to 1.6 s) / 35 words in 14.0 s = 2.49 wo |
| STRAY | PASS | draft size | nothing heard after the last scripted word |
| ENDING | PASS | draft size | the last word ends at 14.6 s, 2.7 s before the video ends (17.3 s) |
| LOUD | PASS | draft size | -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1) |
| SOUND | PASS | draft size | SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 1x, hit 2x, move 1x, pop 1x, snap 1x, swish 3x, thud 3x, tick 6x / SOUND DETAIL: 16 element sounds (from 20 cues); DENSITY max 3 in 1 s, mean 0.99 a second (limit 4 in 1 s); median -16.7 dB vs voice: ok |
| COLOUR | SKIP | final only | (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 0% of the frame at 7.0 s, over 25% for 0.5 s+: never; cover 0.4 s 0%; hard background colour cuts: none |
| EDGES | PASS | draft size (OCR on 540 px frames) | big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: none (worst side share 2%) |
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
| VARIETY | PASS | draft size | 7 of 17 one-second frames look like frame 4 (41%; at most 60%, same shot = SSIM 0.65+): the shot changes |
| LOOK | SKIP | final only | (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-tech-ai-memory: bright 0.249 (gold 0.154), background 0.135 (0.076), dark 14% (51%), grey 10% (11%), contrast 0.255 (0.172); washed-out frames 0 of 35 (none s): brightne |
| NUMBERS | PASS | draft size (OCR on 540 px frames) | no number in the voice |
| SYNC | SKIP | n/a for this reel | no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label) |
| DEAD | PASS | draft size | stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 222 sound onsets) |
| SHEEN | SKIP | final only | (final only: tech only, judged on the render) straight bright bands sweeping the hero zone: 0 (at none; best line score 0.59, a sweep over 0.7 for 3+ steps; the 15 Nov glass sheen: 15 sweeps) |
| FILL | SKIP | n/a for this reel | Turns Out only |
| ELEMENTS | SKIP | n/a for this reel | Turns Out only |
| REUSE | SKIP | n/a for this reel | Turns Out only |
| COVER | SKIP | n/a for this reel | Turns Out only |
| CALM | SKIP | n/a for this reel | web only |
| MUTE | SKIP | n/a for this reel | no "qa": {"mute": {before, after}} in the config |
| SPLIT | SKIP | n/a for this reel | no [data-pane] before / after panes recorded |
| FLICKER | WARN | draft size | waived (owner chat 6 Dec: FLICKER 13.4-14.3 s, the panel shrink and the word lift are connected moves; the reviewer checks them at 60 fps): 519 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 8.67 s (8.2), 12.40-12.4 |
| N7 | WARN | draft size | median move 0.55 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov) |
| N14 | WARN | draft size | hits +7.3 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec) |
| N5 | PASS | draft size | 32 % of actions have a hit, 0.29 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3) |
| N4 | PASS | draft size | 83 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more) (owner 2 Dec, lab line 10 a; read from the scene DOM) |

## LAB lines (report only)

- LAB keyword jump: largest word 310 px at 1080 wide, 7.0x the median word (62 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.14
- LAB ticks: 0.29 high-band ticks a second against 3.41 picture actions a second; 32 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -17 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +7.3 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -14 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 220 deg, saturation 16 %))
- OWNERCHECK N7 WARN: median move 0.55 s (rule 0.3-0.4 s with a crisp ease; limit 0.45 s; owner 28 Nov)
- OWNERCHECK N14 WARN: hits +7.3 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 32 % of actions have a hit, 0.29 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

Timing: VOICE (Kokoro) 12 s, FRAMES (540x960, 30 fps) 128 s, SOUND + MUX 4 s, OUTPUT QA 9 s, LAB (report only) 17 s; total 176 s.
