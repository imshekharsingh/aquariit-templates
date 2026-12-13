DRAFT: PASS 5d21c77d (showreel-74-download, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 18.5 s, built in 273 s)

# Draft gate: showreel-74-download

Draft #8 in the app (run 49084078607, branch claude/74-calm-v4-2). Transcribed from the Draft workflow log (the report artifact cannot be downloaded in the session).

```
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 43 words in 16.5 s = 2.60 words/s overall; sentences: 0.0s 7w 2.99/s ok; 3.5s 12w 4.08/s ok; 7.5s 7w 4.07/s ok; 10.4s 10w 3.21/s ok; 14.7s 7w 3.80/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 16.5 s, 2.0 s before the video ends (18.5 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 4x, hit 4x, move 5x, pop 4x, swish 1x, tick 2x | SOUND DETAIL: 10 element sounds (from 15 cues); D
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 9% of the frame at 14.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.5 %, H3 24.1 %, H4 0.66, H5 0.029, H6 0.35; H7 WARN 0.093 at 277 deg / 0.029 at 286 deg (C 0.010+ each, 120+ deg apart; rep
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 24.1% of the frame, p99 C 0.139, C over 0.15 on 0.5%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 383 px at 4.5
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 4% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 12% at 1.5 s
PASS DEMO      [draft size] inside the config's qa.subject over 37 samples: contrast p95-p5 154 (at least 64); saturation 0.36 and colourfulness 51 reported only (HARMONY judges 
PASS HUE       [draft size] demo main hue 265 deg (23% of its colour, 37 samples in the config's qa.subject) vs the last 3 web reels 64-otp 95, 63-tel 224, 62-clamp 42 (at least 
PASS FOCUS     [draft size] 0.3-2.3 s, 5 samples: 1 hues in the demo (at most 3), colourfulness subject 52 vs the rest 49 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 22 of 255 over 37 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] 1 elements arrive fast; none arrives with 80%+ of its change in 2 frames (the quickest: 63% complete after 2 frames)
PASS VARIETY   [draft size] 2 of 19 one-second frames look like frame 12 (11%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.146 (gold 0.098), background 0.069 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 98% of 0.1 s steps, 177 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.9% in 0.2 s at the median (at most 3.5%), 5.0% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 7.7% of the frame in 0.2 s at its most (11.0-12.5 s; at least 2%); the broken "before" 6.2% (5.3-6.8 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 555 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.30 s (4.9), 0.53 s (7.9), 1.23-1.37 s (19.5), 3.40 s
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 101 px 1.4x, 3.0s 66 px 1.0x, 6.0s 66 
WARN LOOKKIT   [draft size] part tok2 flies over the text "THE LINK" at 8.33 s (route the path around text, or lift the text out of the way); part tok2 flies over the text "<a hr
WARN MOTION    [draft size] M1 #btn and #vpg double exposure 1.27-1.30 s (one solid object at a time: the old one leaves or becomes the next) (motion grammar, Ref 42 L9-L14; repo
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
LAB keyword jump: largest word 78 px at 1080 wide, 1.4x the median word (44 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.3 s - inside the rule (1.5 s); references about 2.3 s; still share 0.04
LAB ticks: 0.00 high-band ticks a second against 2.76 picture actions a second; 30 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +17 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +5.0 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: +0.2 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -10 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 250 deg against 330 deg of the previous reel = 80 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.47 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +17 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.00 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
24 pass, 0 fail, 5 warn, 14 skipped; VOICE (Kokoro) 12 s, FRAMES (1080x1920, 30 fps, crf 18) 199 s, SOUND + MUX 9 s, CHECK COPY (540x960) 2 s, OUTPUT QA 15 s, LAB (report only) 25 s; total 273 s; app file 14.0 MB
```
