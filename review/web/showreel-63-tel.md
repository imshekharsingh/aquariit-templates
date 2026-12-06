# Review: showreel-63-tel (web, postOn 2026-12-08 postAt 14:00 IST; hidden until CRITIC: READY)

Topic: a plumber's phone number written as plain text: a tap only selects "7946" and pops Copy, it never dials. One fix: wrap it in a link, <a href="tel:+442079460321">. design/topic-bank.md Tue 8 Dec (renamed 63).
Facts (primary sources, read 6 Dec 2026): MDN <a> (mdn/content): href "can use any URL scheme supported by browsers: Telephone numbers with tel: URLs"; "Cellular devices autodial the number". browser-compat-data html.elements.a.href: Chrome 1, Edge 12, Firefox 1, Safari 1 (mirrored on Android and iOS). The number 020 7946 0321 is in Ofcom's range kept for drama (020 7946 0xxx), so no real line is shown.
Pattern: app ref 37 only (design/refs-report-2026-12-06b.md); craft base 62-clamp (calm template). Look: light (rules-web 8: 7 Dec dark, 8 Dec light).
Safety (design/safety.md): 1 pass (pattern only; our card, our drawn tap, our colours; ref 37's frame next to ours on the sheet is not mistaken for theirs); 2-4 pass; 7 pass (invented firm "Brightwater Plumbing", no real brand); 8 pass (Google Fonts); 9 pass (MDN + BCD); 13 pass (no people, no hands: the tap is a thin ring); 15 pass (a save and a send).

Local stills v1 (6 Dec, simulated voice): SUBJECT FILL 44 %; HOOK BUG 0.30 / 0.70 s ok; SAFE ZONE ok; OVERLAP none; BAND clear; HOOK clear of the subject; TEXT FIT ok; SUBTITLES at least 52 px, at most 6 words; STATIC STRETCH none; FLOW cuts 0, dead runs none, continuity 63 %, strobes 0; ELEMENT SOUND 28 of 28 (100 %).
CALM PLAN v2 (scripts/qa/calm-check.mjs): BEATS 3 (broken, fix, payoff) | AT ONCE at most 2 | HOLD 1.5, 4.69, 7.76 s (loop exempt) | MOVES PER STEP 1, 1, 1, loop 2 | PASS

Mandatory Gate items (design/mandatory.md; evidence from the local stills run v2 of 6 Dec, simulated voice):
1. Topic: PASS: everyone has tapped a phone number on a small business page and got a text selection instead of a call; tel: not in captions.json before; one fix; A1-A7
2. Frame 0: PASS: SUBJECT FILL: 59% at frame 0; HOOK BUG first at 0.30 s, second at 0.70 s: ok; HOOK: clear of the subject; frame 0 = the card under "Why won't it call?", the number plain, nothing selected
3. Safe zone: PASS: SAFE ZONE: ok (stills v2, every 0.5 s: headline from y 13.3 %, the pushed number x 6-84 %, captions top 76.7 %, the sheet's words clipped at y 81.8 %; nothing in the right 120 px column)
4. No overlap: PASS: OVERLAP: none; BAND: clear (stills v2, 36 moments incl. the push, the sheet and the loop)
5. Motion: PASS: STATIC STRETCH: none (least change 0.2 at 15.5 s, median 1.9); window.HOLDS = the client's calm holds
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line
7. Voice: PASS: PREFLIGHT voice: 6 timed sentences, 41 words, voice ends about 15.2 s (reel 17.8 s, must end by 17.2 s), 3.4 words/s while speaking, 2.7 overall: fits; PRONUNCIATION: 0 overrides used; no unchecked words; the draft's real voice sets DUR
8. Sound: PASS: cues on both bugs, each tap, every headline swap, the push and its typing ticks, the sheet (resolve) and the loop; ELEMENT SOUND 50 of 50 (100%)
9. Payoff: PASS: "Make it a tel: link" with <a href="tel:+442079460321"> typed under the pushed number by 3.2 s; the call sheet at about 9 s; the last frame = frame 0
10. Facts: PASS: MDN <a> and browser-compat-data in the config sources
11. Post data: PASS: captions.json entry (web, postOn 2026-12-08, postAt 14:00, concept, cover, experiment web-calm-ref37, hidden until CRITIC: READY); 7 keywords, 5 hashtags, two sources
12. Review file: PASS: this file, items 1-11 and 14-18 PASS on stills v2; 13 waits for the render
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (declared: the push, the sheet up, the sheet down, the pull back)
15. Dead runs: PASS: FLOW: dead runs none (window.HOLDS: the three calm holds)
16. Continuity: PASS: FLOW: continuity 47% (web 35%+)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): PASS: ELEMENT SOUND: 50 of 50 animated elements have a cue (100%): ok

PREMIUM: animation 7/10 (builder: 0.25-0.7 s the tap grabs 7946 and the Copy bubble rises; 2.6-3.2 s the camera pushes onto the number while the photo folds, the digits turn into the link and the code types; about 8.8 s the call sheet slides up; weak: the 7.8 s payoff hold moves only by light), cleanliness 7.5/10 (one card, one headline, captions under it; the sheet is the only other surface), premium 7/10 (a white card on a warm light ground, one link-blue accent, a real-looking call sheet; weak: the tap drawing is simple); the outside reviewer scores it next
STILLS CHECK: APPROVED (session_01AYvWRiRctjzHvAhcUUzPv6, 2026-12-06): review/web/showreel-63-tel.stills.jpg v2: ref 37 next to ours per beat at 270 px; card 88 %, broken by 0.7 s (a, b), fix by 3.2 s (c), call sheet payoff (d), fill (e), calm plan PASS (f), last frame = frame 0 (g); SAFE ZONE ok, OVERLAP none, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 47 %

References used (design/references.md): app ref 37 (R-ref 6 Dec 2026 b): one component, its states as morphs of the same card, a mono counter, one big number in the card, broken vs fixed stacked.

## Builder, stills (6 Dec): one sheet, review/web/showreel-63-tel.stills.jpg (ref 37 frame next to ours per beat, 270 px; ref tiles taken from the 62-clamp sheet; ref times about ±4 s). Waiting for the owner chat's go or exact fixes before the draft. Expected gate waivers, as 62-clamp (one calm card): BULK, DEMO, VARIETY.

## Builder, stills v2 (6 Dec): owner chat (session_01AYvWRiRctjzHvAhcUUzPv6) round 1 done on the sheet: (1) beat 2 = the camera pushes in on the number (x1.4, 79 % of the width: the most that keeps clear of the right 120 px column) while the photo folds away, the digits turn into the link and <a href="tel:+442079460321"> types under it; the photo->panel morph and the big number are gone; (2) payoff = our drawn call sheet (number, Call pill) slides up over the lower half on one tap; the stacked proof is gone; (3) the next listing (grey bars, no text) fills the bottom, the zoomed card spans the width, the sheet covers 51-100 %; (4) light ground, link blue, the selection bubble, the hook and the loop kept. Voice line 4-5 now "one tap opens the call screen, number filled in. No copying, no typing." Local stills v2: SUBJECT FILL 59 %, HOOK BUG 0.30 / 0.70 s, SAFE ZONE ok, OVERLAP none, BAND clear, HOOK clear, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 47 % / strobes 0, ELEMENT SOUND 50 of 50. Waiting for the go.

BUILDER-SESSION: session_01AYvWRimFLfvqEe5dgLx9VL
STILLS CHECK: OWNER CHAT PASS (v2, 6 Dec)
GO: client via the owner chat (session_01AYvWRiv7tmZ9knZ21bUX4x, 6 Dec ~18:20 IST): ONE draft, ONE render, Output QA
WAIVED: LOOK BLACKBG BULK DEMO EDGES VARIETY (owner chat 6 Dec: light day, rules-web 8; white card and call sheet on a cream ground; the push-in on the number runs the card to the edges; calm holds)
DUR 17.0 s (from 17.8) before the one draft: the voice estimate ends about 15.4-15.9 s (sim span 13.5 s; 62-clamp's real voice ran about 3 % longer than its sim), so ENDING keeps 1.1-1.6 s and the span about 82 %.
Draft 1 (run 47652331975, main): FAIL 84ed841a only SPREAD (the lower third of the safe zone, y 59-82 %, 11 % empty on average against at most 10 %; worst 38 % at 6.0 s, the pushed-in hold: the gap between the zoomed card's bottom at about 61 % and the listing below). PASS: PACE (41 words in 13.6 s, 3.0 words/s), ENDING (last word 15.1 s, 1.9 s before 17.0 s), HUE 225, LOUD -14.0 LUFS / -2.7 dBTP, MUTE, POP, DEAD, CALM, VARIETY 47 %, VIBRANCY 2.8 %, STRAY, SOUND, N7 0.30 s. WARN: the waived LOOK checks, FLICKER 2.90-3.00 s (the push, draft-size, unblurred), FOCUS, N4 (0 % of windows with a 180 px word), N5 0.12 ticks/s, N14 hits +7.4 dB over the bed (draft reports only). Stopped as told (no second draft); reported to the owner chat.
Draft 2 prep (owner chat 6 Dec, option b: fix, do not waive SPREAD): the listing reflows up under the pushed-in card (16 px gap, the lower band filled from 6 % of the height under the card); the two hits 1.2 dB lower (g .28; N14 was +7.4 dB); DUR 16.6 s (ending about 1.5 s on draft 1's voice); the sheet's words clipped at the caption line (y 730 css) so the loop drop never crosses the last caption. Local stills: SAFE ZONE ok, OVERLAP none, BAND clear, FLOW cuts 0, continuity 49 %, ELEMENT SOUND 51 of 51; calm-check PASS.
Draft 2 (run 47653291185, main): DRAFT: PASS 6df3b1b3 (16.6 s). SPREAD 2 % (worst 25 %), ENDING 1.5 s (last word 15.1 s), PACE 3.0 w/s, HUE 225, LOUD -14.1 LUFS / -2.6 dBTP, EDGES PASS, VARIETY 41 %, CALM, DEAD, POP, MUTE, VIBRANCY 2.8 %, N7 0.33 s. WARN: the waived look checks, FLICKER 2.90-3.00 / 8.37 / 15.43 s (draft size, unblurred), FOCUS, N4, N5 0.06 ticks/s, N14 hits +7.8 dB over the median level (lowering the two hits raised it: the lab counts every onset, voice included, against a median that the quiet bed keeps low; bed 16 dB under the voice, rule 8-14; 61-selectall passed at 9 dB under). draft.md from the run's artifact.
Draft 3 prep (owner chat 6 Dec, option b, the last draft): bed gain .3 -> .5 (about +4.4 dB: from 16 to about 12 dB under the voice) for N14; nothing else changed.
PREFLIGHT-ALL: PASS e0e6e3d9 (showreel-63-tel, 18 s)
Draft 3 (run 47654247424, main, the last draft): DRAFT: PASS e0e6e3d9 (16.6 s). OWNERCHECK N14 PASS (median hit offset -8 ms; hits +5.6 dB over the median level; bed 13 dB under the voice), N7 PASS 0.33 s, N5 WARN 0.06 ticks/s. SPREAD 2 %, ENDING 1.5 s, PACE 3.0 w/s, HUE 225, LOUD -14.0 LUFS / -2.6 dBTP, EDGES, VARIETY 41 %, CALM, DEAD, POP, MUTE, VIBRANCY pass; WARN: the waived look checks, FLICKER (draft size, unblurred), FOCUS, N4. draft.md rebuilt from the run log (the artifact host was refused this time).
