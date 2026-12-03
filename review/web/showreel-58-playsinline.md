# Review: showreel-58-playsinline (web, postOn 2026-12-03 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: the video jumps to full screen when you tap play on an iPhone. Not made before (no playsinline in captions.json or the 50 web posts). One fix: add playsinline to the video tag.
Facts (primary source, read 1 and 3 Dec 2026): WebKit blog "New video policies for iOS": "<video> elements without playsinline attributes will continue to require fullscreen mode for playback on iPhone." MDN video: playsinline plays the video inline, within the element's playback area. The reel says "on an iPhone" and never claims it for other browsers; the caption notes autoplaying muted clips are a separate rule.

Mandatory Gate items (design/mandatory.md; evidence from the local stills run and preflight-all of 3 Dec):
1. Topic: PASS: every phone user has met a video that takes over the page; not made before; rulebook A1-A7 pass; owner's standing go 2 Dec
2. Frame 0: PASS: SUBJECT FILL: 42% at frame 0; HOOK: clear of the subject; the page and its video card are on screen, the tap lands at 0.25 s
3. Safe zone: PASS: SAFE ZONE: ok (stills run 3 Dec, 12 frames, hook, band, phone and code card inside x 60-960 at 1080)
4. No overlap: PASS: OVERLAP: none; BAND: clear; TEXT CLEAR ok (the duration chip over the picture was removed)
5. Motion: PASS: STATIC STRETCH: none (least change 0.2 at 10 s, median 1.8)
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice fits: 49 words, 7 sentences, reel 18 s (the Draft run's real voice rechecked after the 3 Dec wording change)
8. Sound: PASS (Draft run): every cue 120 ms before its frame; ELEMENT SOUND 57 of 57
9. Payoff: PASS: the last 3 s hold the page with the video playing in its card, PAGE STAYS and TAKEOVERS 0 in violet, the code card with playsinline above
10. Facts: PASS: WebKit blog and MDN, read 1 Dec 2026, cited in captions.json and the config
11. Post data: PASS: captions.json entry (web, postOn 2026-12-03, postAt 14:00, concept, cover, experiment, palette, style record, hidden until CRITIC: READY); 7 keywords, 5 hashtags, two sources
12. Review file: PASS: items 1 to 11 read PASS
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the card morph in, the word glide, the page swap)
15. Dead runs: PASS: FLOW: dead runs none (the closing hold is declared in window.HOLDS: the video plays on and the page stays); Draft DEAD: none
16. Continuity: PASS: FLOW: continuity 46% (web: 35% or more)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 56 of 56 animated elements have a cue (100%): ok

References used (design/references.md): R-ref 27 Nov 2026: focus, structure, reason (one lit subject per beat, every swap on a spoken word).

STORY GATE: owner's standing go 2 Dec 2026 (topic, full voice script and storyline sent to the owner chat 3 Dec, the builder carries on).
Owner bar (design/owner-bar.md) on the local stills (review/web/showreel-58-playsinline.stills.png, our own frames at 12 moments):
1 PASS (standing go) | 2 PASS (direction card line 10) | 3 PASS (full plain sentences) | 4 PENDING (real voice length, at the draft) | 5 PENDING (listen: "playsinline", "iPhone") | 6 PASS (FULLSCREEN on screen with "full screen", playsinline typed as it is said)
7 PASS (the takeover at 0.25 s, "full screen?" in red at 124 px on 1080) | 8 PASS (one fix, 17-18 s) | 9 PASS (one thing changes per beat on its spoken word) | 10 PASS (page gone against page staying, TAKEOVERS red against violet 0) | 11 PASS (a feed page with a real video frame, a player with Done and a progress bar) | 12 PASS-in-part (the phone is the gold 504 x 446 frame; the top zone is now filled by the 208 px keyword and the tag; the page type was raised to 26-28 px)
13 PASS (neutral black, violet fix, red bug, violet-magenta video frame; DEMO and HUE pass against 105, 235, 25) | 14 PASS-in-part (after the outside check's REDO: FULL SCREEN is one line of 92 css px Bebas Neue = 184 on 1080, red, on its spoken cue; the hook's red line stays 124 on 1080) | 15 PENDING (draft) | 16 PASS on stills | 17 PENDING (draft sound timing) | 18 PASS (OVERLAP none, SAFE ZONE ok) | 19 PENDING (reviewer) | 20 PASS (the video plays and the page stays through the last 3 s)

PREMIUM: animation 7/10 (builder, on the stills: t 0.25 the takeover with its ring, t 6 the FULL SCREEN beat, t 8.6 the typed word, t 12.5 the play in place), cleanliness 7.5/10 (t 6 the keyword and tag, t 11 the code card, nothing overlaps), premium 7/10 (t 1.9 the violet-magenta frame under black, t 17 the page staying); the outside reviewer scores it next


REDO 1 (outside stills check session_01AYvWRho3DPmWD6FMiazUrt, 3 Dec): fixed the empty code card (its first three lines are already in the card when "The fix" is said, only playsinline is typed, at 34 px), the keyword (FULL SCREEN 184 px on 1080, the tag under it at 20 px with a 96 px dashed gap), the page type (title 26 px, bar 28 px, the tiny views line removed). A new sheet is review/web/showreel-58-playsinline.stills.png.


DRAFT GATE: PASS 521a0168 (Draft run 47009921390, 3 Dec, commit 32f901a, the render-2 version: all checks PASS; warns FOCUS, FLICKER, N5 (high ticks), N4; N7 median move 0.33 s; N14 median hit offset -16 ms on the 30 fps draft, level inside the rule). Reviewer sign: PENDING (reviewer 2 after render 2)

## Reviewer (session_01AYvWRgbvTsdPG7c6Z2Eixs, 3 Dec 2026)
Judged on the FINAL MP4 (render 1, fetched from the app: 18.0 s, 1080x1920, 60 fps): frames every 0.5 s at phone size, the first second every 0.1 s, the glide at 10.2-10.6 s every 0.1 s, the last 3.5 s every 0.5 s (video card crop), Output QA and LAB lines from the render job, the draft file. No speech recogniser in this session, so "playsinline" was not judged by ear (rule 5 below).

Owner bar (Web):
1 PASS standing go 2 Dec | 2 PASS line 10 on the card | 3 PASS seven full sentences | 4 PASS last word ~16.0 s, picture held 2 s after it | 5 MISS-risk: the render's voice check heard "add place in line" for "playsinline" (9.3-10.0 s); "playsinline" is not in scripts/voice/say.json, so Kokoro guesses it; pin it (fix 2) | 6 PASS FULL SCREEN on "full screen" (6.0 s), playsinline typed as said (8.8-10 s), TAKEOVERS 0 on "plays in place" (11.5 s) | 7 PASS tap at 0.25 s, video takes the phone screen by 0.5 s, "Done" chip, TAKEOVERS 1 red at 0.6 s | 8 PASS one fix, 18 s | 9 PASS one lit change per beat | 10 PASS red 4 vs violet-on-green 0 under AFTER THE FIX (12-18 s) | 11 PASS feed page with header, real dusk frame, Done chip, progress bar, real tag | 12 PASS-in-part the phone is ~93 % wide but its page is one card tall (y 37-87 %); bottom 13 % empty (under the Instagram bar) | 13 PASS violet fix, red bug, black ground, the dusk frame is the subject | 14 MISS-in-part hook red line ~124 px; only FULL SCREEN (6.0-8.0 s) reaches 184 px (N4 0 % of 3 s windows; gold also misses) | 15 MISS from 15.0 s to the end the playing video's art slides left out of its card and a dark strip grows on the right edge (0 at 14.5 s, ~12 % of the card at 17.5 s): it looks broken, in the payoff | 16 PASS no idle stretch (DEAD none) | 17 PASS-in-part -14 LUFS, max 3 onsets/s; N5 no high ticks | 18 MISS-in-part 10.2-10.5 s the gliding playsinline chip passes over the code card's own playsinline and the caption lane (text over text for ~0.3 s, the FLICKER warn at 10.35 s) | 19 PASS-in-part a deliberate violet-dusk look, but the payoff frame is spoiled by the strip | 20 MISS-in-part the last 3 s hold the right state (PAGE STAYS, TAKEOVERS 0) but the strip is widest exactly there

First second (A7), real MP4: F1 yes (0.25 s tap, 0.4 s video grows, 0.6 s counter 1) | F2 yes (TAKEOVERS 1 by 0.6 s) | F3 yes-ish (the page header vanishes behind the video and a Done chip shows) | F4 no in the first second (largest word ~124 px, "full screen?" arrives ~1.3 s) | F5 yes (one phone, 8 words) | F6 yes ("Why does your video jump to full screen?") | F7 yes (2 takeovers by 2.6 s). 6 of 7, F1-F3 yes: PASS.

Questions: 0 safety PASS (invented app "Lumo", own art, no brands) | 0b aiLabel false is right (drawn graphics) | facts PASS: WebKit "New video policies for iOS" says video without playsinline requires fullscreen on iPhone; the reel says "on an iPhone" only, the caption keeps autoplay as a separate rule | Q53 PASS weakest prop: the feed page holds only one card (2-6 s) | Q54 PASS black ground, violet = fix, red = bug, green-violet chip = after, magenta dusk = the subject; no third accent | Q55 voice: iPhone said right; playsinline NOT verified by ear (ASR "place in line"; the z/s is close), see fix 2 | Q56 PASS no claims about viewers | Q57 PASS-in-part the card has beat times (line 2) but no explicit zone map; zones are used: top band code/hook/keyword, middle caption, phone; bottom 13 % empty | Q58 the HIGH upgrade below is in the fix list.

LAB (render job): keyword jump MISS (hook 124 px, FULL SCREEN 184 px only on its beat) | still gap PASS (<= 1.5 s) | ticks WARN (no high-band ticks; N5) | sound timing PASS (N14 -43 ms) | ground hue PASS. N7 PASS (median move 0.33 s).

PREMIUM: animation 7.5/10 (t 0.25-0.6 the takeover with its ring and the counter pop, t 8.8-10 the typing, t 12 the tap that plays in place), cleanliness 6.5/10 (t 15-18 the dark strip in the video card, t 10.3 the chip over text), premium 7/10 (t 1.9 the violet-magenta dusk under black is a real look; the payoff frame at t 17 is spoiled by the strip); weakest: t 15-18, the video art pans 160 px in a card with only ~40 px of slack, fix 1.

UPGRADES:
- HIGH (in the fix list): the payoff frame must be clean: the video keeps moving (slow pan + the 6 % push-in) without ever showing the card's ground (fix 1).
- MED: the hook's red line "full screen?" in Bebas Neue at 92 css px (184 on 1080) like the 6 s keyword, so frame 0 has a 180+ px word (rule 14, F4); only if the stills check shows no overlap with the phone top.
- MED: the glide chip (10.1-10.8 s) leaves the code card sideways, then drops onto the video right of the caption text, instead of crossing the caption lane.
- LOW: soft high ticks on the counter pops (N5).

REVIEWER STILLS: not signed (the strip at 15-18 s is a scene fault the stills sheet should have caught; the next reviewer signs after the fix)
REVIEWER DRAFT: not signed (same fault was in the draft)

CRITIC: NOT READY: from 15 s to the end the playing video slides out of its card and a dark strip grows on its right edge, right in the payoff. Detail: owner bar 15 and 20, question 2. EXACT FIX (one render): 1) scripts/explainer/playsinline.html line 761: the art pans -20 px a second for up to 8 s (160 px) at scale 1.3 with transform-origin 70 % 40 % (only ~40 px of slack on the right of a 444 px card). Change it to `cG.querySelector('.art svg').style.transform = 'translateX(' + (-15 * Math.min(tot, 8)).toFixed(2) + 'px) scale(1.3)'; cG.querySelector('.art svg').style.transformOrigin = '100% 40%';` (slack 133 px, pan at most 120 px); check the frame at 17.9 s shows no strip. 2) scripts/voice/say.json "words": add "playsinline": "[playsinline](/plˈAzɪnlˌIn/)" (plays-in-line), check it with scripts/voice/say.py and listen to 9.3-10.0 s on the draft. 3) (MED, same render if the stills check passes) the hook line and glide upgrades above. Re-run Draft, then render 2.
PREFLIGHT-ALL: FAIL OQA-VARIETY - 11 of 18 one-second frames look like frame 9 (61%; at most 60%, same shot = SSIM 0.65+): one subject fills the reel; change the subject or the view every few seconds
