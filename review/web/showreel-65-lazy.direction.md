# Direction card: showreel-65-lazy
Bar: design/premium-standard.md, design/owner-bar.md (Web), design/premium-kit.md (every object and move from scripts/kit/premium.js). Story and action: the client-approved week plan (design/week-plan-2026-12-09.md, Thu 10 web), built beat by beat. Reach rules (design/reach-audit-2026-12-09.md): one fault in frame 0 filling the frame, a change every 1.5-2 s, a send line at the end; skip 3 s target 45 % or under (read at 24 h).
Topic: `loading="lazy"` on images below the first screen (not a repeat: captions.json has no lazy reel; topic-bank W25-4 is the opposite story, lazy on the hero image, never built). Facts (read 9 Dec 2026): MDN img loading: lazy "defers loading the image until it reaches a calculated distance from the viewport, as defined by the browser"; web.dev browser-level lazy loading: Chrome 77, Edge 79, Firefox 75, Safari 15.4, "well supported across all the major browsers"; do not lazy-load the first screen's images. On screen the MB numbers are this demo page's own (0.3 MB a photo, 40 photos = 12.0 MB; after the fix 10 photos = 3.0 MB, -75 %), never a general claim. The voice says "every major browser" (web.dev's words). Fern & Field is invented; no real brand or browser name on screen.
Look: LIGHT day (rules-web 8: 9 Dec otp dark). Ground #efece6 with a warm lit pool and a soft vignette; ONE accent violet #5b3ef0 (hue about 250: 155 degrees from 64-otp's 95); red #c0313a only on the fault (text contrast 4.5:1 measured).

Times below are from the stills' simulated voice (the draft re-cuts them to the real voice by the scene's anchors; the preflight expects the real voice to end about 17.4 s).

MEASURABLE TARGETS:
a. Frame 0 (0.0 s): ONE hero = phone 286 css (53 % of the width, x 6-58 %, y 21.5-75 %) + data panel 148 css (x 61-88 %); together 83 % wide, SUBJECT FILL 65 %. The top photos are mid-wipe (pouring in), the meter reads 0.6 MB in black and races, the photo map fills row by row, headline "Why load all 40?" (100 px, "40" red), caption "Why does this page load" from 0.4 s.
b. Broken by 0.6 s: bug 1 at 0.55 s (3.8 MB, red; the unseen part of the map, below the screen's black window, flashes a red outline); bug 2 at 1.9 s (40 / 40 photos, 12.0 MB, a red ring pulse leaves the number; the phone's heat glow peaks; the battery drains red). HOOK BUG 0.55 / 1.90 s.
c. At once (3.1-6.3 s): headline "All 40, at once" (3.1 s), one light sweep across the panel on "download" (3.8 s, 0.8 s), "34 never seen" grows out of the unseen map on "before" (4.67-5.42 s, PK.growFrom, held to 8.1 s).
d. Fix (6.2-9.6 s): headline loading="lazy" (6.2 s); the code card `<img src="lamp.jpg" loading="lazy">` (396 x 112 css, 48 px mono at 1080, "lazy" in violet) grows out of the phone (6.27-7.07 s, PK.growFrom), held, one light sweep on "lazy" (7.3 s); it morphs into the "lazy" chip above the map on "further" (8.12-8.87 s, PK.morph); a violet pulse leaves the chip (8.9 s); the reload: the rows below the screen drain bottom-up to grey placeholders and the meter rolls 12.0 -> 1.8 MB, red -> violet, 40 -> 6 photos (8.87-9.62 s; declared).
e. Lazy (9.7-13.4 s): headline "Loads when near" (9.7 s); two calm scroll steps of one row (10.07 and 12.07 s, 0.75 s each, PK.EASE): the next row slides in as grey placeholders, then fills top-down over 0.75 s (from step + 0.45 s), then holds 0.8 s; the map window follows; the meter steps 1.8 -> 2.4 -> 3.0 MB; one light sweep on the phone on "each photo" (10.0 s).
f. Payoff (13.5-18.8 s): headline "3.0 MB, not 12" (13.5 s); "-75 % less data" grows out of the meter (13.92-14.67 s), a panel sweep on "send" (14.8 s); the page scrolls back up two rows (15.47 s) and down one (17.07 s) with the meter still at 3.0 MB (no new download); a chip pulse; the voice's last line is the send line.
g. Loop (18.8-19.4 s, declared fast): the page returns to the top, photos and meter return to frame 0, chip and pill fade, the hook headline at 18.98 s; the last frame = frame 0.
h. Length 19.4 s (A1 limit 19.5); voice from 0.4 s, 47 words in 5 sentences (gap 0.6 s), preflight: ends about 17.4 s, 2.7 words/s overall; last word about 2.0 s before the end on the estimate (re-cut DUR after draft 1 to 1.2-1.5 s).
i. Type at 1080: headline 100 px Sora 800 (one line, y 13.3-20 %); meter 84 px; code 48 px; every label, name and price 36 px or more; captions 60 px on a dark pill, top at 76.9 %; nothing in the top 12 % / bottom 18 % or the right 120 px (SAFE ZONE ok).
j. Edges and craft: shutter 0.1, grain 1; phone in dark metal (PK.paint metal dark, xl radius), screen, paper panel and pills, dark screen code card: each with a 1 px top highlight, 2 px rim and a 2-layer shadow; no CSS blur on any outline; window.PK_PROBLEMS empty.

1. Hook: frame 0 is the fault already running: the shop page's photos pouring in while the meter races and the map of 40 photos fills far below the screen's window | Why: with the sound off a stranger sees data being spent on photos nobody is looking at, before reading a word.
2. Pacing curve: broken 0-3.1 s (fast: 40 photos in 2 s, two bugs), at once 3.1-6.2 s (a sweep, the "34 never seen" pill), fix 6.2-9.6 s (card, read, morph, reload), lazy 9.7-13.4 s (two calm steps: scroll 0.75 s, fill 0.75 s, hold 0.8 s), payoff 13.5-18.8 s, loop 18.8-19.4 s; the one held pause is the code card's read, 7.07-8.12 s | Why: the waste is quick and busy, the fix is slow and calm, so the contrast is felt.
3. Camera: held still for the whole reel (no push: the phone and the panel together fill 83 % of the width) | Why: the eye compares the page and the meter side by side; only the page scrolls.
4. Light and mood: a warm off-white pool; while broken the pool tints toward red and a red heat glow builds behind the phone (peak at 1.9 s); on the reload the heat cools and the pool tints violet | Why: W1 broken -> fix -> proof in one palette on a lit light ground.
5. Type motion: one headline a beat, the old slides up out (0.18 s) before the new rises in (0.25 s); the meter number is the story's number (12.0 red -> 3.0 violet) | Why: one thing to read at a time; the number changes on screen as the voice says it.
6. Transitions: no cuts; the card grows out of the phone and morphs into the chip; the pills grow out of the map and the meter; the reload is a bottom-up drain; scrolls are moves of the same page | Why: every object enters from something on screen (premium kit).
7. Sound moments: a whoosh and pouring ticks from 0 s, a hit on each bug (0.57, 1.92 s), a riser into the morph's snap and resolve (8.87 s), a swish as the rows drain, a swish per scroll step and a pop as each row fills, the loop swish | Why: the ear hears the flood, then one click and calm single fills.
8. Rewatch moment: 10.5-11.6 s, the next row slides into view grey and only then fills | Why: seeing a photo wait for you is the surprising part people send.
9. Payoff: "3.0 MB, not 12" and "-75 % less data", then the page scrolling up and down with the meter frozen at 3.0; the voice ends on "send this to your dev"; the post text carries the copyable line | Why: a concrete number and a fix to forward.
10. Lab: (a) KEYWORD JUMP: headline 100 px and the meter 84 px against 36 px labels (2.8x); under 180 px on purpose (client 7 Dec big-word patch), N4 waiver to ask as 63-tel / 64-otp | (b) STILL GAP: none over 1.5 s (STATIC STRETCH none, FLOW dead runs none) | (c) TICKS: a tick on every row fill, headline swap, bug, morph and scroll | (d) SOUND: hits 6.5 dB or less over the bed, bed .5 | (e) HUE: 250 vs 95 (otp), 155 degrees.

Declared fast moves (FLICKER): the pouring 0-2.1 s (40 small wipes), the reload drain 8.87-9.62 s, the loop 18.8-19.4 s.

Ledger rows (design/learning-ledger.md, web):
L-W30-1: not taken: 2.0+ moving at once is the opposite of the calm brief; one change at a time after 2.1 s; no gap over 1.5 s (dead runs none)
L-W30-2: kit moves 0.75-0.8 s with 0.8 s holds (client 9 Dec: details too fast; premium-kit replaces the 0.33-0.45 s median for detail moves); headline swaps 0.18 + 0.25 s
L-W30-3: 0 cuts; camera held
L-W30-4: every change caused by its word: card on "Add", chip on "further", scroll on "each photo", pill on "supports"
L-W30-5: captions one line, 60 px at y 76.9 %; the code card 2 lines, "lazy" lit
L-W30-6: headline 100 px, meter 84 px against 36 px labels (2.8x); under 180 px on purpose, N4 waiver to ask
L-W30-7: hero 83 % wide (phone 53 %), centre y 48 %; SAFE ZONE ok
L-W30-8: light ground #efece6 with a lit pool, ONE accent #5b3ef0; the phone in dark metal with a top highlight, rim and 2-layer shadow; a different ground from 64-otp (light vs black)
L-W30-9: cues on their picture events (draft N14 reports)
L-W30-10: voice about 0.4-17.4 s of 19.4 s (88 %, over the band because five full sentences; CLEAR script wins); last word re-cut to 1.2-1.5 s after draft 1
L-W30-11: one fix; broken in action at frame 0, the answer by 6.3 s (week plan order; A2 not taken this reel, the plan wins); 19.4 s; last frame = frame 0
L-W30-12: n/a: read after posting
L-W27-1: as W30-1
L-W27-2: one curve (PK.EASE cubic-bezier(.22,.8,.24,1)) in, in-out out
L-W27-3: not taken: cuts (0 cuts)
L-W27-4: not taken: fade to dark; the loop returns to frame 0
L-W27-5: one mono tag row (DOWNLOAD, 36 px) on the panel; "lazy" chip mono
L-W27-6: not taken: a 180-220 px top-left headline (client 7 Dec); one-line centred 100 px headline that changes per beat
L-W27-7: phone 53 %, hero 83 % (hero rule)
L-W27-8: light ground + one dark phone + ONE violet accent
L-W27-9: hits 6.5 dB or less over the bed
L-W27-10: as W30-10
L-W27-11: not taken: no slowed moment (the calm scroll steps carry it)
L-W27-12: n/a

STILLS CHECK: APPROVED (builder, 2026-12-09): review/web/showreel-65-lazy.stills.jpg and review/web/showreel-65-lazy.detail.jpg against targets a-j: frame 0 pouring and racing, bugs 0.55 / 1.90 s, card grows from the phone and morphs to the chip, reload drain, two calm scroll steps with grey placeholders filling, 3.0 MB / -75 %, loop = frame 0; SAFE ZONE ok, OVERLAP none, BAND clear, FLOW cuts 0, dead runs none, PK_PROBLEMS empty. Waiting for the owner chat's CLEAR, VISUAL GRADE and DETAIL STILLS approval before draft 1.
