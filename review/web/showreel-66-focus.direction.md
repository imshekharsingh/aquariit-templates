# Direction card: showreel-66-focus
GO: owner chat, 2026-12-11 ("OK, build. The hero reads at once: a shop button with a stuck ring, the problem visible on frame 0"; line 2 rewritten as asked; the touch reads as a press ripple and a 4 px dip; CLIENT D4 11 Dec: no hand, a press mark instead)
Bar: design/premium-bar-69.md (all 78 points), design/ground-rules.md, premium-standard.md "Floor (lazy-v3)": slate ground, sand hero material,
terracotta #b35f48 only on the fault, focus blue #5d98f0 only on the fix, headline top left, caption in its own band. Bar to beat: posted web 65-lazy-v3.
One-line point (cold-viewer test, point 73): "A site's button keeps a ring after every tap; deleting it strands keyboard users; :focus-visible keeps taps clean and Tab still gets the ring."

## Hero object (points 75-78)
A big sand "Add to bag" pill button, 408 x 124 css (76 % of the frame wide at frame 0), on a dark shop card (clay mug photo, name, $24, a size
select). Material: sand gradient with a lit top bevel, an inner lower shade, a soft two-layer contact shadow; it dips 4 px and its shadow tightens on
every press. Its ring: 8 px stroke 12 px out from the edge, drawn as a path (it can trace on and unwind), terracotta while it is the fault, focus blue
when Tab draws it. Touch (CLIENT D4, no hand): a slim press mark (ring with a centre dot) on the button's right end with a press ripple on every touch, clipped to the button. Tab key: a raised keycap with a 8 px
side, it dips 5 px on each press.

## Script and shot table (points 70-74; the reviewer checks it on the draft)
| line | shot (framing) | CAUSE | TRAVEL | REACTION |
|---|---|---|---|---|
| 1 "Tap any button, and a ring sticks around it." | close on the card, z 1.03 -> 1.07, card top pinned at y 302 | the press mark is down on the button at frame 0; taps again at 1.6 s | the mark lands and presses (4 px dip, ripple); from 0 s the card builds out of the button part by part (CLIENT D4) | the terracotta ring flashes on every tap and stays; TAPS / RING STUCK step |
| 2 "The site draws that ring when the button has focus, and a tap gives focus." | pull back to z 1.0 (card 86 %, code card 93 % of the width) | the code card grows out of the button's shadow (button:focus { outline: 4px solid; }) | "draws": a dot runs the dashed link from the outline line down to the ring; "tap": press mark -> button -> up to ":focus" -> back down | ring flashes on arrival; ":focus" lights terracotta; RING STUCK steps |
| 3 "Delete the ring, and keyboard users get lost." | pull back to z 0.88 (code card 86 % wide, the button and a row below) | "Delete": a strike runs through the outline line | the ring unwinds with the strike; the code card folds into a chip ("outline: none"), the Tab key unfolds out of it | each Tab press sends a "?" hopping mug -> size -> button, no ring anywhere; "Lost." |
| 4 "Change focus to focus visible." | slow push (+3.5 %) | "Change": the chip grows back into the code card (the key folds away), the strike retracts | "-visible" types in focus blue after ":focus"; a blue dot runs from it round the right of the code into the button's top edge | a light sweep crosses the button; the pool cools to blue |
| 5 "Taps stay clean, and Tab gets the ring." | back to z 0.88, creep +4 % | code folds to a ":focus-visible" chip, the key unfolds; a tap | the press mark lands (dip, ripple) | no ring, "no ring" mark; then 3 Tab presses walk a blue ring mug -> size -> button, each stop lifts on arrival; the ring breathes |
| loop 18.8-19.4 | back to the frame-0 framing | chip and key fold into the button | the ring turns terracotta, the press mark comes down | last frame = frame 0 |

1. Hook: frame 0 the fault is already on: the press mark down on a 408 px sand button with its terracotta ring (hairline and echo); "Why the ring?" top left (58 / 94 px), a second tap at 1.6 s | Why: a stranger sees the ring problem before reading a word (A7, point 7)
2. Pacing curve: a new change every 0.5-1.5 s: taps 0 / 1.6 s, code card on line 2, dot travels on "draws" and "tap", strike on "Delete", 3 key presses 0.5 s apart, typing on "visible", dot flight, 1 tap + 3 Tab hops in line 5 | Why: no 1 s span without a change (11 Dec 3 fps rule)
3. Camera: one connected scene, 5 framings: z 1.03 -> 1.07 (L1), 0.96 (L2), 0.82 (L3), +3.5 % push (L4), 0.82 + 6 % creep (L5), eased 0.7-0.8 s, card top never under y 302 | Why: each line its own framing (point 2) without leaving the button
4. Light and mood: slate ground #0a0c11 -> #1d232c pool under the card, warm sand pool (rgba 242,218,186,.10) while broken, cooling to a faint blue pool after "-visible" lands | Why: the light follows the fix (point 6), one lit subject
5. Type motion: headline swaps one at a time (old out 0.2 s up 10 px, new in 0.34 s from +14 px), keyword line 94 px (188 px at 1080), words in terracotta while broken, #8db9fa after; captions word by word at each onset | Why: points 37, 44, 50
6. Transitions: shared element only: code card out of the button, card -> chip -> card -> chip, key out of the chip and back, loop morph; no cuts | Why: everything enters from something on screen (point 15, 47)
7. Sound moments: touch on each tap, low hit on the frame-0 and 1.6 s bugs, swish on each dot travel, pop when the ring flashes, key ticks on each press, typing ticks, resolve chord when the dot lands in the button; cues near key words at micro level, nothing on the last word "ring" | Why: sound under every move (point 8) without masking words
8. Rewatch moment: the "?" hopping across a card with no ring on "keyboard users get lost", then the same three presses walking a blue ring in line 5 | Why: the before/after of the same Tab presses, side by side in time
9. Payoff: the code button:focus-visible { outline: 4px solid; } big on screen 2.5 s+, then as a chip under the card to the end while Tab walks the blue ring | Why: one copyable line (rule 4), a fix people send

STILLS CHECK: APPROVED (builder session_01AYvWRjaKYbt4LGWBbx5WV4, 2026-12-11): local stills at 12 moments match the card; SAFE ZONE ok, OVERLAP none, HOOK clear, dead runs none, ELEMENT SOUND 100 %; the owner chat approved the hero still and the plan.
