# Review: showreel-63-tel (web, postOn 2026-12-08 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: a plumber's phone number written as plain text: a tap only selects "7946" and pops Copy, it never dials. One fix: wrap it in a link, <a href="tel:+442079460321">. design/topic-bank.md Tue 8 Dec (renamed 63).
Facts (primary sources, read 6 Dec 2026): MDN <a> (mdn/content): href "can use any URL scheme supported by browsers: Telephone numbers with tel: URLs"; "Cellular devices autodial the number". browser-compat-data html.elements.a.href: Chrome 1, Edge 12, Firefox 1, Safari 1 (mirrored on Android and iOS). The number 020 7946 0321 is in Ofcom's range kept for drama (020 7946 0xxx), so no real line is shown.
Pattern: app ref 37 only (design/refs-report-2026-12-06b.md); craft base 62-clamp (calm template). Look: light (rules-web 8: 7 Dec dark, 8 Dec light).
Safety (design/safety.md): 1 pass (pattern only; our card, our drawn tap, our colours; ref 37's frame next to ours on the sheet is not mistaken for theirs); 2-4 pass; 7 pass (invented firm "Brightwater Plumbing", no real brand); 8 pass (Google Fonts); 9 pass (MDN + BCD); 13 pass (no people, no hands: the tap is a thin ring); 15 pass (a save and a send).

Local stills v1 (6 Dec, simulated voice): SUBJECT FILL 44 %; HOOK BUG 0.30 / 0.70 s ok; SAFE ZONE ok; OVERLAP none; BAND clear; HOOK clear of the subject; TEXT FIT ok; SUBTITLES at least 52 px, at most 6 words; STATIC STRETCH none; FLOW cuts 0, dead runs none, continuity 63 %, strobes 0; ELEMENT SOUND 28 of 28 (100 %).
CALM PLAN v2 (scripts/qa/calm-check.mjs): BEATS 3 (broken, fix, payoff) | AT ONCE at most 2 | HOLD 1.5, 4.69, 7.76 s (loop exempt) | MOVES PER STEP 1, 1, 1, loop 2 | PASS

References used (design/references.md): app ref 37 (R-ref 6 Dec 2026 b): one component, its states as morphs of the same card, a mono counter, one big number in the card, broken vs fixed stacked.

## Builder, stills (6 Dec): one sheet, review/web/showreel-63-tel.stills.jpg (ref 37 frame next to ours per beat, 270 px; ref tiles taken from the 62-clamp sheet; ref times about ±4 s). Waiting for the owner chat's go or exact fixes before the draft. Expected gate waivers, as 62-clamp (one calm card): BULK, DEMO, VARIETY.

## Builder, stills v2 (6 Dec): owner chat (session_01AYvWRiRctjzHvAhcUUzPv6) round 1 done on the sheet: (1) beat 2 = the camera pushes in on the number (x1.4, 79 % of the width: the most that keeps clear of the right 120 px column) while the photo folds away, the digits turn into the link and <a href="tel:+442079460321"> types under it; the photo->panel morph and the big number are gone; (2) payoff = our drawn call sheet (number, Call pill) slides up over the lower half on one tap; the stacked proof is gone; (3) the next listing (grey bars, no text) fills the bottom, the zoomed card spans the width, the sheet covers 51-100 %; (4) light ground, link blue, the selection bubble, the hook and the loop kept. Voice line 4-5 now "one tap opens the call screen, number filled in. No copying, no typing." Local stills v2: SUBJECT FILL 59 %, HOOK BUG 0.30 / 0.70 s, SAFE ZONE ok, OVERLAP none, BAND clear, HOOK clear, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 47 % / strobes 0, ELEMENT SOUND 50 of 50. Waiting for the go.

BUILDER-SESSION: session_01AYvWRimFLfvqEe5dgLx9VL
STILLS CHECK: OWNER CHAT PASS (v2, 6 Dec)
HOLD: draft and render wait for the client's app approval or the owner chat's go (owner chat, 6 Dec)
