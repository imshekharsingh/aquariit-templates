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
