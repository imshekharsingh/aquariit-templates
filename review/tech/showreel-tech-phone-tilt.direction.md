# Direction card: showreel-tech-phone-tilt
GO: owner chat, 2026-12-11 ("OK, build, with 3 fixes inside the build"; weekend test the client revived on 11 Dec). Post Sat 12 Dec 14:00 IST.
Bar: design/ground-rules.md, design/premium-bar-69.md (points 1-78), design/premium-standard.md, design/rules-tech.md T-F, L2 (T1-T6), L3, A1-A8.
Reference: ref 29 (design/refs-report-2026-12-05.md); client favourite tech-mini-ports (a real object physically changes).
Scene: scripts/explainer/tech-phone-tilt.html (HTML seek scene, the kit blocks of tech-hdmi-price, one canvas for the world), config
scripts/explainer/tech-phone-tilt.json, capture noGpu.

## Story in one line
Your phone knows which way is up because a 2 mm chip inside holds a tiny weight on springs: gravity pulls it, plates feel the gap, the screen turns.
Facts: Analog Devices (Analog Dialogue), Murata (MEMS basic), Bosch BMA400 datasheet (2 x 2 x 0.95 mm), read 11 Dec 2026. Everything drawn by us,
generic: no brand, no real part marking. The movement inside is shown far larger than real (said in the post text).

## Look (T6: key differs from the last tech reel's brass #c9a476 by more than 40 degrees of hue)
- Ground #0e1114 -> #26303a, a cool key pool under the phone; key / lead #7fb0ff (cool blue, the chip and the gaps); alert / force amber #e0a352 (gravity only).
- Board navy #14203a -> #070c14 (draft 2: the teal board failed HARMONY H1) with gold copper #c9a466; package epoxy #3a3e44 -> #15171a; silicon plates #dfe6ef -> #7f8895; the mass dense dark metal #a9b3c2 -> #4a525e.
- Type: Sora 800 headline (one small line + one big word, 92 css px = 184 px at 1080), Sora 800 captions word by word at y 73 %.

## The camera (owner chat fix 3: one continuous move, no hard cuts; every move eased; declared as pushThrough)
frame 0 the phone mid-turn (40 deg) -> lands sideways 0.85 s -> slow push on "know" -> DIVE on "Inside" (1.35 s, log zoom 1.1 -> 42 x, the view turns
90 deg so the chip stands upright, the glass clears between 1.5 x and 4.5 x) -> package hold (2 mm line) -> lid lifts on "holding" -> PUSH into the die
(0.95 s, 42 -> 104 x) -> die hold with idle bob -> on "Tilt" the whole view turns 25 deg with the phone (inset top right turns with it) -> PULL BACK
out through the glass (1.3 s, ends on "turns") -> the phone turns upright and its picture turns to match -> LOOP: rolls to frame 0's 40 deg.

## The key moment (owner chat fix 1 and 2)
On "Tilt" the die view turns with the phone; on "gravity" an amber arrow grows straight DOWN on screen from the weight; on "pulls" the weight falls
74 units (30 % of its 250 width) along the sense axis with a damped overshoot (w 9, z .28) out of a dashed blue outline of its rest spot; the top
springs stretch, the bottom ones squash; the gap below each moving plate closes and lights blue. The weight is dense dark metal with a 12-unit side,
a soft shadow under it and a top highlight.

## Line by shot (point 74; draft 1 times; from draft 2 every line starts about 0.5-1.4 s earlier, pauses about 1.0 s, reel 18.4 s)
| voice words | time | shot | what the picture shows on the word |
|---|---|---|---|
| "Turn your phone sideways and the picture turns," | 0.3-2.5 | phone 40 -> 81 % wide | the phone rolls sideways (frame 0 already mid-turn, the photo still tilted = the problem); on "turns" the photo turns level and grows to fill |
| "but how does it know?" | 2.6-4.3 | slow push | a blue glow marks the chip's spot inside the glass on "know" |
| "Inside sits a chip" | 5.0-6.0 | DIVE | through the glass to the board; the package arrives 50 % wide, upright |
| "two millimetres wide," | 6.0-7.0 | package hold | a dimension line draws under it, "2 mm" |
| "holding a tiny weight on springs." | 7.0-9.5 | lid lifts, PUSH into the die | the weight lights with one sweep on "weight"; the four springs light in turn and the weight bobs on "springs" |
| "Tilt the phone," | 10.3-11.0 | die, the view turns 25 deg | the phone inset drops in at the top right and turns with the die |
| "and gravity pulls the weight to one side." | 11.0-13.8 | die hold | arrow DOWN on "gravity"; the weight falls from its dashed outline on "pulls"; gaps close and light |
| "Tiny plates beside it feel the gap change," | 14.6-16.6 | die hold | the fixed plates light in turn on "plates"; the closed gaps flash on "gap"; a pulse runs out to the chip's edge |
| "and the screen turns to match." | 16.6-18.8 | PULL BACK to the phone | out through the glass; the phone turns upright and its picture turns on "turns" |
| (end) | 19.3-20.3 | loop | the phone rolls to frame 0 |

Cold-viewer read (point 73, builder): "There's a tiny weight on springs inside your phone, and when you tilt the phone gravity pulls it, so the screen knows which way to turn." Matches the one line.

## Transitions (T3b; all moves, no fades of objects)
0-0.9 build (the roll); DIVE pushThrough 4.6-6.0; lid morph (lifts and parks beside the package, then leaves with the push); PUSH pushThrough;
PULL BACK pushThrough 16.0-17.5; loop 19.3-20.3. Opacity is used only for the captions, the headline swap, the glow and the glass as the camera passes through it.

## Sound
Our kit: a swish on the roll, a snap when the photo turns, a blip on the glow, a riser through the dive, a thud on arrival, a tick on the 2 mm line,
a move on the lid, ticks on the springs in turn, a move on the tilt, a thud when the weight lands, ticks on the plates in turn, a blip on the gap,
a riser on the pull back, a snap on the screen turn. No cue on a key word.
