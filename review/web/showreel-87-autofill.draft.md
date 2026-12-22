DRAFT: PASS a51a9d98 (showreel-87-autofill, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 19.1 s, built in 436 s); run 50998209660, draft #3 (rework 22 Dec, after BAR HOLDS acts Y + critic READY local7, chip and bar polish)

# Draft gate: showreel-87-autofill

Draft #3 (run 50998209660, main 0bec19c). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 13 s
FRAMES (1080x1920, 30 fps, crf 18): 341 s
SOUND + MUX: 7 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 34 s
LAB (report only): 28 s

DRAFT CHECKS for showreel-87-autofill (19.1 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 44 words in 16.9 s = 2.60 words/s overall; sentences: 0.0s 8w 3.70/s ok; 3.6s 13w 3.55/s ok; 8.2s 10w 2.24/s ok; 13.4s 7w 4.43/s ok; 15.4s 6w 4.00/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 16.9 s, 2.1 s before the video ends (19.1 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 1x, pop 4x, snap 1x, spark 3x, swish 4x, thud 2x,  | SOUND DETAIL: 19 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 6.0 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.4 %, H3 2.2 %, H4 0.39, H5 0.028, H6 0.06; H7 WARN 0.012 at 26 deg / 0.030 at 266 deg (C 0.010+ each, 120+ deg apart; repor
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.2% of the frame, p99 C 0.139, C over 0.15 on 0.4%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 8% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 62% at 8.0 s
PASS DEMO      [draft size] inside the subject box the render recorded over 39 samples: contrast p95-p5 95 (at least 64); saturation 0.48 and colourfulness 30 reported only (HARM
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 20 of 255 over 39 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 19 one-second frames look like frame 4 (32%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.105 (gold 0.098), background 0.071 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] 1 spoken numbers (1); 0 large numbers read in 13 frames, 0 places, 0 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 309 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.8% in 0.2 s at the median (at most 3.5%), 3.3% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 36.8% of the frame in 0.2 s at its most (13.9-15.4 s; at least 2%); the broken "before" 8.3% (5.5-7.0 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 569 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 1.20-1.30 s (14.9), 5.43-5.57 s (38.2), 7.03-7.13 s (1
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +8 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 2.1x, 3.0s 66 px 1.5x, 6.0s 66 p
WARN LOOKKIT   [draft size] visible guide or path line #g1 "name="f1"" at 6.40 s (the path is invisible; only the slot shows); visible guide or path line #g2 "name="f2"" at 6.53 
WARN MOTION    [draft size] M1 #code and #saved double exposure 7.53-7.57 s (one solid object at a time: the old one leaves or becomes the next); M2 #kw 12.23-12.63 s is outside 
WARN TEXT FIT  [draft size] F3 #gh "Asha Rao, 14 Rose " floats 57 % of the line height above "Saved on this " beside it (from 4.25 s); F4 #g1 "name="f1"" is 0 px from the edge of
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 20 distinct sound takes, 3-9 kinds in any 5 s, tuned pitch range 0 semitones over 2 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -11.1 dB under the voice and -5.6 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 164 px at 1080 wide, 4.4x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.05
LAB ticks: 0.05 high-band ticks a second against 3.32 picture actions a second; 31 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +8 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -13.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +7.0 dB, mostly the voice)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 231 deg against 231 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +8 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 13 s, FRAMES (1080x1920, 30 fps, crf 18) 341 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 34 s, LAB (report only) 28 s; total 436 s; app file 5.9 MB
```
