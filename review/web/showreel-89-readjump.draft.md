DRAFT: PASS 511fc038 (showreel-89-readjump, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 22.6 s, built in 1425 s); run 51135180604, draft #1 (after BAR HOLDS + CRITIC READY on 511fc038, branch e4e897fb)

# Draft gate: showreel-89-readjump

Draft #1 (run 51135180604, branch claude/trial-textjump-1797959021 e4e897fb). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 20 s
FRAMES (1080x1920, 30 fps, crf 18): 1324 s
SOUND + MUX: 10 s
CHECK COPY (540x960): 3 s
LAB (report only): 37 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 55 words in 21.1 s = 2.61 words/s overall; sentences: 0.0s 5w 2.98/s ok; 2.6s 10w 3.57/s ok; 6.5s 8w 3.77/s ok; 9.5s 7w 3.40/s ok; 12.0s 7w 4.17/s ok;
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 21.1 s, 1.5 s before the video ends (22.6 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.9 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 3x, move 1x, pop 1x, snap 1x, swish 9x, thud 4x, tick 9x | SOUND DETAIL: 11 element sound
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 5.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.12 / 0.2 %, H3 5.7 %, H4 0.44, H5 0.030, H6 0.12; H7 WARN 0.028 at 293 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 5.7% of the frame, p99 C 0.117, C over 0.15 on 0.2%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 90 px at 15.5
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 4% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 46 samples: contrast p95-p5 128 (at least 64); saturation 0.43 and colourfulness 24 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 19 of 255 over 46 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 10 of 23 one-second frames look like frame 6 (43%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.109 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 73% of 0.1 s steps, 317 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.8% in 0.2 s at the median (at most 3.5%), 2.2% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 2.3% of the frame in 0.2 s at its most (16.8-18.3 s; at least 2%); the broken "before" 8.7% (0.6-2.1 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 677 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: 10.03-10.13 s (27.2), 13.00-13.10 s (22.9), 13.30-13.5
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +7 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
PASS N5        [draft size] 27 % of actions have a hit, 0.22 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.8x, 3.0s 70 px 1.8x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line #slotl at 9.73 s (the path is invisible; only the slot shows); text on a fractional pixel at rest: #ptitle "How we pack you
WARN MOTION    [draft size] M1 #slotl see-through 15.00-18.40 s; M1 #vp and #code double exposure 11.20-11.23 s (one solid object at a time: the old one leaves or becomes the nex
WARN TEXT FIT  [draft size] F4 i.ad "Ad" is 1 px from the edge of i.ad (from 0 s); F2 div.bs "Lumo home · 20% of" spills 11 px out of #b0 (from 0 s); F3 i.pt-tok "120px" floats 6
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 18 distinct sound takes, 2-9 kinds in any 5 s, tuned pitch range 0 semitones over 0 cues, score in 3 parts
PASS BED LEVEL [draft size] the bed sits -12.5 dB under the voice and -7.7 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
```
