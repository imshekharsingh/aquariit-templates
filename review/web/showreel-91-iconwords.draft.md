DRAFT: PASS 36b86e31 (showreel-91-iconwords, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.7 s, built in 918 s); run 51163350833, draft #1 (after BAR HOLDS + CRITIC READY on 36b86e31, branch claude/project-thread-enf9so 703ed32)

# Draft gate: showreel-91-iconwords

Draft #1 (run 51163350833, branch claude/project-thread-enf9so 703ed32). Transcribed from the Draft workflow log (the artifact host is not reachable from the cloud session).

```
VOICE (Kokoro): 14 s
FRAMES (1080x1920, 30 fps, crf 18): 835 s
SOUND + MUX: 10 s
CHECK COPY (540x960): 2 s
LAB (report only): 31 s
SKIP LICENCE   [n/a for this reel] no real media in the config
PASS PACE      [draft size] 56 words in 22.2 s = 2.52 words/s overall; sentences: 0.0s 6w 3.33/s ok; 2.8s 9w 3.33/s ok; 6.3s 8w 3.48/s ok; 9.8s 10w 3.60/s ok; 13.6s 6w 3.95/s ok;
PASS STRAY     [draft size] nothing heard after the last scripted word
PASS ENDING    [draft size] the last word ends at 22.2 s, 1.5 s before the video ends (23.7 s)
PASS LOUD      [draft size] -13.9 LUFS, true peak -2.7 dBTP on the final MP4 (need -15 to -13, at most -1)
PASS SOUND     [draft size] SOUND SOURCE: recorded CC0 samples (sonic-pi): chime 2x, hit 4x, move 1x, pop 4x, snap 1x, swish 3x, thud 6x, tick 8x | SOUND DETAIL: 13 element sound
SKIP COLOUR    [final only] (final only: saturation is measured on the render's colours (grain, blur)) saturated fill (S>0.6, V>0.4) at most 1% of the frame at 5.5 s, over 25% fo
PASS EDGES     [draft size (OCR on 540 px frames)] big type (glyphs over 8% of the frame tall) in the outer 3% for 0.3 s+: none; content on the outer 2% border over 6% of a side for more than 1.0 s: no
SKIP GRADE     [final only] (final only: the colour grade is measured on the render's colours) Turns Out only
PASS HARMONY   [draft size] (H1 100 %, H2 p99 0.10 / 0.3 %, H3 2.6 %, H4 0.42, H5 0.030, H6 0.06; H7 WARN 0.016 at 311 deg / 0.031 at 269 deg (C 0.010+ each, 120+ deg apart; repo
PASS VIBRANCY  [draft size] alias of HARMONY H3 + H2 (gated by HARMONY, never FAIL on its own): colour (C 0.06+) 2.6% of the frame, p99 C 0.096, C over 0.15 on 0.3%
PASS BULK      [draft size] solid near-white shapes (a 7x7 core at 270x480: a finger, a white blob; text strokes do not count) over 150 px for 0.5 s+: none (largest 0 px at 0.0 s
PASS SPREAD    [draft size] the lower third of the safe zone (y 59%-82% of the height) is 3% empty on average (at most 10%; the squeezed 13 Nov list reel 34%), worst 25% at 0.0 s
PASS DEMO      [draft size] inside the config's qa.subject over 48 samples: contrast p95-p5 146 (at least 64); saturation 0.43 and colourfulness 17 reported only (HARMONY judges 
SKIP HUE       [n/a for this reel] house look web-ink-vermilion (design/colour-ledger.json, core 9): the repeat test does not apply
WARN FOCUS     [draft size] no samples with a coloured demo and a subject box in 0.3-2.9 s
PASS BLACKBG   [draft size] background outside the subject: median brightness 19 of 255 over 48 samples (at most 32)
SKIP GUESS     [n/a for this reel] not a guess reel
SKIP GLOW      [final only] (final only: 3D look only, judged on the render) 3D look only
SKIP HERO      [final only] (final only: tech only, judged on the render) tech only
PASS POP       [draft size] no element arrives in 2 frames; none arrives with 80%+ of its change in 2 frames
PASS VARIETY   [draft size] 9 of 24 one-second frames look like frame 2 (38%; at most 60%, same shot = SSIM 0.65+): the shot changes
SKIP LOOK      [final only] (final only: grain, blur and the slow encode move the brightness numbers) vs gold showreel-46-tabwiggle: bright 0.106 (gold 0.098), background 0.040 (
PASS NUMBERS   [draft size (OCR on 540 px frames)] no number in the voice
SKIP SYNC      [n/a for this reel] no "qa": {"sync": [...]} in the config (the words the voice says that name a card or label)
PASS DEAD      [draft size] stretches over 1.5 s with no visible change and no sound onset: none (visual change in 75% of 0.1 s steps, 325 sound onsets)
SKIP SHEEN     [final only] (final only: tech only, judged on the render) tech only
SKIP FILL      [n/a for this reel] Turns Out only
SKIP ELEMENTS  [n/a for this reel] Turns Out only
SKIP REUSE     [n/a for this reel] Turns Out only
SKIP COVER     [n/a for this reel] Turns Out only
PASS CALM      [draft size] the frame outside the subtitle band changes 0.9% in 0.2 s at the median (at most 3.5%), 1.7% on average (at most 5%; the 15 Nov "too wiggly" form cut 
PASS MUTE      [draft size] the fix moves 10.4% of the frame in 0.2 s at its most (19.2-20.7 s; at least 2%); the broken "before" 2.2% (6.6-8.1 s)
SKIP SPLIT     [n/a for this reel] no [data-pane] before / after panes recorded
WARN FLICKER   [draft size] 708 frames at 30 fps, 16x9 tiles outside the subtitle band: one-frame flicker (A B A) over 4.0: none; one-frame jumps over 5.0 (2.5x the motion around
PASS SCRIPT    [draft size] timed on the real voice (SCRIPT: TIMED line)
PASS N7        [draft size] median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
PASS N14       [draft size] median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
WARN N5        [draft size] 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
WARN N4        [draft size] 0 % of 3 s windows have a word 180+ px at 1080 wide and 4-10x the median text (rule: 70 % or more); short: 0.0s 70 px 1.9x, 3.0s 70 px 1.9x, 6.0s 70 p
WARN LOOKKIT   [draft size] visible guide or path line path at 7.60 s (the path is invisible; only the slot shows); visible guide or path line #heartp at 7.73 s (the path is invi
WARN MOTION    [draft size] M1 #code see-through 14.80-15.10 s; M1 #c1 see-through 14.80-15.10 s; M3 #ttl lands at 7.80 s with no reward; M3 #ttl lands at 9.43 s with no reward; 
WARN TEXT FIT  [draft size] F4 span.w "shopping_cart" is 0 px from the edge of span.w (from 5.25 s); F4 span.w "add_shopping_cart" is 0 px from the edge of span.w (from 6.5 s); F
SKIP SOUND MOMENTS [n/a for this reel] the scene has no kit sound (scripts/kit/kitsound.js)
WARN SOUND VARIETY [draft size] 20 distinct sound takes, 1-8 kinds in any 5 s, tuned pitch range 9 semitones over 4 cues, score in 3 parts
WARN BED LEVEL [draft size] the bed sits -11.2 dB under the voice and -6.4 dB in its gaps (against the speech level; ok -24..-12 and -18..-6)
OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
OWNERCHECK N14 PASS: median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
OWNERCHECK N5 WARN: 0.08 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
DRAFT: PASS 36b86e31 (showreel-91-iconwords, 1080x1920 30 fps crf 18 (checked at 540x960), real voice (Kokoro here), 23.7 s, built in 918 s)
VOICE PACK showreel-91-iconwords 77b0fd4b5718: narration.flac, words.json, heard.json, source.txt (node scripts/voice-pack.mjs from-log <this run id>)
VOICE     active 100 % of the time (estimate from the 150-1200 Hz band, no stem split)
```
