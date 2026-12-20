DRAFT: PASS 2798608e (showreel-84-growbox, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 21.3 s, built in 760 s; run 50620438586, draft #4 after the craft rework)

# Draft gate: showreel-84-growbox

Draft #4 (run 50620438586, branch claude/project-thread-fzqq37, 2d2981d). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 15 s
FRAMES (1080x1920, 30 fps, crf 18): 649 s
SOUND + MUX: 8 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 47 s
LAB (report only): 27 s

DRAFT CHECKS for showreel-84-growbox (21.3 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 48 words in 19.0 s = 2.53 words/s overall; sentences: 0.0s 12w 3.09/s ok; 4.9s 10w 4.13/s ok; 8.9s 10w 3.68/s ok; 12.6s 7w 2.45/s ok; 16.7s 9w 3.91/s 
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 19.0 s, 2.3 s before the video ends (21.3 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 1x, pop 2x, snap 2x, spark 1x, swish 5x, thud 2x,  | SOUND DETAIL: 14 element so
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 4% of the frame at 20.5 s, over 25% f
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.12 / 0.2 %, H3 1.5 %, H4 0.30, H5 0.029, H6 0.11; H7 WARN 0.017 at 313 deg / 0.029 at 269 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 1.5% of the frame, p99 C 0.115, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 7% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the subject box the render recorded over 43 samples: contrast p95-p5 93 (at least 64); saturation 0.39 and colourfulness 27 reported only (HARM
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 22 of 255 over 43 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 9 of 21 one-second frames look like frame 8 (43%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.095 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] 2 spoken numbers (2, 1); 0 large numbers read in 26 frames, 0 places, 0 changing (counters); rolled past the voice: none
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 97% of 0.1 s steps, 290 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 1.8% in 0.2 s at the median (at most 3.5%), 2.6% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 7.7% of the frame in 0.2 s at its most (18.6-20.1 s; at least 2%); the broken "before" 2.2% (7.1-8.6 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 639 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 7.67 s (6.6), 11.23 s (4.4), 14.63 s (6.7), 15.50 s (5
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 76 px 1.9x, 3.0s 76 px 1.9x, 6.0s 66 p
WARN LOOKKIT   [draft size] visible guide or path line svg at 0.07 s (the path is invisible; only the slot shows); visible guide or path line rect at 14.00 s (the path is invisib
WARN MOTION    [draft size] M1 #shB vanishes on one frame at 16.33 s (leave: move out or become the next); M1 #shB vanishes on one frame at 18.30 s (leave: move out or become the
WARN TEXT FIT  [draft size] F2 div.tl "The jacket fits we" spills 22 px out of #box (from 0 s); F2 div.tl "the sleeves run a " spills 22 px out of #box (from 2 s); F2 div.tl "so 
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 20 distinct sound takes, 3-8 kinds in any 5 s, tuned pitch range 4 semitones over 4 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -11.9 dB under the voice and -6.0 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 86 px at 1080 wide, 2.3x the median word (38 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 2.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.08
LAB ticks: 0.09 high-band ticks a second against 4.18 picture actions a second; 24 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +7 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -13.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +3.5 dB, mostly the voice)
LAB effects against voice: +1.3 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 227 deg against 228 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
21 pass, 0 fail, 9 warn, 16 skipped; VOICE (Kokoro) 15 s, FRAMES (1080x1920, 30 fps, crf 18) 649 s, SOUND + MUX 8 s, CHECK COPY (540x960) 2 s, OUTPUT QA 47 s, LAB (report only) 27 s; total 760 s; app file 7.6 MB
DRAFT: PASS 2798608e (showreel-84-growbox, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 21.3 s, built in 760 s)
```
