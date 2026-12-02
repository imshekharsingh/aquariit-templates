# Review: showreel-57-inputzoom (web, postOn 2026-12-03 postAt 14:00 IST; the first web reel on the new studio bar, hidden until CRITIC: READY)

Topic: the page zooms in when you tap a text box on an iPhone. Not made before (showreel-43-tapzoom is the double-tap zoom, a different bug; showreel-27-keyboard is the number pad). One fix: font-size of 16px or more on the input.
Facts (primary source, read 2 Dec 2026): WebKit's own source, Source/WebKit/UIProcess/ios/WKWebViewIOS.mm, -_zoomToFocusRect: `const double webViewStandardFontSize = 16; scale = clampTo<double>(webViewStandardFontSize / fontSize, minimumScale, maximumScale);` then `minimumRelativeScaleChangeToRevealFocusedElement = 0.1` (a change under 10% is skipped). So 12 px text zooms to 133%, 14 px to 114%, 15 px not at all, 16 px or more never. The story card's "135%" and "any text under sixteen" were corrected (owner ok 2 Dec): the reel says "can make the browser zoom in", shows 12 px and 133%. The page is drawn at 1.4 screen px per CSS px (a 360 px wide phone in a 504 px window). Invented brand: Lumo.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run and the Draft run 46874331578 of 2 Dec):
1. Topic: PASS: every phone user has seen a page jump when a text box is tapped; not made before (tapzoom 43 is the double-tap zoom, keyboard 27 the number pad); rulebook rules 1, 2, 6 and A1-A7 pass; owner go 2 Dec
2. Frame 0: PASS: SUBJECT FILL: 59% at frame 0; HOOK: clear of the subject (the readout line carries the hook mark; the huge word is laid over the page banner on purpose, owner chat 2 Dec); the real Lumo sign-in page fills the frame, the tap lands at 0.25 s
3. Safe zone: PASS: SAFE ZONE: ok (stills run and Draft run)
4. No overlap: PASS: OVERLAP: none; BAND: clear (the 0.5 s OVERLAP check on 12 stills and the Draft run; the huge word lies over the page banner, which holds no text)
5. Motion: PASS: STATIC STRETCH: none (least change 1.1 at 12 s, median 2.7); Draft DEAD: no stretch over 1.5 s
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line; every line shown and finished (26 px, 5 words a line)
7. Voice: PASS: PREFLIGHT voice: 59 words, 4 sentences, the Draft run's real voice ends 17.3 s at speed 1.0 (reel 18 s, voice must end by 17.4 s): fits; Draft PACE: 59 words in 17.8 s = 3.31 words/s, sentence 1 at 4.19/s, the last six-word line quick (warning only); voice speed 0.97 (owner chat: slow if pace needs it); PRONUNCIATION in the Draft run: no unchecked words
8. Sound: PASS: Draft SOUND and LOUD: -14 LUFS, true peak under -1 dBTP; LAB sound offset -4 ms, hits +6.2 dB over the bed, effects -9.2 dB against the voice
9. Payoff: PASS: the last 3 s hold 0% at 118 px in lime green, the page at 60% and the opaque card with input { font-size: 16px; }
10. Facts: PASS: WebKit source WKWebViewIOS.mm (zoom = 16 / text size, skipped under 10%), read 2 Dec 2026; the captions.json entry and this file cite it; npm run check passes
11. Post data: PASS: captions.json entry (web, postOn 2026-12-03, postAt 14:00, concept, cover, experiment, palette, style record, hidden until CRITIC: READY); 7 keywords, 5 hashtags, one source
12. Review file: PASS: items 1 to 11 above read PASS; the gates below are the 3-gate rule's story, stills and draft lines
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the card morph in, the card morph out)
15. Dead runs: PASS: FLOW: dead runs none
16. Continuity: PASS: FLOW: continuity 79% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 49 of 49 animated elements have a cue (100%): ok

References used (design/references.md): R-ref 27 Nov 2026: focus, structure, reason (step pill, one lit subject per beat).

STORY GATE: owner go 2 Dec 2026, through the owner chat (script, scene 1 zoom number, invented brand, 16 px check; then the 12 px / 133% correction and "can make the browser zoom in").
Owner bar (design/owner-bar.md) on the local stills (review/web/showreel-57-inputzoom.stills.jpg: our frames on the bottom row, gold tabwiggle on top; the system-map reference video is not in the repo):
1 PASS (go on file) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences, owner's own wording) | 4 PENDING (the real voice length, checked at the draft) | 5 PENDING (listen: "sixteen pixels", "iPhone") | 6 PASS (12 PX on screen when "smaller" is read, 133% with the rule, 16 PX with the code)
7 PASS (ZOOM at 118 px and the jump at 0.25 s) | 8 PASS (one fix, about 17-19 s) | 9 PASS (one lit subject per beat: the card dims the page to 20%, step pill kept) | 10 PASS (readout PAGE ZOOM 133% in the bug beats against EXTRA ZOOM +0% in lime green after the fix, page jumps against page still) | 11 PASS (a real sign-in page: brand, labels, two fields, a button; type in Open Sans) | 12 PASS (page 504 x 520 px, 59% of the frame at frame 0, the huge word 236 px at 1080)
13 PASS (teal-black ground hue 195 against the last web reel's 300, red bug, one lime green fix) | 14 PASS (118 CSS px = 236 px at 1080 on every beat) | 15 PENDING (measure on the draft) | 16 PASS on stills (FLOW dead runs none, static stretch none, least change 0.6) | 17 PENDING (draft sound timing) | 18 PASS (OVERLAP none, SAFE ZONE ok) | 19 PENDING (outside check) | 20 PASS (0% and the code card held big from 15 s)

v2 (owner chat review of the first stills, 2 Dec): the page is now the hero (504 x 520 px, 59% of the frame at frame 0) with the huge word laid over its empty banner on purpose (the stills HOOK check is carried by the pre-line, which is clear of the page); six different frames (the jump to 133% with cut edges, a macro close-up of the field text with a caliper, the big ruler card, code typed large over the dimmed page, the page tapped and still, the payoff); the +33% and AFTER chips and their tiny labels are gone, the pre-line carries the readout (PAGE ZOOM 133% live, EXTRA ZOOM +0% after the fix). Stills run: overlap none, safe zone ok, static stretch none, dead runs none, continuity 84%, element sound 100%.
STILLS GATE: signed (session_01AYvWRiaYARmdUN73cnspct, 2 Dec 2026). Outside check after one REDO; owner bar on the stills at phone size: 1 PASS | 2 PASS | 3 PASS | 4 PENDING (draft) | 5 PENDING (draft) | 6 PASS | 7 PASS | 8 PASS | 9 PASS | 10 PASS | 11 PASS | 12 PASS (code beat now 42 px in an opaque card) | 13 PASS | 14 PASS (about 236 px at 1080 on every beat) | 15 PENDING (draft) | 16 PENDING (draft) | 17 PENDING (draft) | 18 PASS (caliper, code beat and payoff card fixed; payoff card and page columns about 15 px apart, a draft note) | 19 PASS on stills (one bold choice: the page is the camera; the payoff frame is clean) | 20 PASS. Notes for the draft are on the direction card's STILLS CHECK line.
DRAFT GATE: PASS 83c02bf7 (Draft run 46881124736, 2 Dec, the 18 s version: real voice ends 15.9 s, 2.1 s tail; PACE (sentence 1 at 4.45 words/s), ENDING, EDGES, SPREAD, HUE, loudness, flicker, calm, dead, variety all PASS; warns: FOCUS (no coloured demo 0.3-2.3 s), FLICKER (one-frame pops at the huge-word swaps); LAB: keyword 204 px (4.7x), still gap 1.3 s, sound -9 ms, hits +5.8 dB over the bed, high ticks 0.17 a second). Reviewer sign: PENDING

References used (design/references.md): R-ref 27 Nov 2026: focus (one subject lit, the rest dimmed), structure (step pill 01 / 06 to 06 / 06), reason (every swap on a spoken word).

v3 (outside stills check REDO, 2 Dec): the caliper is a short bracket left of the text, inside the ring; the 16 PX code is 43 px, centred below the word on an opaque card; the payoff card is opaque, aligned to the page edges with an even lime green border, the whole address in the box; the caption key word is lime green only after the fix.

PREMIUM: animation 7.5/10 (builder, on the stills: t 0.3-1.5 the zoom jump with its ring, t 3.9 the macro close-up with the caliper bracket, t 8 the ruler slide, t 10.9 the typed line, t 13.5 the tapped page that stays still), cleanliness 8/10 (nothing cut, no text over text, the page and the card line up), premium 7.5/10 (one huge word a beat, lime on a teal-black ground, the page itself is the hero; the outside reviewer scores it next)
PREFLIGHT-ALL: PASS 83c02bf7 (showreel-57-inputzoom, 17 s)
