# showreel-79-aspect: STORYBOARD v1 (16 Dec 2026, web auto-build for Thu 17 Dec)

Topic test (weekly-audit rule 1): the viewer felt it on their own phone today: you go to tap a button, a photo above loads late, the page jumps
and your thumb hits the wrong thing. Winner theme sequel (layout jumps: 37-fontswap, 38-form, 39-follow, 46-tabwiggle). Never built before
(65-lazy was loading="lazy", a different fix).

Fact (primary source, MDN aspect-ratio, read 16 Dec 2026): "The aspect-ratio CSS property allows you to define the desired width-to-height ratio
of an element's box." For a replaced element like `<img>`, the given ratio sizes the box before the content loads. Baseline widely available
since September 2021. On screen: `img { aspect-ratio: 4 / 3; }` (the box is reserved at 4:3 of its width before the photo arrives).

## Script (timed on the real voice, voicecheck run 49822908409, speed .9, 55 words)
"You go to tap Add to cart, and the whole page jumps. | A photo loaded late, and it shoved your button down. | The browser never knew how tall
that photo was. | So tell it up front: aspect ratio, four by three. | Now the space is saved before it loads, and nothing moves. | Send this to
whoever built your shop."
Spans 3.28 / 3.28 / 3.18 / 3.74 / 3.80 / 2.20 s (2.7-3.7 w/s). voice.at 0.2 / 4.0 / 7.85 / 11.6 / 15.9 / 20.2, DUR 24.5 (2.1 s end hold).

## The idea in one line
One glossy shop card (an illustrated blue trail shoe, "Add to cart") is the hero. Its photo arrives late and shoves the button under your
thumb; the card rewinds, opens up into its own `<img>` tag, gets a 4:3 frame stamped into it, and the same tap lands this time.

## The stage (css px, 540 x 960; camera STILL: Ref 42 grammar)
- HERO SPOT: x 60-480, y 230-700 (centre y ~48 %). Whatever owns the moment sits here; the thing it came from steps back behind it
  (scale .9, brightness .7, slight blur), never side by side, never stacked panels.
- THE SHOP CARD (hero): 360 wide, top fixed at y 172, radius 30, warm sand body (#e7c79a -> #d6ae7c), dark bezel ring, glass sheen that drifts. Top bar: shop name
  "Kestrel" (invented) + a glossy cart tile with a badge. Then the PHOTO SLOT (336 x 252 when filled = 4:3 of 336; 0 tall before it loads), then
  "Trail Runner 2" (Sora 800 30) + price "₹2,499" (26), then the big "Add to cart" button (336 x 64, indigo #4b5fe0, white 28 px label), then a
  "Sponsored" strip under it (coral-pink tile "Win a phone!") that the late photo shoves into the thumb's path.
- THE PHOTO (illustrated, glossy): sky-to-peach gradient tile, sun disc, a blue trail shoe (side view: sole with lugs, mint swoosh-free stripe, laces,
  light sweep across the upper). It is the one rich picture.
- THE THUMB: a stylised fingertip (warm tan #c98e62 with a lighter nail, soft shadow), mid-descent in frame 0, never near-white.
- SUPPORTING TILES: 4 glossy tiles (60-66 px, <3 % each) round the hero: tag (amber), heart (rose, blurred), box (mint, blurred), star (sky). They
  orbit slowly, jolt outward on the jump, pop on their cue.
- LIGHT: warm amber pool on the ground under the hero (fault: amber-coral; fix: mint; end: warm gold). Caption pill y 742. Hook top y 118.

## Frames (every change is a hand-over in the hero spot; no cuts, no fades, no camera pans)
| # | Time | Voice | Hero spot owner | What arrives / transforms | Hand-over out |
|---|------|-------|-----------|-----------------------------------|---------------|
| 1 | 0.0-3.9 | "You go to tap Add to cart, and the whole page jumps." | Shop card, full size, photo slot EMPTY (a thin grey skeleton line) | FRAME 0 finished and mid-fault: the thumb is already 60 px above "Add to cart", descending. 0.25 s: the photo SNAPS in (0 -> 252 tall over 0.12 s), the button and strip shove down 252 px, the thumb lands at 0.45 s on "Win a phone!": coral ring burst + coral "Wrong tap" pill. Hook "You tapped. It jumped." (2 lines, 46 css, "jumped" coral) on at 0.0. 1.3 s: a coral readout "Moved 252 px" pops off the button; tiles jolt. 2.3 s: an ad page-sheet starts to rise from the strip (the wrong thing you opened) | 3.5 s: the card REWINDS (photo shrinks back to the skeleton line, button springs back up, ad sheet drops away; tape-rewind ticks) |
| 2 | 3.9-7.8 | "A photo loaded late, and it shoved your button down." | Shop card, slow-motion replay | A glossy download-cloud tile rises out of the skeleton line; on "photo" the photo drops out of it into the slot in slow motion; as the slot grows a coral bracket ruler on the right counts "0 -> 252 px"; on "shoved" the button slides down and a dashed coral GHOST of the button stays where it was, a coral arrow from ghost to button | 7.4 s: the slot's skeleton line lifts OFF the card and flips open into a code window (card steps back behind it) |
| 3 | 7.8-11.5 | "The browser never knew how tall that photo was." | Code window (dark #22180f, 420 x 230, title "shop.html") centred y 30-54 %, card stepped back behind | Lines type in: `<img src="shoe.jpg">`; a coral "height: ?" chip bobs out of the tag; a glossy browser-compass tile beside it spins and wobbles on "never knew"; 3 grey question bars of "how tall?" sizes flicker (0, 120, 252 px) on the slot outline | 11.2 s: the window title changes to "shop.css" by a row flip in place |
| 4 | 11.5-15.8 | "So tell it up front: aspect ratio, four by three." | The CSS window | `img {` / `aspect-ratio: 4 / 3;` / `}` rows flip open, `aspect-ratio` mint on "aspect"; on "four by three" the `4 / 3` token lifts out and rides a dashed arc DOWN into the card, which comes forward again; it lands in the empty slot and stamps a dashed mint 4:3 frame that opens to full size (252 tall) with a skeleton shimmer, the button is pushed to its final place NOW (before any photo); the window shrinks into a mint badge `4 / 3` on the slot's corner | the card is the owner again, full size |
| 5 | 15.8-20.1 | "Now the space is saved before it loads, and nothing moves." | Shop card, slot reserved | The thumb descends again (from the right, same path); the cloud tile drops the photo into the reserved frame (fade-in INSIDE the frame only, 0.3 s, a mint scan line); the button does not move a pixel; the readout flips "Moved 252 px" -> "Moved 0 px" (mint); on "nothing moves" the thumb taps: button presses (scale .96), label rolls to "Added ✓", cart badge pops "1" with a mint ring; tiles do a small happy hop | the take-away chip deals up from the button |
| 6 | 20.1-24.5 | "Send this to whoever built your shop." | Shop card (calm, scale .92, up 40 px) | A take-away chip under it: `img { aspect-ratio: 4 / 3; }` (mono 28 css), a glossy paper-plane tile peels off on "send" and loops toward the viewer; light settles to warm gold; END hold 2.1 s with breathing light, orbiting tiles and the shoe's light sweep | loop: the last frame is calm, frame 0 is the empty slot (the reel replays into the fault) |

## Colour story (one frame family + one content family + two accents)
- Frame family: espresso ground #140e0a -> #0a0705 (hue ~28), dark bezels, code windows #22180f.
- Content family: warm sand card #e7c79a -> #d6ae7c with espresso ink #2a1a10; the photo is the one cool picture (sky #8fc2ef -> peach #f2b48a, blue shoe
  #3f6fd8). Button indigo #4b5fe0 (same blue as the shoe, so the photo and the button read as one product).
- Problem accent: coral #ff7a5c (wrong tap, ruler, ghost, "height: ?", "Moved 252 px"). Fix accent: mint #5fd6ad (4 / 3, frame, badge, "Moved 0 px", Added).
- Near-white check: card S >= .3; the "Add to cart" label is the only big white text.

## Motion and sound
- Camera still. Something meaningful changes every ~0.4-0.6 s; one leader at a time; ~1/3 of arrivals overshoot (back ease), the rest ease out.
- Inner life always on: shoe light sweep, sun breathing, tile orbit, card sheen, thumb idle drift, cart badge bob.
- Sound: one cue per on-screen event (snap of the jump + thud of the wrong tap, rewind, cloud pop, photo drop whoosh, ruler ticks, ghost blip,
  window swell, typing ticks, compass wobble zap, row-flip ticks, arc shimmer + landing chime on "three", frame stamp click, photo-in shimmer,
  button press click + "Added" chime, plane whoosh); PS score tense -> lift (landing) -> resolve ("nothing moves"); bed .7 (N14), cue gains <= .08,
  key words "jumps", "late", "tall", "three", "moves", "shop" clear by 150 ms.

## Checks this board must meet
Frame 0 = the fault mid-action and finished (card, thumb, hook all on at 0.0; nothing draws in); the broken result (thumb on the ad) by 0.5 s; hook by
0.5 s; text 36 px+ as drawn on 1080 (card text 26 css at .9 = 47 px; code 22 css = 44 px); text inside x 30-510 / y 100-785 css; SPREAD (spot fills y 24-73 %,
tiles + light fill the rest); caption band: card bottom <= 712 css at all times (pad 12 + bar 52 + slot 252 + title/price 86 + button 64 + strip 62 + pad 12 = 540 tall from top 172 when full;
288 tall while the slot is empty). The hook sits y 60-160 above the card and steps away at ~3 s.
CALM: declare the fast hero-spot moves in qa.calm_moves (Ref 42 pace).

## Critic on board v1 (16 Dec)
Projected (built faithfully, phone size): STORY 8, LOOK 7, MOTION 7, SOUND 7, CLARITY 7 = 36/50. Verdict: REVISE.
Strong: a fault everyone has felt, the wrong tap by 0.45 s, the rewind and the "Moved 252 px -> 0 px" proof.
Weak:
- The 0.45 s wrong tap is not true. After a 252 px shove, the thumb (at the button's old y ~354) sits on the PHOTO (y 236-488), not on "Win a phone!" (y 638-700).
- Fact risk: `img { aspect-ratio: 4 / 3; }` alone reserves nothing while the img has no width (its box is 0 wide until it loads), and the bare `img` selector forces every image on the site to 4:3. A developer would call it wrong.
- Fix beat (frame 4): the button is pushed down 252 px again, so the fix looks like the fault happening twice.
- Frame 1 has 7 things in 3.9 s (Wrong-tap pill, readout, ad sheet, hook, tiles, rewind). Frame 2 replays the same jump and shows 252 a second time.
- Frames 3-4: 7.7 s of a dark window over a dimmed card, the plainest stretch. The compass tile looks like Safari.
- The tan thumb (#c98e62) on the sand card (#d6ae7c) has too little contrast to read. "One cue per event" breaks the 4-onsets-per-second cap at 0-0.5 s and in frame 4.

Changes:
1. Make the tap true. Either (a) put the strip one slot-height above the button (title and price between them), or (b) let the thumb hit the photo, which opens a zoom sheet. Write the 0.45 s positions; the card stays at 712 or less. +1 STORY/CLARITY.
2. Correct, scoped code: `.product img {` / `width: 100%;` (dim) / `aspect-ratio: 4 / 3;` / `}`. Take-away on 3 lines, mono 26 css, inside x 30-510. +1 CLARITY.
3. Frame 4: the card reloads top-down with the 4:3 frame already reserved, and the button appears in its final place. Nothing slides. +1 STORY/MOTION.
4. Frame 1 gets one leader per 0.5 s: snap 0.25, tap + pill 0.45, ad sheet 1.3. The 252 px number shows only on frame 2's ruler. Frame 2 gets a "0.25x replay" scrub chip. +1 MOTION/CLARITY.
5. Frames 3-4: the card's slot outline stays lit coral under the window. "how tall" is measured on that slot (drop the flicker bars). Replace the compass with an invented browser glyph. +1 LOOK.
6. Thumb deeper (#a86b45) with a 2 px lit rim and a contact shadow. Sound cues on story beats only, at most 4 onsets per second. +0.5-1 LOOK/SOUND.
With all six: about 41-42/50, BUILD.

## Board v1.1 (builder, 16 Dec ~21:00 IST): all six critic changes taken (critic's projection with them: 41-42; note its warning that boards have read ~6 above the built reel)
1. TRUE TAP: no sponsored strip. Before the photo loads the button sits at y ~332-396; the photo snaps in and shoves it down 252 px, so the thumb lands on
   the PHOTO, which opens a zoom sheet (photo scales up over the card, dark scrim, coral "Wrong tap" pill). Card full height 494 (top 186 -> bottom 680).
2. CODE: `.product img {` / `width: 100%;` / `aspect-ratio: 4 / 3;` / `}`; the take-away is the same 4 lines, mono 26 css.
3. THE FIX NEVER SLIDES: when 4 / 3 lands, the card RELOADS (rows flip in place, top to bottom) into the reserved layout: 4:3 skeleton frame + button
   already in its final place. Frame 5 then drops the photo into the frame; nothing moves.
4. FRAME 1 one leader per 0.5 s: 0.0 thumb descending + hook; 0.25 snap; 0.45 wrong tap; 1.0 zoom sheet opens; 2.0 tiles jolt; 3.5 rewind. The number
   252 appears ONLY on frame 2's ruler; frame 2 carries a "0.25x replay" chip.
5. Frames 3-4: the empty slot outline stays lit coral on the stepped-back card under the window; "how tall?" is measured on it (bracket with "?").
   The browser tile is our own: a rounded square with a three-dot window glyph and a coral "?" badge (no real browser's icon).
6. Thumb #a86b45 with a warm lit rim and a soft shadow; sound cues only on story beats, at most 4 per second.
