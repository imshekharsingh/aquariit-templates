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
PREFLIGHT-ALL: PASS c5c106a6 (showreel-60-sharp, 10 s)
