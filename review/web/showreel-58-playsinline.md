# Review: showreel-58-playsinline (web, postOn 2026-12-03 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: the video jumps to full screen when you tap play on an iPhone. Not made before (no playsinline in captions.json or the 50 web posts). One fix: add playsinline to the video tag.
Facts (primary source, read 1 and 3 Dec 2026): WebKit blog "New video policies for iOS": "<video> elements without playsinline attributes will continue to require fullscreen mode for playback on iPhone." MDN video: playsinline plays the video inline, within the element's playback area. The reel says "on an iPhone" and never claims it for other browsers; the caption notes autoplaying muted clips are a separate rule.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run and preflight-all of 3 Dec):
1. Topic: PASS: every phone user has met a video that takes over the page; not made before; rulebook A1-A7 pass; owner's standing go 2 Dec
2. Frame 0: PASS: SUBJECT FILL: 42% at frame 0; HOOK: clear of the subject; the page and its video card are on screen, the tap lands at 0.25 s
3. Safe zone: PASS: SAFE ZONE: ok
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR ok (the duration chip over the picture was removed)
5. Motion: PASS: STATIC STRETCH: none (least change 0.2 at 10 s, median 1.8)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS (to be confirmed on the Draft run's real voice): 47 words, 6 sentences, reel 18 s
8. Sound: PASS (Draft run): every cue 120 ms before its frame; ELEMENT SOUND 57 of 57
9. Payoff: PASS: the last 3 s hold the page with the video playing in its card, PAGE STAYS and TAKEOVERS 0 in violet, the code card with playsinline above
10. Facts: PASS: WebKit blog and MDN, read 1 Dec 2026, cited in captions.json and the config
11. Post data: PASS: captions.json entry (web, postOn 2026-12-03, postAt 14:00, concept, cover, experiment, palette, style record, hidden until CRITIC: READY); 7 keywords, 5 hashtags, two sources
12. Review file: PASS: items 1 to 11 read PASS
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the card morph in, the word glide, the page swap)
15. Dead runs: PASS on the draft (checked there)
16. Continuity: PASS: FLOW: continuity 42% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 57 of 57 animated elements have a cue (100%): ok

References used (design/references.md): R-ref 27 Nov 2026: focus, structure, reason (one lit subject per beat, every swap on a spoken word).

STORY GATE: owner's standing go 2 Dec 2026 (topic, full voice script and storyline sent to the owner chat 3 Dec, the builder carries on).
Owner bar (design/owner-bar.md) on the local stills (review/web/showreel-58-playsinline.stills.png, our own frames at 12 moments):
1 PASS (standing go) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences) | 4 PENDING (real voice length, at the draft) | 5 PENDING (listen: "playsinline", "iPhone") | 6 PASS (FULLSCREEN on screen with "full screen", playsinline typed as it is said)
7 PASS (the takeover at 0.25 s, "full screen?" in red at 124 px on 1080) | 8 PASS (one fix, 17-18 s) | 9 PASS (one thing changes per beat on its spoken word) | 10 PASS (page gone against page staying, TAKEOVERS red against violet 0) | 11 PASS (a feed page with a real video frame, a player with Done and a progress bar) | 12 MISS-in-part (the phone is the gold 504 x 446 frame, the same as the gold reel)
13 PASS (neutral black, violet fix, red bug, violet-magenta video frame; DEMO and HUE pass against 105, 235, 25) | 14 MISS-warn (FULLSCREEN is 68 css px = 136 on 1080, the hook's red line 124: under 180, the width of 472 px does not allow more; owner-bar says even gold misses) | 15 PENDING (draft) | 16 PASS on stills | 17 PENDING (draft sound timing) | 18 PASS (OVERLAP none, SAFE ZONE ok) | 19 PENDING (reviewer) | 20 PASS (the video plays and the page stays through the last 3 s)

PREMIUM: pending the reviewer.

DRAFT GATE: PASS 215909ef (Draft run 46996605814, 3 Dec: all checks PASS; warns FOCUS, FLICKER (10.37 s), N5 (high ticks), N4 (keyword under 180 px); N7 median move 0.35 s; N14 median hit offset -28 ms on the 30 fps draft, level inside the rule). Reviewer sign: PENDING
