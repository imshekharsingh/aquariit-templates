# Direction card: showreel-65-lazy-v3
GO: owner, 2026-12-10 (client in the owner chat: "Yes, go ahead with the $40 plan", then each pass approved; finishing approved with "no downgrade")
Bar: design/ground-rules.md (rule 3: cause, travel, reaction on every line; the reference side by side), design/premium-standard.md,
design/owner-bar.md (Web), design/colour-system.md 4 (web "Slate and focus blue"). Kept from v2 (not picture): story, CLEAR script, voice and
voice.at (0.4 / 4.39 / 7.48 / 11.09 / 15.08), caption text, facts, post text, sound bed. Redone: the whole picture and its sound sync.
Written 10 Dec by the v3 builder after the client rejected v2 ("who says there's good motion in it? where's the detail?").

Reference: app ref 27 (a shop-grid page-transition reel; lab run 47289876924, strips run 48537770295). What we learn from it, patterns only
(design/safety.md: none of its look, copy or art): (R1) a huge two-word headline top-left that changes per beat; (R2) ONE accent dot that
TRAVELS along a drawn trail, and the thing it reaches reacts the moment it arrives; (R3) a dashed outline marks a region; (R4) a shared element
travels between states instead of a cut; (R5) a light page on a dark stage, one accent colour; (R6) median move 0.40 s, about 21 % of moves
overshoot.

Why v2 failed, in one line: things changed in place (fade, slide, recolour, scroll) and nothing travelled from a cause to a reaction; phone and
panel never touched. v3's rule: every change on screen is delivered by something that visibly travels to it.

## The objects (one stage, one light)
- Phone (left, x 34-296 css, top 206): light shop page "Fern & Field", 2 columns of drawn products (v2's product drawings, sand tiles). The
  phone's glass ends at THE FOLD (its lit bottom edge, y 528); the page sheet carries on below it, dimmed to about 40 %: the photos nobody sees.
  A dashed fold line runs past the phone on both sides with a small "fold" tag. The page moves by `top` inside a clipped column (no transform
  on the tall page layer or the phone: hard constraint).
- Data dial (right, centre x 402 y 300, 144 css): a lit metal-ring gauge with a dark glass face, the MB number and a 240 deg arc. Its arc head
  is where every photo leaves from: the dial is the network side, the phone the page side. A brick ghost tick stays at 12.0 after the fix.
- Photo packet: a 16x12 mini photo (its product's tile colour with a product dot), brick glow while broken, focus blue when loaded lazily,
  drawing its own curved trail (ref R2) behind it; the trail fades 0.3 s after it lands.
- Code card (right, x 300-486, y 414-502): `<img` / `loading="lazy">` on the chip material; grows out of the dial.
- Finger: a drawn touch indicator (ink dot + ring, ref R2), never a hand.
- Browsers (L5): four generic, invented browser-window chips (no real names or logos on web). Dev: a round avatar chip with a `</>` glyph.

## Per spoken line: CAUSE -> TRAVEL -> REACTION (and what reacts after), with the ref 27 moment it matches
| line (voice.at) | headline (R1) | CAUSE | TRAVEL | REACTION, then after | ref 27 moment |
|---|---|---|---|---|---|
| L1 0.4 "Why does this page load forty photos you never see?" | "40 photos." | the page opens: the dial fires a photo packet per image, one every 0.12 s, from frame 0 | each packet flies its own curved trail from the dial's arc head into its tile: first screen AND the rows below the fold | the tile it reaches fills top-down, the product drops in with an 8 % overshoot, its contact shadow grows, a glint crosses the tile; the dial's arc steps and its number ticks +0.3 MB on each landing; the screen bloom pulses where it lands. On "never see": a brick dashed outline (R3) draws itself around the rows below the fold, and each below-fold tile gets a small "unseen" eye-off badge as the line passes it, then a "never seen" tag grows out of the outline's corner | the tap dot travels to the tile, the tile reacts on arrival (0-3 s strip) |
| L2 4.39 "They all download at once, before you scroll." | "All at once." | the remaining 24 photos all leave the dial in ONE volley on "once" | 24 trails fan out from the dial at the same frame, most dive past the fold and out of the bottom of the frame; a "+24 below" counter at the column's foot counts them out | the dial slams to 12.0 MB (needle overshoot 6 %, a brick ring leaves it), the dial recoils 3 % and settles; the phone's rim warms brick. On "before you scroll": the finger travels in on a drawn curve and lands on the screen (ripple, contact shadow): too late, the outline below the fold flashes and the dial shakes once | the dot's long curved trail, the reaction at the landing point (strip 3-6 s) |
| L3 7.48 "Add loading equals lazy to the photos further down." | "Add lazy." | the code card grows out of the dial on "Add" (shared element, R4) | the card travels from the dial down to its place and lands (contact shadow, 6 % overshoot); on "lazy" the word lights; on "further down" a blue "lazy" token peels off the card (the card dips as it lets go) and hops along a dotted trail onto each tile below the near zone, in turn | each tile it touches drains to a grey placeholder (wipe up, small squash), gets a blue "lazy" corner tag; with each hop the dial's needle steps BACK 0.3 MB (12.0 -> 1.8 MB), the arc turns from brick to focus blue, the brick ghost tick stays at 12; the token dives out of the frame bottom for the rest | the card becomes the page: one element travels between states (12-15 s strip) |
| L4 11.09 "Now each photo waits until you scroll near it." | "Load near." | on "waits" a near zone is drawn: a dashed focus-blue band (R3) just under the fold draws itself left to right, "near" grows from it; the placeholders below breathe (waiting) | on "scroll" the finger drags up with its trail (two steps), the page rises one row per step, the scroll bar travels | as each placeholder crosses into the near zone, the dial fires ONE blue packet to it along its trail; the tile loads on arrival (drop, overshoot, shadow, glint) and the dial steps +0.3 MB (1.8 -> 2.4 -> 3.0) | the dot reaches the tile, the tile reacts (R2), one at a time |
| L5 15.08 "Every major browser supports it, so send this to your dev." | "Every browser." -> "Send it." | on "Every" the code card unfolds four browser chips out of its lower edge | the "lazy" token travels across the four chips | each chip gets a check that pops in turn (8 % overshoot, tick per chip, pitches rising). On "send": the code card folds into a paper plane and flies a curved trail to the dev avatar that grew out of the dial | the avatar catches it (squash 1.1 -> 1.0), a "sent" double check pops; the dial holds 3.0 MB with the brick ghost tick at 12 ("3.0, not 12" read on the dial) | the shared element travels to its destination (12-15 s strip) |
| loop 18.8-19.4 | "40 photos." | the reel returns to frame 0 | the page and dial ease back, frame-0 packets fade in mid-flight | the last frame = frame 0 | - |

## MEASURABLE TARGETS (checked on the draft frames)
a. Frame 0: the fault already running: 3+ packets in flight with trails, 2+ tiles mid-fill, dial at 1.5-2.5 MB in brick; headline "40 photos." on.
b. Every packet lands on its tile within 1 frame of the tile's reaction start (fill, drop, glint): reaction never before arrival (ground rule 3a).
c. Overshoot 4-8 % on tile drops, dial slam, card landing, chip checks, avatar catch (about 20-30 % of moves, ref 21 %); median move 0.35-0.5 s.
d. Positions (% of the 540x960 frame): headline left 6 %, top 13 %; phone 6-55 % x, fold at 55 % y; dial centre 74 % x, 31 % y; code card 56-90 % x,
   43-52 % y; caption pill on its band (77-82 %). Nothing within 6 px of text (TEXT CLEAR); safe zone.
e. Colour: web palette only (ground slate #0d0f14 / #1a1d23 / #262c35, lead #5d98f0, sand tiles, brick #cc624c only on the fault); HARMONY passes.
f. Light: a soft sand key from top left, a focus-blue rim on the right edge of the phone and dial; contact shadows under the dial, card and every
   product; a bloom on the screen where each packet lands. Glow never on text.
g. Captions word by word at each spoken onset (within 1 frame), key words (forty, once, lazy, near, every, send) in the lead with a scale settle.
h. Sound: a tick per landing (pitch and level varied), a volley whoosh and slam, a snap per lazy hop, a pop per near load, a tick per browser
   check, a paper swish for the send; nothing within -0.05/+0.15 s of a key word, nothing from "dev" to 0.3 s after it.
i. No CSS transform, 3D or will-change on the page layer or #hero; the page moves by `top` inside a clipped column; FLICKER checked at 60 fps.

## Pacing, camera, sound (one line each)
- Pacing: broken and fast (0-7.4 s: a packet every 0.12 s, then the volley), the fix slow and exact (7.5-11 s: one hop every 0.3 s), lazy calm
  (two scroll steps, one landing each), payoff two designed moments (browsers, send). Camera (#world only): held at 1.0 (a 4 % push toward the
  fold was tried and dropped: it moved the phone into the headline and the caption band).
- Sound: the bed from v2 (same chords and dips); cues follow the packets (see h).

STILLS CHECK (before the build): pending, superseded below.

## Full pass (step 2 of the $40 plan, 11 Dec): camera stations and measured targets
Replaces "Camera: held at 1.0" above. One world, the hero never below 1.5x; a framing per beat (owner chat A1). Stations as [world centre x, y,
zoom] in the scene (ST in lazy3.html): T [198, 392.7, 1.5] screen to the fold; B [198, 720, 1.5] past the fold; D [165, 365, 1.7] close on
the dial; C [165, 420, 1.8] pushed in on the docked card; B2 [198, 640, 1.52] the near zone; T5 [198, 395, 1.52] the browsers.
| line | framing (hold) | the big image |
|---|---|---|
| L1 | T 0-2.2 s, slide to B 2.2-2.9 s, hold B to 4.0 s | packets into the tiles; the unseen outline below the fold |
| L2 | B -> D 4.0-4.6 s, hold D to 7.3 s | the dial swings off the rail to the frame centre, 300 px wide; number 183 px at 1080 (44 css font x 1.225 x 1.7); the volley runs out of its head down the rail, 0.05 s apart |
| L3 | D -> C 7.3-8.0 s, hold C to 9.6 s; C -> B 9.6-10.3 s, hold B to 11.5 s | the dial turns into the code card (docked on the fold, 472 px phone); the token hops 4, 5, 6, 7, 9, 8 one at a time; the card leaves under the headline shelf |
| L4 | B -> B2 11.5-12.1 s, hold B2 to 14.4 s | the near zone at the frame centre; the finger drags the page twice; one packet per near load |
| L5 | B2 -> T5 14.4-15.0 s, hold T5 to 18.8 s; loop to T | the card regrows out of the dial, its plate unfolds into four browsers, checks right to left; folds back; plane down the rail to the dev at the rail foot |
Composition (phone + rail, world 34-362) is centred; gutters measured on every frame 0-19.4 s: 16 px or more for the phone, dial, rings, card,
chips, dev and "sent" (the finger enters from the edge for 0.1 s). Headline shelf 0-198 px and caption band 720-786 px are structure (the world
passes behind both); under the band the page sinks into the ground (A8). Light: key top left (phone and dial cast shadows down right), a sand
pool behind the phone, a cool rim on the right.

## Fix pass (step 4, 11 Dec): measured targets after the critic's list
Stations now: T [198, 386, 1.5]; D [321, 431, 1.7] (right column + ground, dial 560 px beside it, 6 px+ clear of every label); P [430, 470, 1.8]
(payoff: card 660 px with 2x2 chips 292 px, checks 64 px every 0.25 s, "Source: MDN" 40 px; big dial 600 px, "3.0" 196 px beside the brick
"12 MB" 128 px; dev 200 px; plane 95-148 px on a 0.5 s curve; "sent" 48 px). Headline 164 px (two lines on a 296 shelf for "Every / browser."),
roll swaps with 0.2 s overlap, zero blank shelf frames. Packets 70 px+, token 78 px+, trails 9.6 px+. L1 dial counts N / 40 (74 px); L2 "+N below" 72 px.

## Improvement pass 2 (critic round 2, 11 Dec): measured targets
Headline swaps: the old line leaves through the shelf's top edge, the new one enters through its bottom edge, one cut frame on a half frame
(0.30 s in all; one line per frame, never blank). Pan to P 0.4 s with "Every / browser." from its first frame; the plate grows out of the dial
as the pan lands with four invented browser windows on it (each its own silhouette, tab strip, address bar, emblem 116-147 px: compass, globe,
orbit ring, shield); on "so" it rounds and shrinks into the dial's exact circle in 0.35 s (6 % overshoot), the windows fold into the dial's face
(0.14 s); zero crossfade frames. Payoff P: dial 580 px at (178, 440) css; "was 12 MB" struck tag 96 px type, 24 px under the dial; dev a person
(head, shoulders, laptop, </> badge) 260 px, "your dev" 40 px under it, "sent" pill 66 px above it; plane 165 px+ for the whole 0.6 s flight,
caught behind the dev's disc (squash 1.1 -> 1.0), trail gone 0.3 s after the catch. Labels fade over the last 12 px before a frame edge (no glyph
cut in a pan); the code card and the round card/dial stay inside 16-524 css while the camera pans. Loop: camera back to T in 0.3 s, frame 0
matched by 19.3 s (0.6 % of pixels differ, captions and light). "never seen" 78 px type on the outline's left foot; "+N below" pill from the
first volley packet; frame-0 packets 94 px apart.

## Direction lines (last-mile builder, 10 Dec; what this version does)
1. Hook: frame 0 is the fault already running: photo packets fly into the phone's page, the dial counts "6 / 40" in brick, "40 photos." top left | Why: with the sound off anyone sees a page loading far more than they look at.
2. Pacing curve: broken and fast 0-7.4 s (a packet every 0.12 s, then the volley), the fix slow and exact 7.5-11 s (one hop every 0.3 s), lazy calm 11-14 s, payoff 14.5-19 s (browsers, send) | Why: the waste feels rushed, the fix feels calm.
3. Camera: #world only, stations T, B, D, C, B2, T5, P with slow-in, slow-out and a small settle; no free drift | Why: each move takes the eye to the next cause.
4. Light and mood: a soft sand key from top left on a slate ground, a brick glow while broken, focus blue growing with the fix, the end dial lit with the rest in shadow | Why: colour tells broken from fixed.
5. Type motion: a huge two-word headline per beat top left, the shelf growing for the two-line "Every / browser."; captions word by word, key words in the lead | Why: one thing to read at a time.
6. Transitions: no cuts; the dial becomes the code card, the card shrinks back into the dial, the plate grows out of the dial | Why: one shared object carries the story.
7. Sound moments: a tick per landing, volley whoosh and slam, a snap per lazy hop, a pop per near load, a tick per browser check, a paper swish for the send; silent from "dev" | Why: every sound is an event you see.
8. Rewatch moment: about 8.7-10.4 s, the "lazy" token leaves the code and hops into the tiles below the fold, each draining on arrival | Why: the fix is seen working, not told.
9. Payoff: the dial at "3.0 MB" with "was 12 MB" struck under it, sent to "your dev", then the loop back to frame 0 | Why: one number says the saving.

STILLS CHECK: APPROVED (session_01AYvWRk813DUDUFeuWMGV1A, 2026-12-10): stills.mjs sheet on the fixed scene: SAFE ZONE ok, OVERLAP none, HOOK clear, TEXT CLEAR ok; end dial bright at 17.4 s (17.5 s crop pair review/web/showreel-65-lazy-v3.dial175.jpg); targets a, d, e, g hold on the stills.
