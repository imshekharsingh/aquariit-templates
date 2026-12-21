DRAFT: PASS bdc233ea (showreel-86-jumptop, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 22.0 s, built in 1064 s; run 50747691712, draft #1 after critic D3 READY)

# Draft gate: showreel-86-jumptop

Draft #1 (run 50747691712, main 881d13f). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 19 s
FRAMES (1080x1920, 30 fps, crf 18): 957 s
SOUND + MUX: 12 s
CHECK COPY (540x960): 3 s
OUTPUT QA: 23 s
LAB (report only): 36 s

DRAFT CHECKS for showreel-86-jumptop (22.0 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 50 words in 20.6 s = 2.43 words/s overall; sentences: 0.0s 13w 3.69/s ok; 4.6s 2w 3.33/s ok; 5.8s 3w 2.83/s ok; 7.7s 12w 4.20/s ok; 12.0s 5w 3.79/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 20.6 s, 1.4 s before the video ends (22.0 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 2x, pop 1x, rewind 1x, snap 2x, swish 4x, thud 4x, | SOUND DETAIL: 10 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 13.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.1 %, H3 5.5 %, H4 0.48, H5 0.030, H6 0.13; H7 WARN 0.034 at 298 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 5.5% of the frame, p99 C 0.147, C over 0.15 on 0.1%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 12 px at 3.5 
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 4% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 44 samples: contrast p95-p5 171 (at least 64); saturation 0.43 and colourfulness 27 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 18 of 255 over 44 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 12 of 22 one-second frames look like frame 13 (55%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.108 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 94% of 0.1 s steps, 303 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.0% in 0.2 s at the median (at most 3.5%), 2.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 5.0% of the frame in 0.2 s at its most (15.9-17.4 s; at least 2%); the broken "before" 11.2% (3.2-4.7 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 657 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.67-0.80 s (17.5), 1.20 s (9.9), 1.47-1.53 s (20.9), 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 16 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; th
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.8x, 3.0s 70 px 1.8x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line #climb at 9.53 s (the path is invisible; only the slot shows); visible guide or path line #lpen at 14.40 s (the path is inv
WARN MOTION    [draft size] M1 #climb see-through 10.17-10.70 s; M1 #lpen see-through 14.90-15.20 s; M1 #card and #climb double exposure 10.17-10.63 s (one solid object at a time
WARN TEXT FIT  [draft size] F3 i "2" sinks 19 % of the line height below "4" beside it (from 0 s); F3 i "3" sinks 19 % of the line height below "5" beside it (from 0 s); F3 i "4"
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 19 distinct sound takes, 1-10 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.5 dB under the voice and -4.3 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 104 px at 1080 wide, 2.7x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.08
LAB ticks: 0.05 high-band ticks a second against 4.89 picture actions a second; 16 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -13 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -15.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +5.9 dB, mostly the voice)
LAB effects against voice: -2.4 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 226 deg against 231 deg of the previous reel = 5 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 16 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 19 s, FRAMES (1080x1920, 30 fps, crf 18) 957 s, SOUND + MUX 12 s, CHECK COPY (540x960) 3 s, OUTPUT QA 23 s, LAB (report only) 36 s; total 1064 s; app file 8.8 MB
```
