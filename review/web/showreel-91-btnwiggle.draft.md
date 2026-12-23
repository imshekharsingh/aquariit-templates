DRAFT: PASS 8032cba6 (showreel-91-btnwiggle, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 14.7 s, built in 907 s); run 51156764374, draft #1 (after BAR HOLDS + CRITIC READY on 59386736, with the series tag)

# Draft gate: showreel-91-btnwiggle

Draft #1 (run 51156764374, branch claude/project-thread-ojnebn 9b994048). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 16 s
FRAMES (1080x1920, 30 fps, crf 18): 831 s
SOUND + MUX: 7 s
CHECK COPY (540x960): 2 s
OUTPUT QA: 14 s
LAB (report only): 27 s

DRAFT CHECKS for showreel-91-btnwiggle (14.7 s, real voice (Kokoro here))
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 34 words in 13.1 s = 2.59 words/s overall; sentences: 0.0s 8w 3.31/s ok; 3.5s 10w 4.17/s ok; 7.3s 7w 3.68/s ok; 10.0s 3w 3.57/s ok; 11.6s 6w 3.90/s ok
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 13.1 s, 1.6 s before the video ends (14.7 s)
PASS LOUD      [draft size] -14.0 LUFS, true peak -2.4 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 1x, pop 1x, snap 1x, swish 6x, thud 6x, tick 8x | SOUND DETAIL: 10 element sound
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 2% of the frame at 9.0 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.15 / 0.2 %, H3 2.6 %, H4 0.40, H5 0.029, H6 0.10; H7 WARN 0.027 at 286 deg / 0.031 at 268 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.6% of the frame, p99 C 0.146, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 2% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 30 samples: contrast p95-p5 141 (at least 64); saturation 0.46 and colourfulness 23 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 19 of 255 over 30 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 7 of 15 one-second frames look like frame 0 (47%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.101 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 74% of 0.1 s steps, 203 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.7% in 0.2 s at the median (at most 3.5%), 1.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 3.2% of the frame in 0.2 s at its most (10.4-11.9 s; at least 2%); the broken "before" 2.0% (2.0-3.5 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 439 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 6.83 s (23.3), 7.93-8.00 s (8.2), 8.43-8.57 s (13.0); 
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +32 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 44 % of actions have a hit, 0.20 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.5x, 3.0s 70 px 1.5x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line #was at 4.87 s (the path is invisible; only the slot shows); visible guide or path line #cell at 6.80 s (the path is invisi
WARN MOTION    [draft size] M1 #vp and #code double exposure 7.13-7.17 s (one solid object at a time: the old one leaves or becomes the next); M1 #vp and #c1 double exposure 7.13
PASS TEXT FIT  [draft size] every text sits centred in its object, inside it, with air, and on its line (text fit, client 13 Dec; report-only until 20 Dec)
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 17 distinct sound takes, 2-11 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
PASS BED LEVEL [draft size] the bed sits -12.5 dB under the voice and -7.4 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
LAB keyword jump: largest word 138 px at 1080 wide, 2.8x the median word (43 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
LAB still gap: longest stretch with no new action in the picture 1.1 s - inside the rule (1.5 s); references about 2.3 s; still share 0.40
LAB ticks: 0.20 high-band ticks a second against 2.81 picture actions a second; 44 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
LAB sound timing: median hit offset +32 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
LAB hits over bed: median hit -15.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +6.8 dB, mostly the voice)
LAB effects against voice: -0.9 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
LAB bed under voice: -13 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
LAB ground hue: 229 deg against 229 deg of the previous reel = 1 deg apart - UNDER the rule (40+ deg); palette sameness is in lab-full.txt
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +32 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 PASS: 44 % of actions have a hit, 0.20 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
24 pass, 0 fail, 6 warn, 16 skipped; VOICE (Kokoro) 16 s, FRAMES (1080x1920, 30 fps, crf 18) 831 s, SOUND + MUX 7 s, CHECK COPY (540x960) 2 s, OUTPUT QA 14 s, LAB (report only) 27 s; total 907 s; app file 5.2 MB
DRAFT: PASS 8032cba6 (showreel-91-btnwiggle, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 14.7 s, built in 907 s)
```
