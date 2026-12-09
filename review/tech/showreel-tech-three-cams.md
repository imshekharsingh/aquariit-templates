# Review: showreel-tech-three-cams (tech, postOn 2026-12-09 postAt 14:00 IST, hidden until CRITIC: READY)

WAIVED: FLICKER (owner chat 9 Dec 2026: only the three moves declared by the builder, the fold push-in at about 9.9-10.2 s, the sideways push at about 12.7-13.1 s and the loop push at about 16.4-16.7 s; any FLICKER reading outside those windows still counts, and the owner chat checks the three moves on the frames)

Topic: why phones have three cameras (lane 1, what's inside). Each phone lens is fixed, so the phone swaps lenses (0.5x / 1x / 5x); the 120 mm 5x lens is too long for the body, so a tetraprism folds the light. Not made before (captions.json and topic-bank: no three-camera, telephoto or tetraprism reel). Built to the client's target outcome (mini-ports): a real-looking phone back changes on screen (lenses light, the glass hinges open, light folds inside), then three lenses are compared.
Facts (primary source, read 9 Dec 2026): Apple, iPhone 16 Pro - Tech Specs (support.apple.com/en-us/121031): 48MP Fusion 24 mm; 48MP Ultra Wide 13 mm, 120° field of view; 12MP 5x Telephoto 120 mm, f/2.8, 20° field of view, tetraprism design. The US specs URL in the plan (apple.com/iphone-16-pro/specs) now shows the iPhone lineup page. No main-camera field of view on screen (Apple lists none; its wedge is drawn to scale from 24 mm, unlabelled). The voice says "folds the light" with no fold count.

Safety (design/safety.md): all copy original; the phone is drawn by us in code, no logo; brand names as text in the caption only; facts from the maker's spec page; no real media; an honest question and a send in the caption.
Mandatory Gate items (design/mandatory.md; evidence from the local stills run of 9 Dec, simulated voice):
1. Topic: PASS: everyone with a phone sees three lenses and taps 0.5x / 5x; not made before; A1 (17.1 s) pass, A2 (lens tags .5x / 1x / 5x by the lenses at frame 0, the zoom proven by 2.9 s) pass, A3 (one point: the lenses swap, one zoom) pass, A6 (real product) pass, A7 (bump lit and the zoom moving by 1.6 s; 192 px "Why 3?"; first line names what is visible; proof by 2.9 s) pass
2. Frame 0: PASS: SUBJECT FILL: 60% at frame 0; HOOK: clear of the subject; the lit camera bump with its tags, the street at 0.5x, "Why 3?"
3. Safe zone: PASS: SAFE ZONE: ok (the sets slide through a window x 30-468 css, so nothing reaches the right 120 px button column even mid-push)
4. No overlap: PASS: OVERLAP: none; BAND: clear (the phone's hinged glass opens upward, away from the caption; TEXT CLEAR: ok, 69 moments)
5. Motion: PASS: STATIC STRETCH: none (least change 2.0 at 4.5 s, median 3.6)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; TEXT FIT: all text inside its box
7. Voice: PASS: PREFLIGHT voice: 5 timed sentences, fits (simulated end 16.1 s of 17.1 s); 38 words, 2.2 words/s of reel, commas not colons; hook 6 words (retry: last line 7 words, at 13.25 s)
8. Sound: PASS: the kit as mini-ports: 3-layer hero cues on every lens switch, the turn, the glass, the sensor and "one zoom"; micro ticks on rims, tags, rolls, beam bounces, wedges; riser and bed dip before the turn; ELEMENT SOUND 147 of 147 (100%)
9. Payoff: PASS: three cards (.5x 13 mm 120°, 1x 24 mm, 5x 120 mm 20°) with field-of-view wedges, lit in turn on "one zoom" about 14.8-15.4 s; last frame = frame 0
10. Facts: PASS: Apple iPhone 16 Pro Tech Specs, read 9 Dec 2026 (config sources and caption)
11. Post data: PASS: captions.json entry (tech, postOn 2026-12-09, postAt 14:00, quickmyth, phone, aiLabel false, concept, experiment, style, cover 0.4 s, hidden true); 7 keywords, 5 hashtags
12. Review file: PASS: this file, items 1-11 and 14-18 PASS with evidence from the 9 Dec stills and preflight runs (PREFLIGHT-ALL local)
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (10 declared: 5 zooms, the turn, the fold push-in and push-out, 2 sideways pushes)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 85% (median step 1.7, 10 declared transitions)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 147 of 147 animated elements have a cue (100%): ok

PREMIUM: animation 7.5/10 (builder: one phone that physically changes: lenses light in turn as the street zooms at the real ratios, the glass hinges open, light folds to the sensor, then the compare cards), cleanliness 8/10 (4 beats, one move at a time, labels 36 px+), premium 7.5/10 (lit 3D phone back with frame light moving on the turn; still code-drawn, not rendered 3D)

References used (design/references.md): the client's target reel showreel-tech-mini-ports (one object that changes on screen, compare at the end, sideways pushes, three depth layers). Patterns only.

Stills: review/tech/showreel-tech-three-cams.stills.jpg (12 frames, checked at 270 px). Sent to the owner chat for VISUAL GRADE 9 Dec.

Builder, draft 1 (9 Dec, run 48226840041, real voice): DRAFT: FAIL db179811. PACE: one pause 1.70 s (before the last line; limit 1.2 s); sentences 2.91 / 4.00 / 2.87 / 3.85 / 3.08 words/s, pauses 0.62 / 0.70 / 1.32 (payoff) / 1.70. FLICKER: one-frame jumps 5.4-15.3 at the zooms (1.9-2.8, 5.9-7.8 s), the glass (9.5 s), the cards (14.7-15.5 s) and the loop push (16.0 s). N14 PASS -7 ms, N7 PASS 0.37 s, N5 WARN 0.12, N4 WARN 50 %.
Retry fixes (local 30 fps FLICKER port of output-qa.py: no flicker, no jump after the fixes): the last line 'Three lenses, working together as one zoom.' at 13.25 s (pause about 1.15 s); one continuous 0.5x -> 5x preview zoom (1.35 s) and slower swaps (0.95 / 0.6 / 1.0 s); the viewfinder readout switches per lens with a fade (no digits changing every frame); a lens vignette in the viewfinder; the lens glow gated smoothly; the rims fade out before 'Swap.'; the glass fades past 62 deg; the tag roll hides its swap; the cards no longer float (text snapped to pixels); the set slides in from the right at the loop (it jumped in at mid-frame); the wedges open in-out.
Builder, draft 2 (9 Dec, run 48228647861, real voice; the cap): DRAFT: FAIL 95376fa2. PACE: pauses 0.64 / 0.70 / 1.36 (payoff) / 1.22 s: the last pause is 0.02 s over 1.2 s (the payoff allowance is used by the 1.36 s pause); sentences 2.94 / 4.00 / 2.86 / 3.87 / 3.07 words/s, 38 words in 15.6 s = 2.44 overall; ENDING PASS (1.5 s). FLICKER: one-frame flicker (A B A) 6.20 s (5.2, the viewfinder readout's fade at the zoom-out) and 13.03-13.07 s (5.9, the start of the sideways push); one-frame jumps: none. N14, N7 pass; N5 WARN 0.06; N4 WARN 50 %. HELD at the cap: no 3rd draft, no render; reported to the owner chat.

VISUAL GRADE: PASS 9 Dec stills r1 (owner chat, with fixes 1-3)
Builder, r3 fix-pack (9 Dec, prepared for a 3rd draft on the client's yes; NOT dispatched): (1) the viewfinder is the hero: x 2-98 %, y 29.8-75.2 % (45 % of the height), the street redrawn taller (skyline, road) so 0.5x / 1x / 5x are big image changes, the 5x clock centred and filling the frame; the phone below at 60 % of the width (bump lenses at about 71-88 % of the height), the caption line moved under the title (y 24.8 %); (2) the fold beat pushes the phone in and up (9.6-10.8 s with the real voice) until the opened body fills about 70 % of the width, the beam 6 px and bright, its 4 bounce points lighting one after another over 1.2 s with a tick each; (3) no counting readout (the 23 mm frame is gone; tags and cards read 13 / 24 / 120 mm). Plus: the last line at 13.15 s (pause about 1.05 s), a gentler zoom path (5x -> 1x on "Each lens", then 1x -> 0.5x on "ultra wide"), cards 52 % of the height. Local: stills SAFE ZONE ok, OVERLAP none, continuity 85 %, PREFLIGHT-ALL PASS; the local 30 fps FLICKER port is clean outside three declared moves (the fold push-in about 9.9-10.2 s, the sideways push about 12.7-13.1 s, the loop push about 16.4-16.7 s), where it reads A B A 4-15.
