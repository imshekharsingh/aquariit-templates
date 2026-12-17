DRAFT: PASS 94ebe52e (showreel-79-aspect, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.5 s, built in 1744 s)

# Draft gate: showreel-79-aspect

Draft #9 (app draft #6; run 50014892812, branch claude/web-79-critic6). Client Good in the app 17 Dec 15:32 IST. Transcribed from the Draft workflow log (the report artifact cannot be downloaded in this container).

```
VOICE (Kokoro): 21 s
FRAMES (1080x1920, 30 fps, crf 18): 1564 s
SOUND + MUX: 15 s
CHECK COPY (540x960): 4 s
OUTPUT QA: 75 s
LAB (report only): 49 s
DRAFT CHECKS for showreel-79-aspect (24.5 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 57 words in 21.9 s = 2.61 words/s overall; sentences: 0.0s 10w 3.68/s ok; 4.0s 10w 3.65/s ok; 7.9s 9w 3.46/s ok; 11.6s 10w 3.11/s ok; 15.9s 11w 3.37/s
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.9 s, 2.6 s before the video ends (24.5 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.6 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 3x, chime 2x, click 3x, hit 3x, pop 3x, rewind 2x, snap 2x, swish 2x | SOUND DETAIL: 14 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 1.0 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.2 %, H3 26.5 %, H4 0.80, H5 0.013, H6 0.38; H7 ok 0.064 at 78 deg / 0.017 at 281 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 26.5% of the frame, p99 C 0.141, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 42 px at 14.0
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 62% at 7.5 s
PASS DEMO      [draft size] inside the config's qa.subject over 49 samples: contrast p95-p5 194 (at least 64); saturation 0.42 and colourfulness 61 reported only (HARMONY judges 
PASS HUE       [draft size] demo main hue 35 deg (19% of its colour, 49 samples in the config's qa.subject) vs the last 3 web reels 78-hyphens 215, 77-cvis 215, 76-snapstop 325 (
PASS FOCUS     [draft size] 0.3-2.9 s, 6 samples: 2 hues in the demo (at most 3), colourfulness subject 64 vs the rest 11 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 19 of 255 over 49 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 3 of 25 one-second frames look like frame 8 (12%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.213 (gold 0.098), background 0.099 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] 2 spoken numbers (4, 3); 4 large numbers read in 26 frames, 1 places, 0 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 99% of 0.1 s steps, 320 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 2.3% in 0.2 s at the median (at most 3.5%), 4.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 30.9% of the frame in 0.2 s at its most (18.7-20.2 s; at least 2%); the broken "before" 33.7% (2.3-3.8 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 735 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 0.37-0.53 s (39.3), 1.20 s (6.1), 2.27-2.47 s (37.4), 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.53 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 66 px 1.1x, 3.0s 68 px 1.2x, 6.0s 71 p
WARN LOOKKIT   [draft size] visible guide or path line path at 0.07 s (the path is invisible; only the slot shows); visible guide or path line #ghost at 5.60 s (the path is invis
WARN MOTION    [draft size] M2 #pool 0.30-0.63 s is outside the frame for 9 samples; M2 #pool 3.03-3.60 s is outside the frame for 16 samples; M2 #pool 5.07-6.27 s is outside the
WARN TEXT FIT  [draft size] F4 em.pr "aspect-ratio" is 2 px from the edge of span (from 12.5 s); F4 span ":" is 2 px from the edge of span (from 12.5 s); F4 #c3v "4 / 3" is 2 px 
PASS SOUND MOMENTS [draft size] 1 of 1 on-screen moments carry a sound (100%), 1 kit cues added
WARN SOUND VARIETY [draft size] 22 distinct sound takes, 3-9 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -9.2 dB under the voice and -3.4 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 126 px at 1080 wide, 2.0x the median word (63 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.3 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.06
LAB ticks: 0.08 high-band ticks a second against 2.94 picture actions a second; 30 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -23 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +5.6 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 240 deg against 226 deg of the previous reel = 14 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.53 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -23 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
24 pass, 0 fail, 8 warn, 14 skipped; VOICE (Kokoro) 21 s, FRAMES (1080x1920, 30 fps, crf 18) 1564 s, SOUND + MUX 15 s, CHECK COPY (540x960) 4 s, OUTPUT QA 75 s, LAB (report only) 49 s; total 1744 s; app file 17.3 MB
```
