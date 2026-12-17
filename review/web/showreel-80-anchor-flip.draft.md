DRAFT: PASS 900e70d5 (showreel-80-anchor-flip, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.0 s, built in 950 s)

# Draft gate: showreel-80-anchor-flip

Draft #4 (app draft #4; run 50063233598, branch claude/web-80-fix4). Client Good in the app 17 Dec (confirmed in chat 22:18 IST). Transcribed from the Draft workflow log (the report artifact cannot be downloaded in this container).

```
VOICE (Kokoro): 14 s
FRAMES (1080x1920, 30 fps, crf 18): 858 s
SOUND + MUX: 11 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 24 s
LAB (report only): 31 s

DRAFT CHECKS for showreel-80-anchor-flip (24.0 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 56 words in 22.0 s = 2.54 words/s overall; sentences: 0.0s 12w 3.82/s ok; 4.2s 10w 3.73/s ok; 8.2s 11w 2.53/s ok; 13.4s 11w 3.02/s ok; 18.2s 5w 3.33/s
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.0 s, 2.0 s before the video ends (24.0 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.8 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): blip 6x, chime 4x, hit 3x, pop 2x, rewind 2x, snap 2x, spark 1x, swish 2x | SOUND DETAIL: 17 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 22.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.13 / 0.4 %, H3 14.3 %, H4 0.69, H5 0.014, H6 0.39; H7 WARN 0.048 at 1 deg / 0.004 at 35 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 14.3% of the frame, p99 C 0.132, C over 0.15 on 0.4%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 8.5 s
PASS DEMO      [draft size] inside the config's qa.subject over 48 samples: contrast p95-p5 182 (at least 64); saturation 0.33 and colourfulness 57 reported only (HARMONY judges 
WARN HUE       [draft size] waived (owner chat 17 Dec 15:20 IST: client picked colour set B onyx-amber on look board 3; HUE is only 5 deg from 79-aspect, which is held and not po
PASS FOCUS     [draft size] 0.3-2.9 s, 6 samples: 3 hues in the demo (at most 3), colourfulness subject 49 vs the rest 45 (the subject must be higher)
PASS BLACKBG   [draft size] background outside the subject: median brightness 16 of 255 over 48 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 24 one-second frames look like frame 6 (25%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.146 (gold 0.098), background 0.064 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] 1 spoken numbers (3); 0 large numbers read in 8 frames, 0 places, 0 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 93% of 0.1 s steps, 328 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.7% in 0.2 s at the median (at most 3.5%), 2.4% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 14.0% of the frame in 0.2 s at its most (6.6-8.1 s; at least 2%); the broken "before" 4.4% (2.7-4.2 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 720 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.40-3.43 s (24.4), 4.37-4.43 s (9.2), 8.77-8.83 s (43
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 1.2x, 3.0s 76 px 1.2x, 6.0s 76 p
WARN LOOKKIT   [draft size] visible guide or path line #ghost at 2.13 s (the path is invisible; only the slot shows); visible guide or path line circle at 18.87 s (the path is in
WARN MOTION    [draft size] M3 #menu lands at 14.20 s with no reward; M7 a lonely hold 0.5-3.5 s (at most one thing acts, or the cast changes under 1.2 % of the frame: let 2-3 su
WARN TEXT FIT  [draft size] F3 #arrow "→ always right" sinks 23 % of the line height below "Trips" beside it (from 5.25 s); F3 #tag1 "--dots" sinks 44 % of the line height below 
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
PASS SOUND VARIETY [draft size] 23 distinct sound takes, 4-8 kinds in any 5 s, tuned pitch range 8 semitones over 6 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.4 dB under the voice and -4.8 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 84 px at 1080 wide, 1.6x the median word (54 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.18
LAB ticks: 0.08 high-band ticks a second against 2.92 picture actions a second; 23 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +0 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +4.8 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 30 deg against 240 deg of the previous reel = 150 deg apart - inside the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.42 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +0 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
23 pass, 0 fail, 8 warn, 15 skipped; VOICE (Kokoro) 14 s, FRAMES (1080x1920, 30 fps, crf 18) 858 s, SOUND + MUX 11 s, CHECK COPY (540x960) 2 s, OUTPUT QA 24 s, LAB (report only) 31 s; total 950 s; app file 8.8 MB
DRAFT: PASS 900e70d5 (showreel-80-anchor-flip, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 24.0 s, built in 950 s)
```
