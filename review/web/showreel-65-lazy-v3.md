# Review: showreel-65-lazy-v3 (web; the 65-lazy picture rebuilt under ground rule 3 "cause, travel, reaction, every line"; post slot set by the owner chat)

Story, CLEAR script, voice and voice.at (0.4 / 4.39 / 7.48 / 11.09 / 15.08), caption text, facts, post text and sound bed are v2's
(review/web/showreel-65-lazy-v2.md). The picture and its sound sync are new. Scene scripts/explainer/lazy3.html, config scripts/explainer/lazy3.json,
direction card review/web/showreel-65-lazy-v3.direction.md (per-line cause / travel / reaction table against ref 27).
Why v3 (client, 10 Dec, on v2): "who says there's good motion in it? where's the detail?", "the bar you set is stupidly low".

## LOCKED (ground rule 1; carried from v2 where the meaning still applies, new picture lines marked v3)
1. CLEAR script, 5 full sentences, unchanged; voice and voice.at unchanged (owner chat 9 Dec).
2. Frame 0 shows the fault already happening: photos travelling into the page, the meter climbing in brick (reviewer 10 Dec).
3. Captions word by word at each spoken onset, key words in the lead; no word before it is spoken (client baseline, 10 Dec).
4. One hero number: the dial's MB reading; the lead marks the fix, brick marks the fault (owner chat 10 Dec, colour ruling).
5. Colour system web "Slate and focus blue" (design/colour-system.md 4); HARMONY passes with no waiver (ground rule 4).
6. The last frame equals frame 0 (reviewer 10 Dec).
7. Every object builds in from something on screen; the hero is alive from frame 0 (client 10 Dec).
8. No text within 6 px of anything; safe zone.
9. v3: every spoken line has a cause, a travel and a reaction (ground rule 3, client 10 Dec); fades, slides, recolours or scrolls alone fail.
10. v3: no CSS transform, 3D or will-change on the tall page layer or #hero (10 Dec runner mis-paint); the page moves by `top` in a clipped column.
11. v3: no sound on key words, on the last word "dev" or in the 0.3 s after it.

## Builder notes (10 Dec, v3 build)
- Reference: app ref 27, frames from run 48537770295 (strips 0-3, 3-6, 12-15 s) decoded with scripts/media/from-log.mjs. Patterns taken: the
  huge two-word headline top left per beat; one accent dot that travels along a drawn trail and the tile reacting when it arrives; dashed outlines
  for regions; a shared element travelling between states. Not taken: its look, products, copy or the shop layout (design/safety.md).
- Layout decisions and why: the phone's glass ends at the fold and the page sheet runs on below it, dimmed, so "photos you never see" is drawn
  rather than told; the dial replaces v2's panel and is the network side (every packet leaves its arc head, so the meter is visibly fed by what
  travels); the code card grows out of the dial (shared element) and sends its "lazy" token into the page; the browsers unfold out of the card and
  the card itself becomes the paper plane. The camera stays at 1.0: a 4 % push toward the fold moved the phone into the headline (HOOK) and the
  caption band (BAND) on the first stills, so it was dropped.
- Products: v2's drawn products (3+ details each) on sand tiles, reused as art; each now reacts on arrival (wipe in top-down, drop with overshoot,
  glint, arrival ring, screen bloom where it lands).
