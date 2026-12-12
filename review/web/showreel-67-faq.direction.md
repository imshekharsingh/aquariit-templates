# Direction card: showreel-67-faq
GO: owner chat, 2026-12-11 ("OK, build. Strong hero: big, clear, the problem visible on frame 0. ... Make 'you lose your place' visible: the wanted question slides out of the bottom, and the scroll thumb visibly shrinks.")
Bar: design/premium-bar-69.md (points 1-81), design/ground-rules.md, premium-standard.md "Floor (lazy-v3)": slate ground, sand hero material,
terracotta #b35f48 only on the fault, focus blue #5d98f0 only on the fix, headline top left, caption in its own band. Bar to beat: posted web 65-lazy-v3 (design/anchor-lazy-v3.md).
One-line point (cold-viewer test, point 73): "Help-page answers all stay open and push the question you want out of sight; giving every <details> the same name lets only one open at a time, with no JavaScript."

## Hero object (points 75-78)
A help card 452 x 414 css (84 % of the frame wide) on the slate ground: a header ("Help · Questions" and an "n OPEN" count pill), five sand question
rows (44 px, lit top bevel, inner lower shade, two-layer shadow, a chevron that turns as the answer opens), dark inset answer panels that unfold out of
their row, a scroll track whose thumb shrinks as the list runs past the card's fold (a soft fade at the fold). Fingertip with a nail highlight and a
press ripple; each tapped row dips 2 px and its shadow tightens.

## Script and shot table (points 70-74; the reviewer checks it on the draft)
| line | shot (framing) | CAUSE | TRAVEL | REACTION |
|---|---|---|---|---|
| 1 "Each answer you open here stays open." | the card at z 1.0, top at y 304 | the finger is down on row 2 at frame 0 (row 1 already open); taps row 3 at 1.6 s | the finger glides row to row with a small lift; each answer unfolds out of its row | rows below slide down; the count steps 1 -> 2 -> 3 in terracotta; the thumb shrinks; the card rim lights on "stays" |
| 2 "Open a few, and you lose your place." | eased to z 0.97, lower (toward the fold) | the finger opens row 4 on "few" | its answer unfolds and pushes the list down | "Can I return it?" turns terracotta, lights and slides out under the fold on "lose"; the thumb shrinks again; "Lost your place." |
| 3 "Give each details tag the same name." | back to z 0.93, the whole card and its header | the title lifts away, the code pill flows out of the count badge | `<details>` types on "details", ` name="faq"` types in blue on "name" | a blue "faq" tag flies from name="faq" into each row, lowest first; each row kicks and lights on arrival; a resolve chord on the last |
| 4 "Now opening one answer closes the last one." | back to z 1.0 in the pause before | "Now": the stale answers fold one after another; the wanted row slides back up | "opening": the finger opens "Can I return it?"; a blue pulse runs up the tag column | the first answer folds as the pulse reaches it, on "closes"; the count pill turns blue "1 OPEN", the thumb fills the track |
| 5 "The browser does it for you, with no JavaScript." | eased to z 0.95, slow creep in | two more taps (rows 2 and 3) | each time a pulse runs to the open row | that row folds on arrival; "No JavaScript." in blue; the card rim lights on "JavaScript" |
| loop 17.6-18.2 | back to the frame-0 framing | the code backspaces into the badge, the tags shrink into their rows | the first answer unfolds again, the finger comes down on row 2 | last frame = frame 0 |

1. Hook: frame 0: one answer open, the finger pressing row 2 (its answer starts to unfold), "Why all open?" top left (58 / 94 px), a second open at 1.6 s | Why: the fault is already happening (A7, point 7)
2. Pacing curve: a change every 1.0-1.8 s: taps at 0 / 1.6 s, the open on "few", Q5 out on "lose", code pill, typing, 5 tag flights, folds, the pulse on "closes", two taps and pulses in line 5 | Why: the 1.5-2 s reach rule
3. Camera: one connected scene, 5 framings (1.0, 0.97 low, 0.93, 1.0, 0.95 -> 0.985), each move 0.7-0.75 s in a pause (never on top of a fold), card top never above y 304, foot never under the band | Why: point 2 and point 48
4. Light and mood: slate ground with a warm sand pool under the card while broken, cooling to a faint blue pool after the fix | Why: the light follows the fix (point 6)
5. Type motion: headline swaps one at a time (old out 0.2 s, new in 0.34 s), keyword line 94 px (188 px at 1080), terracotta while broken, #8db9fa after; captions word by word | Why: points 37, 44, 50
6. Transitions: shared element only: the code pill out of the badge, tags out of the code, answers out of their rows, the loop morph; no cuts | Why: points 15, 47, 79
7. Sound moments: a low hit at frame 0, a pop at 1.65 s, a soft swish on each unfold or fold, touch on each tap, a move under the camera, a swish on the tag flight and a resolve chord on the last landing, a swish and pop on each pulse; loud impacts compressed, ticks off, nothing on the last word | Why: point 8, N14 lessons (few clean hits)
8. Rewatch moment: the five tags flying into the rows one by one, then the pulse folding the last answer as the new one opens
9. Payoff: `<details name="faq">` on the card's header from line 3 to the loop (3 s+ on screen, copyable), and the one-open behaviour shown three times | Why: one copyable line (rule 4), a fix to send

## ART DIRECTION PASS (grader on Opus, 12 Dec 2026, ground rule 10; studio-art-director v3, beside Ref 42 = 9, Ref 43 = 9, lazy-v3 = 8)
Basis: Plan 3 (draft #3 plan in the review file: the card morphs into a phone page that scrolls the wanted question away, then back into the card). LOCKED 1-8 are kept as written. Lessons from 68-enterkey (12 Dec): its client said "minimal detailing, minimal animation, no colour choices, no coming alive, no flowing and going out, edges barely finished". Every line below answers one of those six, and the stills and the draft are graded on all six beside Ref 42 frames (review/refs/ref-42/full-*.jpg).

LOOK DIAGNOSIS (draft #2 against Ref 42): one sand card on a neutral slate for 19 s. The frame's colour is beige + grey + black, with no light on the ground and no single coloured object. Ref 42 shows one saturated hero per beat on a hued, lit ground, and every line is a new composition (the old group leaves while the next arrives).

PALETTE (hex; measured on the stills):
- Ground: slate-blue vertical gradient, top #151a27 -> bottom #0a0d17 (hue about 225; keep H5 under .035, as 68-enterkey found #141a2b too strong). Kit PL.ground ON (the 12 Dec kit ground is band-free).
- Light pool behind the hero: radius 50 % of the width, peak +20 % L. Broken (0 to the fix at line 4 "Now"): terracotta #b35f48 at .30. A ground pixel 80 px outside the card edge, level with its centre, reads about #2a2030 or warmer. On "Now" (line 4 onset) a 0.5 s crossfade to blue #5d98f0 at .30, and the same pixel reads about #1c2a45. It stays blue to the loop, which fades it back to terracotta in its last 0.6 s.
- Hero material: sand rows #ead9bb -> #dcc59f (top-lit), card body #1d2331 with a 2 px top-lit hairline (+10 L). Answer panels inset #141925 with 26 px warm-white #f4efe8 text.
- Lead blue #5d98f0 (code, tags, pulse, count badge after, the pool after). Alert terracotta #b35f48 (count badge while broken, the scroll thumb, the lost question, the "?"). Support sand.
- Warm key light from the top-left (+12 L top edges on rows and card); a cool rim 2 px #a8c8ff at 20 % on the card's right edge; a contact shadow 4 css px tight plus the PL.card soft shadow.

THE ONE COLOUR MOMENT: "Can I return it?" is the colour hero of the problem. On "your question" (line 2) its row turns terracotta-lit (top #c9765c -> bottom #9e4f3a, warm-white label), and the other rows' sand dims to about 70 % (the sand body is never darkened below H4 0.60; check with harmony.py). It is the row that slides out of sight. On "opening" (line 4) the same row comes back and turns blue-lit (top #7fb0f7 -> bottom #4f89e4, ink #0a1424) on the frame its answer opens: one row carries the whole story, terracotta lost -> blue found.

HERO AND DETAIL (6+ drawn details): the card has a header with "Help · Questions" and a count pill, rows with a chevron that turns, a 1 px seam under each row, answer panels with an inner top shade, a scroll track and thumb, and a status bar and home bar when it becomes a phone. The hand has a thumb, knuckle lines and a nail highlight. Every row cap gets a 2 px top-lit hairline; no grey or soft edges anywhere.

COMPOSITIONS PER LINE (each line its own picture; the old group leaves as the next arrives; no cuts):
1. 0-3.2 s, card at 1.0 (top y 304, 84-89 % wide): the hook, one answer open, the hand opening a second. Count pill terracotta 1 -> 2 (SC.downgrade on the number). The pool is terracotta.
2. 3.2-6.9 s, the PHONE PAGE: on "growing" the card's corners round into a phone body and a status bar and home bar grow out (shared-element morph 0.7 s, ease in-out). The page runs below the glass. The thumb swipes up and the page scrolls with momentum (0.9 s) while the scroll thumb shrinks to a terracotta sliver. "Can I return it?" (terracotta-lit) slides out under the glass on "slides", and a terracotta "?" marks where it went (PL.arrive ring on the "?" landing).
3. 6.9-10.0 s, back to the CARD with the code: the phone shrinks back into the card in the pause (reverse morph). The title lifts away and the code pill flows out of the count badge (PL.travel), with `<details name="faq">` typed at 44 px+ mono on a PL.card, "faq" in blue as it is said. Blue tags fly from name="faq" into the rows (SC.deal, accelerating, lowest row first), and each row kicks (SC.press) and its top edge lights blue on landing.
4. 10.0-13.5 s, THE FIX: on "Now" the pool crossfades to blue. The stale answers fold one after another and the wanted row slides back in; on "opening" it turns blue-lit and opens; a blue pulse runs up the tag column and the last open answer folds on "closes". The count pill turns blue "1 OPEN" (SC.downgrade: the 3 struck, the 1 springs in). The thumb fills the track. PL.burst on the wanted row (one of the two burst beats).
5. 13.5-16.5 s, PROOF: SC.spot on the wanted row (everything else dims to 35 %, the row lifts 12 px). Two quick taps show one-open twice with the pulse; "No JavaScript." in blue; the card rim lights on "JavaScript".
loop 16.5-18.2 s: the code backspaces into the badge, the tags shrink into their rows, the pool fades to terracotta, the frame returns to frame 0.

Kit PL: card (help card, code pill, phone body), ground (slate-blue + the moving pool), type scale (display 110 px headline -> 220 at 1080, label 34 px rows, code 44 px, caption), word captions (all lines, key words "stays", "slides", "name", "closes", "JavaScript" in their colour), arrival ring (the "?" landing, every tag landing, the count pill), travel (code pill out of the badge, tags into the rows), idle (tags and badge between beats, the caret in the code), into-next (card -> phone -> card morphs). Nothing left out.
Kit SC: deal (the four tags at 7.6-8.6 s), downgrade (count 2 -> 3 at 1.6 s in terracotta, 3 -> 1 at 11.8 s in blue), press (each tag landing), spot (the wanted row at 13.5 s), rowEmbed (the long page's rows lay flat as the phone page builds on "growing", 3.4 s).

TARGETS (measurable):
- Hero 84-89 % wide, centre y 40-55 %, the largest area in every frame.
- Blue covers 5-15 % of the frame at 11.8 s (row, pool, badge, tags).
- Terracotta covers 3-8 % at 5.0 s (row, thumb, pool).
- The three beat stills at 270 px (2.0 s broken, 5.0 s lost, 12.0 s found) read as three moods.
- HARMONY passes on every still with no waiver (H4 0.60+, H6 0.10+).
- No hold over 1.2 s outside the loop.
- Each line a new composition (the 3 fps sheet shows 4+ distinct pictures).
- Edges 2 px / 1 px only.

STYLE FRAME (to make before the stills): 12.0 s, the found row blue-lit with its answer open, the blue pool behind the card, the code pill on top, the count "1 OPEN" in blue, the caption "closes the last one." Score it beside Ref 42 full-23.60s.jpg at 360 px; it must sit at that level (8/10+) before any build continues.
STATUS: builder started 12 Dec (client approved $10-15, cap $15); stills + style frame pushed for the grader (branch claude/web-67-faq-d3). Kit use per piece and the reasons for PL.into / PL.rings left out: review/web/showreel-67-faq.md "Draft #3 build".
POSITION NOTES (builder): rows are 4 at 32 px bold (the card's "label 34 px" is 34 px at 1080 = 17 css px, far below the owner chat's 34 css px+ rule, so rows use 32 css px = 64 px at 1080); the card is 452 x 410 css (84 % wide) from y 302, the caption pill (PL.captions) at 78 % of the height.
