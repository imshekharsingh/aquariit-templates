# Review: showreel-60-sharp (web, postOn 2026-12-05 postAt 14:00 IST)

Topic: the logo that is blurry on a phone; a 1x image on a screen that draws two pixels for each CSS pixel. Next unused web topic in design/topic-bank.md (Sat 5 Dec, showreel-59-sharp there; named 60 because 59 is the label reel). One fix: a second file, twice the size, with srcset 2x.
Facts (primary source, mdn/content page source read 5 Dec 2026): MDN img: "to provide an image resource to be used when the pixel density is double the standard density, use the pixel density descriptor 2x"; with x descriptors the src image counts as 1x; MDN's own example adds "a high-resolution version of the logo" with srcset 2x, "loaded instead of the src image on high-resolution devices". MDN devicePixelRatio: the ratio of physical pixels to CSS pixels, "2 is expected for HiDPI/Retina displays". The voice says "This screen draws two pixels for every one" about the phone it shows; it claims no typical number.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 5 Dec, fake voice):
1. Topic: PASS: every phone user has seen a soft logo; not made before (no srcset in captions.json); one fix; rulebook A1-A7
2. Frame 0: PASS: SUBJECT FILL: 39% at frame 0 (the 59-label phone layout unchanged); HOOK: clear of the subject; frame 0 shows the logo split 1x soft | 2x sharp under the lens; HOOK BUG at 0.50 and 1.45 s
3. Safe zone: PASS: SAFE ZONE: ok (stills run 5 Dec, 12 frames; the code card's longest line ends at x 472 of 540 css with the 17 px code)
4. No overlap: PASS: OVERLAP: none; BAND: the phone's window box reaches y 736 at 0.5 s (the template's tilt pose) but is drawn under #fadeb, which reaches ink at y 714, so no UI pixel touches the caption (as 59-label)
5. Motion: PASS: STATIC STRETCH: none at the beat stills (creeps in both macros, grid steps, the page creep while the code is up); the draft confirms with the real voice
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; 30 css px = 60 px at 1080, top at y 720 (75.0%)
7. Voice: PASS: PREFLIGHT voice fits: 36 words, 4 sentences, reel 13.2 s; 36 words, 4 sentences, af_heart 1.0, first sentence placed at 0.85 s; "srcset" and "2x" have their own readings in the config's say block
8. Sound: PASS: effect cues on each drag, press, headline swap, grid step, typing group, the wipe to sharp and the loop return; bed .5 ducked 4 dB as 59-label
9. Payoff: PASS: "Sharp." with the whole logo 2x-sharp on the page and in the lens, held to 0.5 s before the end, then the split of frame 0
10. Facts: PASS: MDN img and devicePixelRatio, read 5 Dec 2026, cited in the config and the caption
11. Post data: PASS: captions.json entry (web, postOn 2026-12-05, postAt 14:00, concept, cover, experiment, style with payoff tip and lengthS); 7 keywords, 5 hashtags, two sources
12. Review file: PASS: items 1 to 11 read PASS
13. After the render: PASS: Showreel run 47484980674 (main 4ac4248), 13.20 s, 60 fps; OUTPUT QA: PASS (BULK VIBRANCY SPREAD DEMO waived by the owner chat; WARN FOCUS, LOOK, FLICKER: one-frame jumps 2.95, 7.32, 9.87-10.07 s are the template shared slide starting on its out curve, as 59-label); SOUND GATE -13.9 LUFS, true peak -2.8 dBTP; OWNERCHECK N7 0.33 s, N14 +0 ms, N5 PASS; LAB keyword 198 px (5.5x). Builder measures on the MP4: captions top 75.4% (y 1448 of 1920), 48+ px clear of the phone; code card x 552-1031 (right edge 95.5%), gap to the phone 3.5%; voice 0.5-11.7 s = 84.8% of 13.2 s, tail 1.5 s; frame 0 vs last frame mean difference 0.42 of 255. Reviewer next.
14. Cuts: PASS: FLOW: cuts 0 (declared: the two morphs of the shared slide)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 50% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 79 of 81 animated elements have a cue (98%): ok

References used (design/references.md): the showreel-59-label template (R-ref 27 grammar: headline per beat, grey number line, tag row, one phone, one dot, the shared slide).

STORY GATE: GO: owner chat, 2026-12-05 in the direction card.
Owner bar (design/owner-bar.md): 1 PASS (owner go 5 Dec) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences) | 4 PENDING (draft: voice ends 1.2-1.5 s before the end) | 5 PENDING (listen: "srcset", "2x") | 6 PASS (1x and 2x shown as said) | 7 PASS ("1x vs 2x." 160 px at 1080 at frame 0) | 8 PASS (one fix, 13.2 s) | 9 PASS (one thing changes per beat) | 10 PASS (soft against sharp in one still, frame 0 and the last frame) | 11 PASS (a real shop header with nav, logo, product row and button) | 12 PASS (the phone is the biggest thing) | 13 PASS (orchid hue 283 against amber 39) | 14 PASS (160 px headline) | 15 PENDING (draft) | 16 PASS | 17 PENDING (draft sound timing) | 18 PASS | 19 PENDING (reviewer) | 20 PASS (loops to frame 0)

PREMIUM: animation 7.5/10 (builder: t 0.55-1.65 the drag, the wipe to sharp beside the code), cleanliness 7.5/10, premium 7.5/10; the outside reviewer scores it next

WAIVED: VIBRANCY DEMO BULK SPREAD (owner chat 5 Dec: the 59-label template look, judged on frames; SPREAD: captions at 75%, the strip under them is empty by design)

## Reviewer, 5 Dec 2026: final render run 47484980674 (real MP4 from reel-fetch, 1080x1920, 60 fps, 792 frames, 13.2 s)
Measured on the MP4 (every frame of the caption band by script, 60 fps strips of every flagged window; voice onsets from the run's narration.wav and the MP4 audio):
- a. Proof by 3.0 s: PASS. Frame 0 already shows the logo split 1x soft | 2x sharp under the lens; the drag shows both by 0.95 s.
- b. Voice: PASS. Heard 0.905-11.70 s = 10.8 s, 82% of 13.2 s; the last word ends 1.50 s before the end (Output QA ENDING; narration energy ends 11.77 s = 1.43 s). -13.9 LUFS, true peak -2.8 dBTP.
- c. Captions: FAIL. Size, place and line are on target: glyphs y 1446-1507 of 1920 (top 75.3%), 60 px, one line, right edge at most x 708 (65.6%), clear of the phone. Two faults:
  (1) At EVERY phrase start the first word lights with its phrase, then blurs out (4 px, no glyph over 215 brightness) for 3 frames, then sharpens again, a visible A-B-A stutter: 0.93-0.97, 1.65, 3.22, 3.90, 4.67, 5.60, 6.13, 7.72, 8.65, 10.62 and 11.17 s. Cause: sharp.html line 748 forces the first word lit only while its opacity is not '1'; when KM.subs starts the word's own ramp (opacity 1, blur 4 px) the override stops.
  (2) Four phrases switch late against the heard word (limit +-40 ms): "This" heard 3.085, lit 3.167 (+82 ms); "so" heard 5.46, lit 5.55 (+90 ms); "Add" heard 7.595, lit 7.667 (+72 ms); "Follow" heard 10.52, lit 10.567 (+47 ms). "Why" -22 ms, "for" +32 ms, the split-phrase starts (two, image, size, fix) +10..+17 ms after the aligner start. The code switches a phrase at its first word's start + 0.01 s, so the page's start times for these four sit about 0.11 s after words.json (This 3.045, so 5.42, Add 7.552, Follow 10.45).
- d. Loop: PASS. Last frame against frame 0: mean difference 0.42 of 255, 0.004% of pixels over 20.
- e. Motion and sound: PASS. Median move 0.33 s (N7), effect offset median +0 ms (N14, lab sound timing +0 ms), hits +3.4 dB over the bed. The tap dot fades in 0.25-0.42 s while it travels. POP PASS; no element arrives in 2 frames on the strips.
- f. Code card: PASS. Right edge x 1031 = 95.5%, gap 4.5%; the longest line '"logo@2x.png 2x">' ends inside the card at 9.2 s; nothing clipped.
- g. Colour: PASS. Only orchid (demo hue 285), saturated fill 0% (COLOUR), ground median 6/255 (BLACKBG). The phone page is off-white, median rgb 239,238,232, p99 245: bright but not glaring. LOOK WARN (brightness 0.265 against gold 0.098) is the waived template look.
- h. Facts and safety: PASS. MDN img (x descriptors, src counts as 1x, 2x for double density) and devicePixelRatio (2 on HiDPI) match the voice and caption; Fernway is an invented brand; no real logo, person or footage.
- FLICKER windows: no glitch. 2.95-3.00 s is the headline crossfade "1x vs 2x." to "Blurry." (3 frames); 7.32 s is the start of the 0.4 s shared slide (phone shrinks left, card slides in from the right edge, smooth); 9.87-10.07 s is the card sliding out right and the phone growing back from 10.05 s, smooth, nothing pops.
- WAIVED: VIBRANCY DEMO BULK SPREAD accepted as written.
EXACT FIX: (one more render, render 2 of this reel; no owner yes needed)
1. scripts/explainer/sharp.html line 748: change `if (f1 && f1.style.opacity !== '1')` to `if (f1)`, so the first word stays lit and sharp from its phrase's first frame (removes the blur stutter at all 11 phrase starts).
2. Make the four late phrases switch on time: in the frames job log `PH.map(function(p){ return V.words[p[0]].s; })` after setVoice and compare with words.json; the page must use the final words.json starts (This 3.045, so 5.42, Add 7.552, Follow 10.45). On the next MP4 each phrase must appear within +-40 ms of its first word being heard (heard onsets above).
3. Re-judge on the new MP4: only target c (caption band, frames at 0.85-1.0, 3.0-3.3, 5.4-5.7, 7.5-7.8, 10.4-10.7 s); everything else is unchanged.
CRITIC: NOT READY: the captions stutter at every phrase start (the first word blurs out and back for 3 frames, e.g. 0.93 s, 3.22 s, 7.72 s), and four phrases show up 47-90 ms after the word is heard (3.17, 5.55, 7.67, 10.57 s). Detail: target c fails; a, b, d-h pass; flicker windows 2.95, 7.32 and 9.87-10.07 s are clean. EXACT FIX above (sharp.html line 748 and the page's phrase start times), one re-render, then re-judge the caption band only.
PREFLIGHT-ALL: PASS 74e0a71d (showreel-60-sharp, 10 s)

## Builder, render 2 (5 Dec 2026, reviewer EXACT FIX)
Showreel run 47487778511 (main 0b0ca43, DRAFT and PREFLIGHT-ALL PASS 74e0a71d): OUTPUT QA PASS, -14.0 LUFS, true peak -2.7 dBTP, N7 0.32 s, N14 +0 ms. Caption band, all 792 frames: the first word is above 215 brightness in every caption frame (no blur stutter). Phrase appears vs the reviewer heard onset: Why -22 ms, This -18, so -27, Add -28, Follow -53 (the /f/ starts 10.44 s, the vowel 10.52 s, the caption 10.467 s); split starts words.json start + 0.01-0.02 s. Reviewer re-judges target c.
