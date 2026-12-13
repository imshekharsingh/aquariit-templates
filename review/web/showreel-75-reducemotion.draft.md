DRAFT: PASS 5d1d2278 (showreel-75-reducemotion, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 18.3 s, built in 424 s)

# Draft gate: showreel-75-reducemotion

Draft #5 in the app (run 49106974550, branch claude/75-bulk-fix). Transcribed from the Draft workflow log (the report artifact cannot be downloaded in the session). Earlier: #1 71ad329f, #2 15ead376, #3 88a700dd, #4 f922ac3a (run 49096975382; render #1 49103196679 failed BULK).

```
VOICE (Kokoro): 19 s
FRAMES (1080x1920, 30 fps, crf 18): 321 s
SOUND + MUX: 10 s
OUTPUT QA: 21 s
LAB (report only): 33 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 39 words in 15.8 s = 2.47 words/s overall; sentences: 0.0s 6w 2.61/s ok; 3.2s 11w 3.48/s ok; 7.4s 7w 2.78/s ok; 10.8s 8w 4.04/s ok; 14.1s 7w 4.07/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 15.8 s, 2.5 s before the video ends (18.3 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.4 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 3x, hit 3x, move 5x, pop 5x | SOUND DETAIL: 8 element sounds (from 9 cues); DENSITY max 2 in 1 s, 
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 14.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.2 %, H3 13.9 %, H4 0.60, H5 0.024, H6 0.44; H7 WARN 0.075 at 316 deg / 0.023 at 228 deg (C 0.010+ each, 120+ deg apart; rep
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 13.9% of the frame, p99 C 0.138, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 116 px at 14.
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 9% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 37 samples: contrast p95-p5 147 (at least 64); saturation 0.48 and colourfulness 44 reported only (HARMONY judges 
PASS HUE       [draft size] demo main hue 275 deg (13% of its colour, 37 samples in the config's qa.subject) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 
PASS FOCUS     [draft size] 0.3-2.3 s, 5 samples: 2 hues in the demo (at most 3), colourfulness subject 52 vs the rest 25 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 20 of 255 over 37 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 2 of 18 one-second frames look like frame 3 (11%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.158 (gold 0.098), background 0.077 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 202 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 3.3% in 0.2 s at the median (at most 3.5%), 4.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 5.4% of the frame in 0.2 s at its most (12.1-13.6 s; at least 2%); the broken "before" 25.9% (5.9-7.4 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 549 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 5.80 s (7.6), 7.87-8.27 s (9.0), 10.70 s (12.2), 11.63
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -43 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 17 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; th
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 72 px 1.0x, 3.0s 66 px 1.4x, 6.0s 66 p
WARN LOOKKIT   [draft size] part tok2 flies over the text "THE CSS" at 8.67 s (route the path around text, or lift the text out of the way); part tok2 flies over the text "@media
WARN MOTION    [draft size] M1 #page and #c2 double exposure 6.83-6.87 s (one solid object at a time: the old one leaves or becomes the next); M1 #page and #c3 double exposure 6.
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
LAB keyword jump: largest word 104 px at 1080 wide, 2.6x the median word (40 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.6 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.02
LAB ticks: 0.00 high-band ticks a second against 3.55 picture actions a second; 17 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HI
LAB sound timing: median hit offset -43 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +5.1 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -10 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 199 deg against 245 deg of the previous reel = 46 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
24 pass, 0 fail, 5 warn, 14 skipped; VOICE (Kokoro) 19 s, FRAMES (1080x1920, 30 fps, crf 18) 321 s, SOUND + MUX 10 s, CHECK COPY (540x960) 3 s, OUTPUT QA 21 s, LAB (report only) 33 s; total 424 s; app file 10.5 MB
VOICE     active 100 % of the time (estimate from the 150-1200 Hz band, no stem split)
```
