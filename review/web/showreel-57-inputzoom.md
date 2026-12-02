# Review: showreel-57-inputzoom (web, postOn 2026-12-03 postAt 14:00 IST; the first web reel on the new studio bar, hidden until CRITIC: READY)

Topic: the page zooms in when you tap a text box on an iPhone. Not made before (showreel-43-tapzoom is the double-tap zoom, a different bug; showreel-27-keyboard is the number pad). One fix: font-size of 16px or more on the input.
Facts (primary source, read 2 Dec 2026): WebKit's own source, Source/WebKit/UIProcess/ios/WKWebViewIOS.mm, -_zoomToFocusRect: `const double webViewStandardFontSize = 16; scale = clampTo<double>(webViewStandardFontSize / fontSize, minimumScale, maximumScale);` then `minimumRelativeScaleChangeToRevealFocusedElement = 0.1` (a change under 10% is skipped). So 12 px text zooms to 133%, 14 px to 114%, 15 px not at all, 16 px or more never. The story card's "135%" and "any text under sixteen" were corrected (owner ok 2 Dec): the reel says "can make the browser zoom in", shows 12 px and 133%. The page is drawn at 1.4 screen px per CSS px (a 360 px wide phone in a 504 px window). Invented brand: Lumo.

STORY GATE: owner go 2 Dec 2026, through the owner chat (script, scene 1 zoom number, invented brand, 16 px check; then the 12 px / 133% correction and "can make the browser zoom in").
Owner bar (design/owner-bar.md) on the local stills (review/web/showreel-57-inputzoom.stills.jpg: our frames on the bottom row, gold tabwiggle on top; the system-map reference video is not in the repo):
1 PASS (go on file) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences, owner's own wording) | 4 PENDING (the real voice length, checked at the draft) | 5 PENDING (listen: "sixteen pixels", "iPhone") | 6 PASS (12 PX on screen when "smaller" is read, 133% with the rule, 16 PX with the code)
7 PASS (ZOOM at 118 px and the jump at 0.25 s) | 8 PASS (one fix, about 17-19 s) | 9 PASS (one lit subject per beat: the card dims the page to 20%, step pill kept) | 10 PASS (+33% red against +0% amber chips, page jumps against page still) | 11 PASS (a real sign-in page: brand, labels, two fields, a button; type in Open Sans) | 12 PASS (page 504 px wide, 41% of the frame at frame 0, the huge word 236 px at 1080)
13 PASS (teal-black ground hue 195 against the last web reel's 300, red bug, one amber fix) | 14 PASS (118 CSS px = 236 px at 1080 on every beat) | 15 PENDING (measure on the draft) | 16 PASS on stills (FLOW dead runs none, static stretch none, least change 0.6) | 17 PENDING (draft sound timing) | 18 PASS (OVERLAP none, SAFE ZONE ok) | 19 PENDING (outside check) | 20 PASS (0% and the code card held big from 15 s)

STILLS GATE: PENDING (outside check)
DRAFT GATE: PENDING

References used (design/references.md): R-ref 27 Nov 2026: focus (one subject lit, the rest dimmed), structure (step pill 01 / 06 to 06 / 06), reason (every swap on a spoken word).
