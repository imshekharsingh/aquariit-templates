DRAFT: PASS 4da3a149 (showreel-88-pinchzoom, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 20.5 s, built in 314 s; run 51045235539, draft #2 after BAR: HOLDS acts Y)

# Draft gate: showreel-88-pinchzoom

Draft #2 (run 51045235539, branch claude/project-thread-dahe98). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session). Draft #1 run 51041358627 failed only DEAD 18.9-20.5 s (settled keep frame), fixed.

```
VOICE (Kokoro): 15 s
FRAMES (1080x1920, 30 fps, crf 18): 239 s
SOUND + MUX: 7 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 15 s
LAB (report only): 26 s
DRAFT CHECKS for showreel-88-pinchzoom (20.5 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 50 words in 19.3 s = 2.59 words/s overall; sentences: 0.0s 10w 3.97/s ok; 3.4s 7w 3.40/s ok; 6.5s 8w 4.26/s ok; 9.0s 9w 2.71/s ok; 12.9s 10w 3.82/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 19.3 s, 1.3 s before the video ends (20.5 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 1x, pop 2x, snap 2x, swish 5x, thud 5x, tick 5x, w | SOUND DETAIL: 9 element sou
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 11.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.14 / 0.4 %, H3 3.2 %, H4 0.70, H5 0.030, H6 0.67; H7 ok 0.036 at 81 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; report 
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 3.2% of the frame, p99 C 0.135, C over 0.15 on 0.4%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 5% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 41 samples: contrast p95-p5 180 (at least 64); saturation 0.27 and colourfulness 33 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 16 of 255 over 41 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 5 of 20 one-second frames look like frame 3 (25%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.186 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 83% of 0.1 s steps, 266 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.4% in 0.2 s at the median (at most 3.5%), 2.1% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 9.1% of the frame in 0.2 s at its most (14.2-15.7 s; at least 2%); the broken "before" 5.3% (5.1-6.6 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 614 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 5.00-5.17 s (6.2), 8.13-8.17 s (34.0), 8.37 s (4.5), 1
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.32 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +39 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.1x, 3.0s 70 px 1.1x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line #trace at 6.93 s (the path is invisible; only the slot shows); visible guide or path line #th1 at 9.93 s (the path is invis
WARN MOTION    [draft size] M1 #card and #trace double exposure 8.47-8.67 s (one solid object at a time: the old one leaves or becomes the next); M1 #card and #th1 double exposur
WARN TEXT FIT  [draft size] F4 i.pt-tok "width=device-width" is 2 px from the edge of i.pt-tok (from 14.5 s) (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 19 distinct sound takes, 2-8 kinds in any 5 s, tuned pitch range 0 semitones over 1 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.6 dB under the voice and -6.5 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 92 px at 1080 wide, 4.2x the median word (24 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.1 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.25
LAB ticks: 0.05 high-band ticks a second against 2.29 picture actions a second; 29 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HI
LAB sound timing: median hit offset +39 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -11.5 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.1 dB, mostly the voice)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 229 deg against 228 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.32 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +39 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 15 s, FRAMES (1080x1920, 30 fps, crf 18) 239 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 15 s, LAB (report only) 26 s; total 314 s; app file 9.4 MB
DRAFT: PASS 4da3a149 (showreel-88-pinchzoom, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 20.5 s, built in 314 s)
VOICE PACK showreel-88-pinchzoom 30d39d6b6c29: narration.flac, words.json, heard.json, source.txt (node scripts/voice-pack.mjs from-log <this run id>)
VOICE     active 100 % of the time (estimate from the 150-1200 Hz band, no stem split)
```
