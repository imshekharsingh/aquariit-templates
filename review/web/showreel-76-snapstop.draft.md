DRAFT: PASS 11634ce4 (showreel-76-snapstop, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 18.6 s, built in 291 s)

# Draft gate: showreel-76-snapstop

Draft #7 in the app (run 49235324620, branch claude/76-final). Transcribed from the Draft workflow log (the report artifact cannot be downloaded in the session). Earlier app drafts: #1 27540dd9, #2 5e36262a, #3 36e312e7, #4 a0f239a1, #5 ce300c4d, #6 46cd62bc.

```
VOICE (Kokoro): 12 s
FRAMES (1080x1920, 30 fps, crf 18): 210 s
SOUND + MUX: 8 s
OUTPUT QA: 23 s
LAB (report only): 24 s
DRAFT CHECKS for showreel-76-snapstop (18.6 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 41 words in 15.5 s = 2.64 words/s overall; sentences: 0.0s 7w 3.50/s ok; 3.1s 10w 3.52/s ok; 7.0s 8w 3.70/s ok; 10.3s 9w 4.17/s ok; 13.7s 7w 3.80/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 15.5 s, 3.1 s before the video ends (18.6 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.6 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 2x, chime 2x, hit 3x, move 7x, pop 4x, rewind 1x, rustle 1x, snap 3x | SOUND DETAIL: 15 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 9% of the frame at 7.0 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.13 / 0.3 %, H3 19.4 %, H4 0.64, H5 0.023, H6 0.20; H7 WARN 0.092 at 340 deg / 0.022 at 320 deg (C 0.010+ each, 120+ deg apart; rep
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 19.4% of the frame, p99 C 0.133, C over 0.15 on 0.3%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 25 px at 0.0 
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 9% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 75% at 10.0 
PASS DEMO      [draft size] inside the config's qa.subject over 38 samples: contrast p95-p5 151 (at least 64); saturation 0.62 and colourfulness 43 reported only (HARMONY judges 
PASS HUE       [draft size] demo main hue 315 deg (28% of its colour, 38 samples in the config's qa.subject) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 
PASS FOCUS     [draft size] 1.8-2.3 s, 2 samples: 2 hues in the demo (at most 3), colourfulness subject 46 vs the rest 28 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 16 of 255 over 38 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 3 of 19 one-second frames look like frame 7 (16%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.129 (gold 0.098), background 0.078 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] 1 spoken numbers (5); 1 large numbers read in 9 frames, 1 places, 0 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 95% of 0.1 s steps, 208 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.4% in 0.2 s at the median (at most 3.5%), 4.1% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 13.2% of the frame in 0.2 s at its most (11.9-13.4 s; at least 2%); the broken "before" 8.6% (4.7-6.2 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 558 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.17-0.83 s (88.8), 1.57 s (5.9), 4.43-4.80 s (60.4), 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +4 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 168 px 2.6x, 3.0s 162 px 2.9x, 6.0s 66
WARN LOOKKIT   [draft size] text on a fractional pixel at rest: b "2" from 1.07 s; text on a fractional pixel at rest: b "1" from 1.60 s; text scaled at rest (x1.080): #bigl "ski
WARN MOTION    [draft size] M1 #fs fades out in place 1.60-1.73 s; M1 #page and #fs double exposure 1.67-1.70 s (one solid object at a time: the old one leaves or becomes the nex
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
PASS SOUND MOMENTS [draft size] 37 of 43 on-screen moments carry a sound (86%), 14 kit cues added; silent: nudge #rm 9.71 s, pop #bvp 15.73 s, pop #bvp 16.69 s, pop #bvp 17.01 s, pop
PASS SOUND VARIETY [draft size] 30 distinct sound takes, 5-13 kinds in any 5 s, tuned pitch range 9 semitones over 10 cues, score in 3 parts
LAB keyword jump: largest word 112 px at 1080 wide, 2.3x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.11
LAB ticks: 0.00 high-band ticks a second against 1.88 picture actions a second; 32 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HI
LAB sound timing: median hit offset +4 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +4.5 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 220 deg against 199 deg of the previous reel = 21 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
26 pass, 0 fail, 5 warn, 14 skipped; VOICE (Kokoro) 12 s, FRAMES (1080x1920, 30 fps, crf 18) 210 s, SOUND + MUX 8 s, CHECK COPY (540x960) 2 s, OUTPUT QA 23 s, LAB (report only) 24 s; total 291 s; app file 10.2 MB
DRAFT: PASS 11634ce4 (showreel-76-snapstop, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 18.6 s, built in 291 s)
VOICE     active 100 % of the time (estimate from the 150-1200 Hz band, no stem split)
```
