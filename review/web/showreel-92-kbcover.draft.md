DRAFT: PASS a561c19d (showreel-92-kbcover, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 19.4 s, built in 454 s); run 51478140067, draft #2

# Draft gate: showreel-92-kbcover

Draft #2 (run 51478140067, branch claude/project-thread-xwsulm). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 47 words in 18.2 s = 2.58 words/s overall; sentences: 0.0s 7w 3.93/s ok; 3.0s 9w 3.06/s ok; 6.6s 9w 3.69/s ok; 9.6s 9w 2.30/s ok; 14.2s 7w 3.93/s ok; 
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 18.2 s, 1.2 s before the video ends (19.4 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 5x, pop 3x, swish 6x, thud 3x, tick 12x, whoosh 1x | SOUND DETAIL: 15 element sounds (fro
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 18.0 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.2 %, H3 2.0 %, H4 0.40, H5 0.030, H6 0.13; H7 WARN 0.013 at 9 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; report
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.0% of the frame, p99 C 0.147, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 4% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 38% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 39 samples: contrast p95-p5 101 (at least 64); saturation 0.26 and colourfulness 24 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 16 of 255 over 39 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 9 of 19 one-second frames look like frame 14 (47%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.120 (gold 0.098), background 0.041 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 92% of 0.1 s steps, 369 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.1% in 0.2 s at the median (at most 3.5%), 2.5% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 13.0% of the frame in 0.2 s at its most (14.7-16.2 s; at least 2%); the broken "before" 17.7% (1.2-2.7 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 580 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 11.83-11.90 s (9.4), 14.73 s (4.3), 14.97 s (8.5); one
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 120 px 3.0x, 3.0s 70 px 1.5x, 6.0s 70 
WARN LOOKKIT   [draft size] visible guide or path line #pe at 6.47 s (the path is invisible; only the slot shows); text on a fractional pixel at rest: pp-key "q" from 0.00 s; tex
WARN MOTION    [draft size] M1 #card and #pe double exposure 6.47-6.63 s (one solid object at a time: the old one leaves or becomes the next); M1 #pg and #pe double exposure 6.47
WARN TEXT FIT  [draft size] F3 #cta "Continue to paymen" floats 25 % of the line height above "123" beside it (from 0.25 s); F3 span.pu-value "Pune" sinks 81 % of the line height
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 17 distinct sound takes, 3-8 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
PASS BED LEVEL [draft size] the bed sits -12.7 dB under the voice and -8.0 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 132 px at 1080 wide, 2.0x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.36
LAB ticks: 0.10 high-band ticks a second against 2.54 picture actions a second; 36 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +2 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -13.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +5.9 dB, mostly the voice)
LAB effects against voice: +0.0 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 235 deg against 230 deg of the previous reel = 5 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +2 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.10 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
22 pass, 0 fail, 8 warn, 16 skipped; VOICE (Kokoro) 19 s, FRAMES (1080x1920, 30 fps, crf 18) 351 s, SOUND + MUX 8 s, CHECK COPY (540x960) 2 s, OUTPUT QA 18 s, LAB (report only) 37 s; total 454 s; app file 8.1 MB
