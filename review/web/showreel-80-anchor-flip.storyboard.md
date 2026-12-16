# showreel-80-anchor-flip: STORYBOARD v1 (17 Dec 2026, web, post Fri 18 Dec; client 17 Dec 00:27 IST "pick this up as Friday web reel")

New scene from scratch (storyboard-first rule 2). Earlier anchor-flip (showreel-70, other account, paused 13 Dec, never posted) is NOT reused:
its tooltip/card world was small and its ending stalled. Same topic, new story, new world.

Topic test (weekly-audit rule 1): felt on your own phone: you tap the three dots and the menu opens half off the screen. A fault you see
in frame 0. Searchable words: "CSS anchor positioning", "menu cut off", "dropdown off screen".

Facts (primary source, MDN position-try-fallbacks, read 17 Dec 2026): "The position-try-fallbacks CSS property enables you to specify a list of one
or more alternative position try fallback options for anchor-positioned elements to be placed relative to their associated anchor elements."
flip-inline: "Flips the element's position along the inline axis so that it appears the same distance away from the anchor but on the opposite
side of it." Status: "Baseline 2026. Newly available. Since January 2026, this feature works across the latest devices and browser versions."
So "Every big browser has it" is true for current versions.
On screen (real, valid CSS):
```
.dots { anchor-name: --dots; }
.menu { position-anchor: --dots;
        position-area: right span-bottom;
        position-try-fallbacks: flip-inline; }
```

## Script (Voice check sample run 49878507674, af_heart, speed .88, 56 words)
1. "You tap the three dots, and half the menu is cut off." 3.46 s
2. "It always opens to the right, even with no room." 3.26 s
3. "Now CSS can tie a menu to its button: anchor positioning." 4.82 s
4. "Add one fallback, flip inline, and it opens where there's room." 4.20 s
5. "Every big browser has it. Send this to a front-end friend." 3.92 s
voice.at 0.2 / 4.6 / 8.85 / 14.6 / 19.75 (gaps about 0.9-1.2 s heard; the one breath before the turn is L2-L3), DUR 25.0, end hold about 1.3 s.
Overall about 56 words / 23.6 s = 2.4 w/s. Topic said aloud on L3 and shown as a big label.

## The idea in one line
One glossy app window holds a sunset post. Its three-dots menu keeps opening to the right and gets sliced by the window edge (coral).
CSS ties the menu to its button with a mint tether; one fallback token rides in and the menu FLIPS like a page to the left, whole.

## The stage (css px, 540 x 960; camera STILL, Ref 42 grammar: one hero spot)
- HERO SPOT: the app window, x 40-500 (460 wide = 85 %), y 230-640. Its right edge (x 500) is the "screen edge" that cuts the menu.
- APP WINDOW "Trips": peach glass body (#f2c9a8 -> #e3a885), radius 32, title bar with 3 dots + "Trips" + a small avatar. Inside: a post:
  avatar (violet) + "Mira · Lake trip" (Sora 800 24) + the THREE-DOTS button at the right end of the row (x 430-482, y 286-322, navy pill).
  Under it the PHOTO (illustrated sunset lake, 420 x 250: plum sky, rose band, amber sun disc that breathes, two mountain layers, lake with a
  light streak that drifts). Under the photo a row of 3 glossy action chips (heart, comment, share) that bob.
- THE MENU: dark navy glass (#24264a -> #181a33), 230 wide, 3 rows (Share = sky tile, Save = amber tile, Hide = rose tile, label 24 px white),
  radius 22, soft shadow. Opens from the dots: rows unfold one by one (0.08 s apart).
- THE CUT: where the menu crosses x 500 it is clipped; a coral edge light (2 px line + blurred glow) runs along the cut; outside the window
  the missing half shows as a dashed coral GHOST outline only (no fill).
- TILES (Ref 42 richness, under 3 % each): 5 glossy tiles round the window (amber star, sky cloud, violet bell, mint check, rose heart),
  orbiting slowly; they jolt on the cut and hop on the flip.
- LIGHT: warm plum ground, sunset glow behind the window (amber-rose), pool on the ground under it. Fault light coral, fix light mint.
- CODE CARD: arrives from UNDER the window (it slides up out of the window's bottom edge, y 560-760), dark navy, mono 22 css (44 px at 1080).
- Hook (top, y 110-170): "Your menu got cut off." 40 css, "cut off." coral. Caption pill y 790.

## Frames (every change is a hand-over in the hero spot; no cuts, no fades, no camera pans)
| # | Time | Voice | Hero spot owner | What arrives / transforms | Hand-over out |
|---|------|-------|-----------------|---------------------------|---------------|
| 1 | 0.0-4.3 | L1 "You tap the three dots, and half the menu is cut off." | App window | FRAME 0 finished, mid-fault: a tap ripple ring is already spreading from the dots (tap at -0.3 s), the menu is already unfolding to the right (row 1 out, row 2 coming). 0.35 s: row 3 out; the menu hits x 500 and is sliced: coral edge light flares, tiles jolt. Hook on at 0.0. On "half" (~2.2 s) the dashed coral ghost of the missing half draws outside the window and a coral chip "Save" label cut to "Sa" is visible. | 3.9 s: the menu folds back INTO the dots (rows collapse right to left) |
| 2 | 4.3-8.4 | L2 "It always opens to the right, even with no room." | App window | On "always": the dots pulse, the menu unfolds right AGAIN and is cut again (same place: the repeat is the point); a coral arrow chip "→ always right" hops out of the dots. On "no room": a coral ruler spans dots-to-edge, "room: 18 px" (mono). | 8.2 s: the hook text steps away; the window's light cools (coral -> neutral) |
| 3 | 8.4-14.2 | L3 "Now CSS can tie a menu to its button: anchor positioning." | App window + code card rising from its bottom edge | On "CSS": the code card slides up out of the window's bottom edge, lines type: `.dots { anchor-name: --dots; }`, `.menu { position-anchor: --dots; }`. On "tie": a MINT TETHER springs from the dots to the menu's corner (a short curved line with a knot at each end) and the dots get a mint ring. On "anchor positioning": a big label "anchor positioning" (Sora 800 40, mint) pops above the window and stays 1.5 s. The ghost stays coral. | 14.0 s: code card types line 3 |
| 4 | 14.2-19.4 | L4 "Add one fallback, flip inline, and it opens where there's room." | Menu | Line 3 types `position-try-fallbacks: flip-inline;`. On "flip inline": the `flip-inline` token lifts out of the code and rides a dashed arc into the menu's corner; the menu FLIPS like a page around the dots (rotateY 0 -> 180, pivot at the dots) and lands on the LEFT of the button, whole; the coral ghost dissolves, the edge light turns off; mint rim on the menu; tiles hop. On "room": a mint ruler on the left side "room: 230 px". | 19.2 s: the "Save" row lights (amber) and a bookmark tile pops from it |
| 5 | 19.4-25.0 | L5 "Every big browser has it. Send this to a front-end friend." | Window + 4 browser tiles | 4 glossy INVENTED browser glyph tiles (round, square, wave, ring; no real logos) deal up under the window one by one, each gets a mint check; a "Baseline 2026" chip (mint) under them. On "send": a paper-plane tile peels off the Share row and loops toward the viewer. End hold 1.3 s: menu breathing, sun breathing, tiles orbit. | loop: the menu folds into the dots; frame 0 is the tap again |

## Colour story (one frame family + one content family + two accents)
- Frame family: plum night ground #151124 -> #09080f, sunset glow (amber #e8a676 / rose #a8507c) behind the window.
- Content family: peach window #f2c9a8 -> #e3a885 with espresso ink #2a1a10; navy menu + code card #24264a / #181a33 with white text.
- Photo: plum sky #3a2a62 -> rose #a8507c -> amber #e8a676, mountains #6e3c68 / #46264e, lake #2f4572.
- Problem accent: coral #f08a6e (cut edge, ghost, ruler, arrow chip). Fix accent: mint #5fd6ad (tether, token, rim, checks, label).
- Tiles: amber, sky, violet, mint, rose (each under 3 %).

## Motion and sound
- Camera still. Something meaningful changes every ~0.4-0.6 s; one leader at a time; arrivals ease out, about one in three overshoot.
- Inner life always on: sun breathing, lake streak drifting, window sheen drifting, tiles orbit, menu rows breathe 1 px, the dots shimmer.
- Sound: cues on story beats only (at most 4 per second): tap + unfold ticks + cut snap (coral), fold rewind, second unfold + snap, arrow pop, ruler
  ticks, code swell + typing ticks, tether spring, label chime, token shimmer + swish, FLIP whoosh + chime (the big one), ruler blips, save pop,
  browser checks (4 blips rising), plane whoosh. PS score tense -> lift (flip) -> resolve. Bed .7, cue gains <= .08, key words "cut", "always",
  "anchor", "flip", "room", "send" clear.

## Checks this board must meet
Frame 0 finished and mid-fault (window, menu half open, ripple, hook all on at 0.0, nothing draws in); the cut by 0.5 s; hook by 0.5 s; text 36 px+
at 1080 (menu labels 24 css = 48 px; code 22 css = 44 px; hook 40 css); text inside x 30-510 / y 100-785; caption band: nothing important under y 780;
SPREAD: window fills y 24-67 %, code card / browser tiles fill 58-80 % in frames 3-5, tiles + light fill the rest. No drawn hands. No real browser logos.
CALM: declare the fast hero-spot moves in qa.calm_moves.

## Critic on board v1 (17 Dec)
Stage 7, board only.

PROJECTED: STORY 7, LOOK 7, MOTION 7, SOUND 7, CLARITY 5 = 33/50 -> REVISE (under 40).

Facts: the MDN quotes and Baseline 2026 are right; `right span-bottom` is valid and flip-inline mirrors it to `left span-bottom`. But the code card never types `position-area` and nowhere shows `position: absolute/fixed`, without which nothing is anchored: the CSS on screen does not do what L4 says.

Geometry (fails):
- The menu starts at the dots' right edge (x 482) and ends at 712. The cut at x 500 leaves 18 px (8 %), not "half"; no room for "Sa".
- The ghost at x 500-712 runs past the frame (540) and the text margin (510).
- The flipped menu at x 200-430 fits in the window, but the room on the left is 390 px, not "230 px".
- `position-try-fallbacks: flip-inline;` in 22 css mono is about 490 px plus padding: it overflows the card.
- The code card (y 560-760) covers the window's chip row (about y 600-630). In frame 5, the tiles and the Baseline chip under the window reach about y 760-800, into the caption pill (790).

Weak points: 0.0-4.3 the fault reads as a sliver (fails F3); 4.3-8.4 the same unfold runs again for 4 s; at 16 s rotateY 180 mirrors the labels; 19.4-25 four generic tiles are dealt in a row and the only end line is the call to send; the 5 tiles only orbit.

Changes:
1. Art director: window x 30-390, dots x 250-302 / y 286-322, menu 180 wide. Before the flip the menu sits at x 302-482: 88 px inside, 92 px cut, truly half. The ghost at x 390-482 is in frame. After the flip it sits at x 70-250. Rulers: "room: 88 px" at 7.4 s, "room: 220 px" at 16.8 s.
2. Code card: 20 css mono (40 px), one declaration per line: `position: fixed;` / `position-anchor: --dots;` / `position-area: right span-bottom;` (10.6-13.4 s), `position-try-fallbacks:` / `flip-inline;` (14.6-16.0 s). Card y 600-772. The chip row moves up to y 560-590.
3. Motion: the flip is rotateY 0->90 about the dots' edge (0.25 s), then the menu swaps side and turns 90->0 (0.3 s, overshoot), at 16.2 s. The labels never show mirrored.
4. Motion: in frame 2 the menu reopens once, fast (5.0-5.4 s), and the ruler draws in 6.8-7.4 s. At 7.6-8.4 s the tiles pile against the cut edge.
5. Scriptwriter: L5 becomes "Every big browser has it. No menu falls off the screen again." Move "Send this" to the post text. The 4 checks ride the tether into an arc above the window (y 170-220, 20.0-21.2 s, 0.3 s apart); Baseline chip at y 230. Nothing below y 772.
6. Tiles get roles: 2 hop into the ghost strip at 0.4 s, 1 becomes the bookmark at 19.2 s, 2 turn into ground reflections.

Projected after 1-6: STORY 8, LOOK 8, MOTION 8, SOUND 8, CLARITY 8 = 40/50. Build only on board v2 with these in.

## Board v2 (builder, 17 Dec ~01:10 IST): all six critic changes taken
1. GEOMETRY: window x 30-390 (360 wide), y 230-620; dots x 250-302 / y 286-322; menu 180 wide x 3 rows (row 52, menu 172 tall). Before the flip the
   menu sits at x 302-482: 88 px inside the window, 92 px cut (truly half); the coral ghost x 390-482 stays in frame. After the flip x 70-250.
   Rulers: coral "room: 88 px" at 6.8-7.4 s; mint "room: 220 px" at 16.8 s.
2. CODE (valid and complete): mono 20 css (40 px at 1080), one declaration per line, card x 30-510 / y 600-772:
   `.dots { anchor-name: --dots; }` / `.menu { position: fixed;` / `position-anchor: --dots;` / `position-area: right span-bottom;` (10.6-13.4 s)
   / `position-try-fallbacks:` / `flip-inline; }` (14.6-16.0 s; the card scrolls up one line pitch when needed). Chip row inside the window y 560-590.
3. FLIP without mirrored text: rotateY 0 -> 90 about the dots' edge (0.25 s), swap side, 90 -> 0 on the left (0.3 s, overshoot) at about 16.2 s.
4. Frame 2: the menu reopens once, fast (5.0-5.4 s), cut again; the coral ruler draws 6.8-7.4 s; 7.6-8.4 s the tiles pile against the cut edge.
5. L5 = "Every big browser has it. No menu falls off the screen again." ("Send this" goes to the post text.) The 4 browser checks ride the tether
   into an arc ABOVE the window (y 150-210, 20.0-21.2 s, 0.3 s apart), "Baseline 2026" chip at y 214; the hook is gone by then. Nothing below y 772.
6. Tiles with roles: 2 hop into the ghost strip at 0.4 s (they show where the missing half went), 1 becomes the bookmark at 19.2 s, 2 drift as
   reflections on the ground pool.
Projection with these (critic): 40/50 -> BUILD.
