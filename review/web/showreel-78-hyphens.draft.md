DRAFT: PASS 13ad19a8 (showreel-78-hyphens, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 22.0 s, built in 1301 s)

# Draft gate: showreel-78-hyphens

Draft #8 in the app (run 49802101116, branch claude/78-final-dark). Transcribed from the Draft workflow log (the report artifact cannot be downloaded in this container).

```
DRAFT CHECKS for showreel-78-hyphens (22.0 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 52 words in 19.8 s = 2.63 words/s overall; sentences: 0.0s 10w 3.65/s ok; 3.8s 9w 3.33/s ok; 7.6s 9w 3.78/s ok; 11.0s 8w 3.67/s ok; 14.7s 9w 3.75/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 19.8 s, 2.2 s before the video ends (22.0 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 3x, chime 2x, click 3x, hit 3x, pop 4x, rewind 1x, snap 1x, spark 3x | SOUND DETAIL: 17 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 7% of the frame at 10.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.2 %, H3 13.8 %, H4 0.61, H5 0.027, H6 0.38; H7 WARN 0.021 at 242 deg / 0.028 at 266 deg (C 0.010+ each, 120+ deg apart; rep
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 13.8% of the frame, p99 C 0.142, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 5 px at 13.5 
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 1% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 12% at 19.0 
PASS DEMO      [draft size] inside the config's qa.subject over 44 samples: contrast p95-p5 174 (at least 64); saturation 0.43 and colourfulness 56 reported only (HARMONY judges 
PASS HUE       [draft size] demo main hue 215 deg (20% of its colour, 44 samples in the config's qa.subject) vs the last 3 web reels 76-snapstop 325, 74-download 265, 64-otp 95 (
PASS FOCUS     [draft size] 0.3-2.9 s, 6 samples: 2 hues in the demo (at most 3), colourfulness subject 60 vs the rest 29 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 32 of 255 over 44 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 4 of 22 one-second frames look like frame 4 (18%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.199 (gold 0.098), background 0.088 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 316 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.4% in 0.2 s at the median (at most 3.5%), 4.0% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 3.8% of the frame in 0.2 s at its most (16.5-18.0 s; at least 2%); the broken "before" 19.1% (6.1-7.6 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 660 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.63 s (5.8), 1.23-1.40 s (5.7), 2.00 s (6.4), 2.30-2.
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.52 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 1.4x, 3.0s 66 px 1.5x, 6.0s 66 p
WARN LOOKKIT   [draft size] visible guide or path line path at 0.07 s (the path is invisible; only the slot shows); text under a blur at rest: #w0 "This" from 2.53 s; text under 
WARN MOTION    [draft size] M1 #card and #tagt double exposure 11.07-11.10 s (one solid object at a time: the old one leaves or becomes the next); M1 #paraA and #tagt double expo
WARN TEXT FIT  [draft size] F3 #wa "extra" sinks 107 % of the line height below "steep" beside it (from 5.5 s); F3 #wb "ordinarily" sinks 107 % of the line height below "steep" b
PASS SOUND MOMENTS [draft size] 1 of 1 on-screen moments carry a sound (100%), 1 kit cues added
PASS SOUND VARIETY [draft size] 23 distinct sound takes, 4-11 kinds in any 5 s, tuned pitch range 14 semitones over 8 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.6 dB under the voice and -4.7 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 102 px at 1080 wide, 2.0x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.5 s - inside the rule (1.5 s); references about 2.3 s; still share 0.10
LAB ticks: 0.14 high-band ticks a second against 3.18 picture actions a second; 31 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +0 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +6.3 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: -0.4 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 237 deg against 220 deg of the previous reel = 17 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.52 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
25 pass, 0 fail, 7 warn, 14 skipped; VOICE (Kokoro) 20 s, FRAMES (1080x1920, 30 fps, crf 18) 1178 s, SOUND + MUX 14 s, CHECK COPY (540x960) 3 s, OUTPUT QA 23 s, LAB (report only) 43 s; total 1301 s; app file 14.5 MB
DRAFT: PASS 13ad19a8 (showreel-78-hyphens, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 22.0 s, built in 1301 s)
```
