DRAFT: PASS bb6c0ca0 (showreel-82-signpad, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 20.9 s, built in 1360 s; run 50590784526, finish build of draft #4 + sound timing)

# Draft gate: showreel-82-signpad

Draft #5 (finish build of app draft #4, client Good 20 Dec, effect cues 45 ms later for N14; run 50590784526, main). Transcribed from the Draft workflow log (the artifact host is not reachable from this session).

\`\`\`
VOICE (Kokoro): 22 s
FRAMES (1080x1920, 30 fps, crf 18): 1255 s
SOUND + MUX: 9 s
CHECK COPY (540x960): 3 s
OUTPUT QA: 22 s
LAB (report only): 33 s
DRAFT CHECKS for showreel-82-signpad (20.9 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 51 words in 19.1 s = 2.67 words/s overall; sentences: 0.0s 10w 3.27/s ok; 4.1s 9w 4.37/s ok; 7.2s 4w 3.33/s ok; 9.2s 10w 4.13/s ok; 12.7s 10w 3.38/s o
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 19.1 s, 1.8 s before the video ends (20.9 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 2x, pop 2x, rewind 1x, snap 5x, spark 1x, swish 3x | SOUND DETAIL: 10 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 3% of the frame at 20.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.17 / 0.5 %, H3 1.6 %, H4 0.67, H5 0.029, H6 0.59; H7 ok 0.016 at 81 deg / 0.029 at 268 deg (C 0.010+ each, 120+ deg apart; report 
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.6% of the frame, p99 C 0.175, C over 0.15 on 0.5%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 42 samples: contrast p95-p5 171 (at least 64); saturation 0.31 and colourfulness 21 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 20 of 255 over 42 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 9 of 21 one-second frames look like frame 13 (43%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.162 (gold 0.098), background 0.042 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 90% of 0.1 s steps, 235 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.9% in 0.2 s at the median (at most 3.5%), 3.0% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 3.3% of the frame in 0.2 s at its most (18.5-20.0 s; at least 2%); the broken "before" 8.6% (2.3-3.8 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 624 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 3.47-3.50 s (5.2), 4.53 s (9.2), 8.30 s (4.4), 8.67 s 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -57 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] only 13 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; th
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.5x, 3.0s 70 px 1.5x, 6.0s 66 p
WARN LOOKKIT   [draft size] visible guide or path line #ink at 0.07 s (the path is invisible; only the slot shows); visible guide or path line svg at 0.07 s (the path is invisibl
WARN MOTION    [draft size] M1 #snag see-through 9.90-10.23 s; M1 #ship see-through 9.00-9.30 s; M1 #card and #snag double exposure 9.90-10.10 s (one solid object at a time: the 
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 18 distinct sound takes, 3-10 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -10.4 dB under the voice and -5.1 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 116 px at 1080 wide, 2.4x the median word (48 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.10
LAB ticks: 0.14 high-band ticks a second against 3.22 picture actions a second; 13 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -57 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit +2.7 dB over the median level - inside the rule (at most about 6 dB)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 229 deg against 232 deg of the previous reel = 3 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -57 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: only 13 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.14 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
22 pass, 0 fail, 8 warn, 16 skipped; VOICE (Kokoro) 22 s, FRAMES (1080x1920, 30 fps, crf 18) 1255 s, SOUND + MUX 9 s, CHECK COPY (540x960) 3 s, OUTPUT QA 22 s, LAB (report only) 33 s; total 1360 s; app file 5.4 MB
\`\`\`
