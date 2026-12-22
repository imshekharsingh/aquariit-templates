DRAFT: PASS 379bcd11 (showreel-88-accordion, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.4 s, built in 866 s); run 51047959539, draft #1 (after BAR HOLDS + CRITIC READY on 379bcd11, branch f02134d)

# Draft gate: showreel-88-accordion

Draft #1 (run 51047959539, branch claude/project-thread-mbftfk f02134d). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 15 s
FRAMES (1080x1920, 30 fps, crf 18): 784 s
SOUND + MUX: 9 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 16 s
LAB (report only): 32 s
2026-12-22T11:55:55.8400797Z 
DRAFT CHECKS for showreel-88-accordion (23.4 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 54 words in 21.9 s = 2.46 words/s overall; sentences: 0.0s 5w 2.48/s ok; 2.8s 13w 3.23/s ok; 7.7s 6w 3.09/s ok; 10.6s 8w 3.12/s ok; 13.8s 7w 3.24/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.9 s, 1.5 s before the video ends (23.4 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 2x, pop 1x, snap 2x, swish 9x, thud 1x, tick 9x | SOUND DETAIL: 12 element sound
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 7.0 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.11 / 0.2 %, H3 1.3 %, H4 0.39, H5 0.030, H6 0.12; H7 WARN 0.014 at 331 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.3% of the frame, p99 C 0.110, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 50% at 13.5 
PASS DEMO      [draft size] inside the config's qa.subject over 47 samples: contrast p95-p5 110 (at least 64); saturation 0.39 and colourfulness 23 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 19 of 255 over 47 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 6 of 23 one-second frames look like frame 21 (26%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.101 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 76% of 0.1 s steps, 344 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.7% in 0.2 s at the median (at most 3.5%), 1.8% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 5.8% of the frame in 0.2 s at its most (18.5-20.0 s; at least 2%); the broken "before" 11.9% (6.3-7.8 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 701 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 1.63 s (4.1), 4.20 s (7.7), 6.27-6.30 s (9.2), 7.47-7.
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset -29 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.8x, 3.0s 70 px 1.8x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line #link at 16.67 s (the path is invisible; only the slot shows); text on a fractional pixel at rest: #ptitle "Questions" from
WARN MOTION    [draft size] M1 #vp and #code double exposure 12.43-12.47 s (one solid object at a time: the old one leaves or becomes the next); M1 #vp and #ccov double exposure 
WARN TEXT FIT  [draft size] F3 span "Most" sinks 48 % of the line height below "tap Track orde" beside it (from 7.75 s); F3 span "people" sinks 48 % of the line height below "tap
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 17 distinct sound takes, 2-10 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -8.8 dB under the voice and -5.3 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 84 px at 1080 wide, 2.1x the median word (40 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.4 s - inside the rule (1.5 s); references about 2.3 s; still share 0.26
LAB ticks: 0.09 high-band ticks a second against 5.38 picture actions a second; 23 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset -29 ms against its frame (on target; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -16.3 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +4.2 dB, mostly the voice)
LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
LAB bed under voice: -11 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 229 deg against 228 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset -29 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 15 s, FRAMES (1080x1920, 30 fps, crf 18) 784 s, SOUND + MUX 9 s, CHECK COPY (540x960) 2 s, OUTPUT QA 16 s, LAB (report only) 32 s; total 866 s; app file 10.1 MB
DRAFT: PASS 379bcd11 (showreel-88-accordion, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.4 s, built in 866 s)
```
