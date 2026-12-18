# showreel-81-pullrefresh: STORYBOARD v1 (18 Dec 2026, web, post Sat 19 Dec 14:00 IST; nightly build 18 Dec 20:10 IST)

New scene from scratch (storyboard-first rule 2). Read first: CLAUDE.md, design/core.md (12 principles), design/grade-sheet.md, design/house-looks.json.

## Idea in one line
You scroll a web chat back up a bit too far, the page pulls down and RELOADS, and your half-typed message is gone; one CSS line on the body
stops Chrome's pull-to-refresh, so the next swipe only stretches and your words stay.

## Topic test (core 1)
A fault the viewer caused with their own thumb (a swipe down at the top of a page) on their own phone (Chrome on Android, the most used phone
browser for our India-first audience). Felt loss: the text you typed. Searchable words: "pull to refresh", "page reloads when scrolling up",
"overscroll-behavior". Sequel of the winner theme "page jumps under your thumb" (79 cart, 61 select-all, 57 input zoom).

## Facts (primary sources, read 18 Dec 2026)
- Chrome for Developers, "Take control of your scroll: customizing pull-to-refresh and overflow effects": on Chrome for Android, "Swiping down
  at the top of the page refreshes the entire page." "Turning off the pull-to-refresh action is a single line of CSS. Just prevent scroll chaining
  on the entire viewport-defining element ... In most cases, that's <html> or <body>." Code shown:
  `body { /* Disables pull-to-refresh but allows overscroll glow effects. */ overscroll-behavior-y: contain; }`
- MDN overscroll-behavior-y: contain = "Prevents scrolling from continuing outside the scroll container. 'Bounce' effects may still occur."
  "Chrome on Android refreshes the page when you scroll past the top boundary." MDN status: not Baseline (limited availability), so the voice
  and caption say "Chrome on Android", never "every browser".
- On screen (valid CSS): `body {` / `overscroll-behavior-y: contain;` / `}`

## Script (5 lines, 54 words; to be timed on the real voice, Voice check; speeds 0.85-0.95)
(18 Dec 21:00 IST, real voice: L1 drops "a little"; L2 split into 3 sentences for the voice: "Your half-typed message?" 1.70 s, "Gone." ~0.5 s, "And now you have to type the whole thing again." (a 6-word line ran 4.41 w/s = PACE fail); voice.at 0.3 / 4.3 / 6.45 / 7.5 / 10.8 / 14.8 / 20.2, DUR 25.0.)
1. "You scroll up a little too far, and the whole page reloads." (12)
2. "Your half-written message? Gone. Now you type it all again." (10)
3. "That's Chrome's pull to refresh, grabbing your swipe." (8)   [one breath before this line]
4. "One line on the body stops it: overscroll behavior Y, contain." (11)
5. "Now the swipe just stretches, and your message stays put." (10)
Planned voice.at 0.3 / 4.9 / 9.6 / 13.0 / 17.6, DUR about 22.5 s, last word about 21.0 s (1.3-1.5 s end hold). ~2.4 w/s.
Topic said aloud on L3 ("pull to refresh") and shown as the turn label. Code words only from 13 s (after the turn).

Hook: (caption at 0.0 s, 5 words) "You swiped up. It reloaded." -> stays to 3.2 s. Second person + physical action + wrong result, no jargon.
(Alt if the critic prefers the loss in the hook: "You scrolled up. Message gone.")
Opening count (things on screen at 1.5 s): 3 = the chat page (hero), the refresh puck on it, the hook. The touch trail is part of the puck move.

## The world (one world, css px on the 540 x 960 stage, camera STILL; Ref 42 grammar: one hero spot)
- HERO: a web chat page "Lake trip" in a glossy phone-browser card, x 70-470 (400 wide), y 190-640 at rest. Material: indigo glass body
  #2b3a6b -> #1d2850 (house look web-night-indigo), a lighter top bar (#34457a) with a slim address pill "trip.chat" (24 css), 3 chat bubbles
  (Mira, sand #e9d6b4 with ink #22180f: "Boat at 7?"; You, indigo-light #4a5c98: "In!"; Mira: "Bring snacks 🍪" as a drawn cookie dot, no emoji font),
  and at the bottom the COMPOSER: a sand field (L 0.85, the light-material hero part, HARMONY H4) holding the half-typed message
  "Running 10 min late, save me a se|" in 26 css ink with a blinking caret, and a round send button (indigo, a paper-plane shape).
  Contact shadow on the ground, rim light on the lit (top-left) side, the ground pool under it (house look).
- THE PUCK: Chrome-style refresh puck = a white disc 56 css with a circular arrow (drawn arc + arrowhead), hanging from the card's top edge.
  Pulled = it drops down to y ~250 over the page and its arc fills; released = it spins; reload = the page goes white-blank for 0.35 s and
  rebuilds empty.
- TOUCH TRAIL (indicator, no drawn hand, core / client 16 Dec): a soft sand dot 26 css with a fading 3-dot trail, dragging down the page.
- CODE CARD (from 12.8 s): rises out of the card's bottom edge to y 650-772 (x 70-470), indigo-dark #141a33, mono 20 css (40 px):
  `body {` / `  overscroll-behavior-y: contain;` / `}`  (the long line is 33 chars x 12 css = 396 css: fits 400 with the card scaled to .94 and
  20 css side padding -> use 18.5 css mono if the width check fails; never under 18 css = 36 px).
- TURN LABEL: "pull to refresh" chip (coral, Sora 800 30 css) that the voice names at ~10 s; it sits on the puck's path above the card (y 140-180).
- Hook text: top band y 96-150, Sora 800 38 css, "reloaded." in coral. Caption pill y 790 (kit captions). Nothing important under y 780.

## Frames (every change is a hand-over in the hero spot; no cuts, no fades, no camera pans)
| # | Time | Voice | Hero spot | What acts / travels / reacts | Hand-over out |
|---|------|-------|-----------|-------------------------------|---------------|
| 1 | 0.0-4.7 | L1 "You scroll up a little too far, and the whole page reloads." | Chat card | FRAME 0 finished and mid-fault: the card is already pulled down 70 css (rubber stretch), the touch dot is mid-drag (y 330 heading down), the puck is already 60 % down its drop with its arc half full, hook on. 0.0-0.45 s: the dot drags on, the puck reaches y 250, arc full, a coral ring flares on it (THE moment). 0.5 s: dot lifts (trail fades), the puck SPINS (coral), the card springs back up. 0.9 s: the page blanks white-warm (#f3ece0, not pure white) for 0.35 s with a soft scan line top to bottom, then the page rebuilds bubble by bubble (0.08 s apart) and the composer comes back EMPTY with a lone caret. On "reloads" (~3.4 s) the puck rises out the top and a coral hairline underlines the empty composer. | the empty composer holds; the caret blinks |
| 2 | 4.7-9.3 | L2 "Your half-written message? Gone. Now you type it all again." | Composer (light moves down to it) | On "half-written message" (~5.3 s) a GHOST of the lost text (coral, 35 % alpha) shows where it was in the composer, word by word; on "Gone." (~6.6 s) the ghost words peel up off the field one by one and stream up the card into the top edge where the puck vanished (they are what the reload ate); the field flashes coral once. On "type it all again" (7.6-9.0 s) the caret types "Running 1..." fast and stalls (a tiny tired re-type; letters 0.06 s apart), then the light dims: the breath. | 9.0-9.6 s: everything quiet; the hook has gone at 3.2 s; the touch dot appears at the card top again, waiting |
| 3 | 9.6-12.8 | L3 "That's Chrome's pull to refresh, grabbing your swipe." | Card top edge | On "Chrome's pull to refresh" the touch dot drags down a little (slow, 0.6 s), the puck peeks out from the top edge and the coral chip "pull to refresh" deals up above the card from the puck (Sora 800 30 css); on "grabbing your swipe" a coral hook shape on the puck snags the dot's trail (the trail bends toward the puck: the browser grabs the swipe). Dot releases before the reload (no second reload). | 12.6 s: the chip shrinks into the puck; the card lifts 18 css to make room |
| 4 | 12.8-17.4 | L4 "One line on the body stops it: overscroll behavior Y, contain." | Code card under the hero | The code card rises out of the card's bottom edge (13.0 s), `body {` types (13.2 s): the word `body` lights and a thin mint outline traces the whole chat page (the page IS the body). Line 2 types on "overscroll behavior Y" (14.8 s). On "contain" (~16.4 s) the token `contain` lifts out of line 2 (PT.act), travels up the right side of the page on an arc and lands on the TOP EDGE, where it unrolls into a mint LIP (a lit bar along the top edge with two small end caps): the page's edge is now sealed. The coral puck, still peeking, is pushed back out by the lip. Line glows while it acts, dims after. | 17.2 s: the code card settles low (y 680-772), dimmed; light returns to the composer |
| 5 | 17.4-22.5 | L5 "Now the swipe just stretches, and your message stays put." | Chat card | 17.5-18.1 s: the message comes back as a reverse of the ghost peel: the words fly back DOWN from the sealed top edge into the field, 0.06 s apart, finishing as "Running 10 min late, save me a seat" (the payoff "your message"). On "swipe just stretches" (18.4 s) the dot drags down: the card stretches 40 css with the mint lip glowing (a soft overscroll glow, no puck: the puck tries, bumps the lip and fades); dot lifts, the card springs back with overshoot. On "stays put" (~20.6 s) the send button presses and the message flies up into the chat as a new "You" bubble with a mint tick: sent. End hold 21.0-22.5 s: bubbles breathe, caret blinks, lip shimmer. | loop: the touch dot re-enters at the top for frame 0 |

## Pace (core 5; storyboard-first 11)
| time | GRASP / FLOW | eye must take in | hero | side pieces | voice |
|---|---|---|---|---|---|
| 0.0-0.5 | FLOW | the pull | card stretched, still in spot | dot + puck move | talking |
| 0.5-2.6 | GRASP 1 (the fault) | page blanks, message empty | card still, large | quiet | talking, slow |
| 2.6-4.7 | FLOW | empty composer underline | still | puck leaves | talking |
| 4.7-9.0 | FLOW | lost words stream away | composer | ghost words travel | talking |
| 9.0-9.6 | breath | nothing new | still | quiet | PAUSE |
| 9.6-12.8 | GRASP 2 (the turn) | puck grabs the swipe, "pull to refresh" | card top edge still | chip deals, dot slow | talking, slow |
| 12.8-16.3 | FLOW | code arrives, body outline | card lifts 18 css | code card | talking |
| 16.3-17.4 | FLOW (draw 0.6 s) | contain -> lip | still | token travels, VFX draw of the lip (light pen along the top edge 0.5 s, fill, one sweep) | talking |
| 17.4-20.0 | GRASP 3 (the aha, slowest) | words come back; swipe only stretches | card stretches and springs back | puck bumps the lip, fades | slow, a pause after "stretches" |
| 20.0-22.5 | FLOW then rest | sent bubble | still | none | last word ~21.0 |
Read time: hook 5 words on 0.0-3.2 s (needs 2.2 s); chip 3 words 10.2-12.6 s (1.5 s needed); code 3 lines 13.0-17.2 s.

## Roles (storyboard-first 7a)
- Refresh puck: the CAUSE (the browser's gesture) and the villain; it eats the message, grabs the swipe, then bumps the lip.
- Touch dot + trail: the viewer's swipe (no hand).
- Ghost words: the lost message (the loss made visible), then the payoff when they fly back.
- Code card: the fix; its token becomes the lip.
- Mint lip: the fix working on the object.
At most 4 side pieces at once (puck, dot, chip, code card).

## Code acts (storyboard-first 7b; K2 PT.lines + PT.act)
- `body {`: the word `body` lights and a mint outline traces the whole page (the selector names the page).
- `overscroll-behavior-y: contain;`: `contain` leaves the line, travels the arc to the top edge, unrolls into the lip that stops the puck.
- `}`: closes quietly (no act; it dims with the card).

## Kit pieces (storyboard-first 9)
- K1 scene light (PX): the composer field is the light (data-hero on the card); bubbles, code card and the dot catch it; waves on the reload and on the lip landing.
- K2 code that acts (PT): line acts above.
- K3 colour (PC.use): house set web-night-indigo (ground #110e1d, hero #2b3a6b); accents coral #f08a6e (problem) and mint #5fd6ad (fix); sand #e9d6b4 light material.
- PB beats: deal (chip), become (token -> lip), travel (ghost words), hold (grasp beats). Kit sound PS: score tense -> lift (lip) -> resolve (sent).

## Direction per beat (rule 10)
1. movement: drag eases in, release snaps with a 6 % overshoot on the spring-back; light: the puck's coral flare then the blank page; camera still; sound: soft pull creak + a sharp reload whoosh-click at 0.9 s.
2. movement: words peel with anticipation (dip 2 css, then rise); light: the composer; sound: a run of soft paper ticks rising, a low thud on "Gone".
3. movement: slow drag, the snag bends the trail; light: the puck; sound: a dry ratchet as it grabs.
4. movement: token arc 0.55 s ease in-out, the lip draws with a light pen; light: the token, then the lip; sound: code swell + typing ticks, a bright latch "clack" on the lip.
5. movement: words fly home, the stretch and an elastic spring-back, send swoosh; light: the composer, then the sent bubble; sound: rubbery stretch, mint chime on "stays", send swoosh + channel signature.

## Colour story
Ground: house look web-night-indigo (#110e1d deep, pool under the card). Card body indigo #2b3a6b family. Light material: sand composer and Mira bubbles.
Problem accent coral #f08a6e (puck flare, ghost words, chip, underline). Fix accent mint #5fd6ad (body outline, token, lip, sent tick). One hottest colour at a time.

## Sound plan
Bed ~6 dB under the voice; PS score tense (0-9 s) -> lift (16.4 s lip) -> resolve (20.6 s sent). Hits only on picture events above; key words
"reloads", "Gone", "pull to refresh", "contain", "stays put" ducked clear. Signature once at the send.

## Checks this board must meet
Frame 0 finished and mid-fault (stretch + puck + dot + hook all on at 0.0, nothing draws in); hook by 0.5 s; text 36 px+ at 1080 as drawn; text inside
x 30-510 / y 90-785; nothing important under y 780; SPREAD (card y 20-67 %, code card 68-80 %); FLICKER: the white blank is a 0.35 s eased fade
to #f3ece0 (not a hard flash; declared window). No drawn hands, no real logos (no Chrome logo: the puck is a generic refresh arrow).

## Critic on board v1
CLIENT NOTES: 0 of 0 hold (board, no draft yet). LOCKED: 0 of 0 hold (no locked list yet).
BOARD REVIEW (studio critic, independent session, 18 Dec 2026): GRADE: STORY 8, LOOK proof pending, MOTION proof pending, SOUND plan 7, CLARITY 8
= board 16/20 (sheet 18 Dec; weakest: STORY S7 at 20.6 s, the message flies away as "stays put" is said).
Roles, Code acts, Kit pieces (K1/K2/K3), Hook, Direction per beat and Pace lines: all present (rules 7-11 hold). House look web-night-indigo is in house-looks.json.
STORY: S1 Y (own thumb, own phone). S2 Y (0.0 stretch + puck 60 % + dot + hook, nothing draws). S3 N (0.0: "You swiped up" names the wrong
gesture; the dot drags DOWN and L1 says "scroll up"). S4 Y (0.5: full-arc puck on a stretched page + "reloaded"). S5 Y. S6 Y (9.0-9.6 breath).
S7 N (20.6: "stays put" while the message is sent up out of the composer). S8 Y. S9 Y (code and Chrome claim match the Chrome blog quote; note:
MDN could not be fetched here, and from memory overscroll-behavior is Baseline since Safari 16 (2022), so the "not Baseline" note is likely out
of date; nothing on screen depends on it). S10 Y (51 words, not 54, over 0.3-21.0 = 2.46 w/s planned; confirm on the real voice).
CLARITY: C1 Y. C2 Y. C3 Y (hook 3.2 s/2.2 needed; chip 2.4/1.5). C4 Y (code card ends 772, pill 790). C5 Y (18.4 stretch, no puck). C6 Y
(term 10 s, code 13 s). C7 N (17.5-18.1 sound off: words flying back out of the lip read as "the CSS recovers lost text"). C8 N (composer text
"Running 10 min late, save me a se|" = 33 chars at 26 css ~ 430 css in a ~300 css field; code line 33 mono chars x 12 css = 396 css in 360 css
inner width, and 18.5 css = 366 css still overflows). C9 Y. C10 Y ("Swipe down at the top of a page in Chrome and it reloads and wipes your
message; overscroll-behavior-y: contain on body stops it.").
SOUND plan: So1 Y, So2 Y, So3 Y, So4 N (no hit levels in the plan), So5 Y, So6 Y, So7 N (no room tone named), So8 Y (gate, pending),
So9 N (16.4 s: code swell + typing ticks + latch clack + lift = 4 in one second), So10 Y.
Verdict: BUILD (STORY + CLARITY 16, neither under 7). Make the motion proof of 16.3-20.6 s (contain -> lip -> stretch -> stays put) with changes 3-5 in.
FIX (6 items):
1. Hook caption 0.0-3.2 s: "You scrolled up. It reloaded." (5 words, matches L1 and the downward drag) -> Scriptwriter
2. Composer text: "Late! Save me a se|" (19 chars ~ 250 css at 26 css), payoff/sent bubble "Late! Save me a seat" -> Art director
3. Code card x 46-494 (448 wide, 22 css padding = 404 inner) so the 33-char line fits at 20 css (396); keep it at y 650-772 and dim in place
   (the 17.2 s "y 680-772" box is 92 css, too short for 3 lines at 30 css line height plus padding) -> Art director
4. Payoff: on "stays put" (20.6 s) the restored message stays in the composer, still, mint glow, 20.6-21.5 (aha held 0.9 s); the send
   + signature move to 21.5 into the end hold; last caption chunk "your message stays put" held 20.2-22.5 -> Motion designer
5. 17.4-17.8 s: replace "words fly back from the lip" with a 0.4 s rewind of the whole card to its typed state (one rewind tick), so it reads as
   a replay, not a recovery; then the 18.4 swipe -> Motion designer
6. Pace: 2.6-9.0 s is 6.4 s of FLOW (rule 11: about 4 s); make "Gone." a landing: the empty field with its coral flash holds still 6.7-7.4 s
   before the retype. Sound: name hit levels (<= 6.5 dB over bed), room tone on, and move the 16.4 s typing ticks off before the latch -> Motion designer / Sound designer
CRITIC: board BUILD (proof pending; not a READY).

## Board v2 (builder, 18 Dec ~21:00 IST): critic changes 1-6 taken
1. Hook caption "You scrolled up. It reloaded." (5 words); L1 keeps "You scroll up a little too far, and the whole page reloads." The dot drags DOWN (the finger pulls the page down = scrolling up).
2. Composer text "Late! Save me a se|" (26 css, ~250 css) in a ~300 css field.
3. Code card x 46-494 (404 css inside), mono 20 css; it dims IN PLACE at y 650-772 after 17.2 s (no shrink).
4. 20.6-21.5 s the message stays put, still, with a mint glow on the field; the send at 21.5 s; last caption held to the end (DUR ~23.0).
5. 17.4-17.8 s: no words flying back; a 0.4 s REWIND of the whole card (bubbles un-build, the composer refills, a mint scan line back up) = "the same moment again, now with the fix", then the swipe.
6. "Gone." lands: 6.7-7.4 s the field holds still with the last ghost word hanging (a GRASP landing); sound plan: room tone on, cue gains <= .08, bed .7, typing ticks end by 16.0 s, at most 3 sounds a second (lip latch alone at 16.4 s).

## Critic on the motion proof (18 Dec)
CLIENT NOTES: 0 of 0 hold (no draft yet). LOCKED: 0 of 0 hold (no locked list yet).
PROOF REVIEW (studio critic, independent session, 18 Dec 2026; 81-motion-proof.mp4, 18.1-22.1 s, watched at 360 px then full size to locate):
GRADE: LOOK 6, MOTION 6 (sheet 18 Dec; weakest: MOTION, 20.2-20.8 s, the puck drops THROUGH the mint lip over "trip.chat", so the fix reads as failing).
Build score: board STORY 8 + CLARITY 8 + proof LOOK 6 + MOTION 6 + SOUND plan 7 = 35/50, under 40: NO BUILD yet; fix and re-shoot the proof.
LOOK: L1 Y (one card, one focus). L2 Y (hero #2b3a6b family on the #110e1d ground). L3 Y (mint is the only hot colour). L4 N (card reads flat:
no contact shadow, no ground pool under it; only the bubbles carry shadows). L5 Y (puck, dot, code card, caption). L6 Y. L7 Y. L8 N (code card
dims to ~1.3:1 from 19.2 s while still on screen). L9 N (puck covers the "trip.chat" pill 18.1-18.5 and 20.2-20.7; the contain chip lands on
top of the puck at 18.3-18.5). L10 board (no side still made; carry to the draft).
MOTION: M1 N (the aha beat has no visible stretch to hold on; "stays put" is outside the clip). M2 Y (drag, token arc eased). M3 Y (still camera,
no cuts). M4 N ("contain" acts -> lip Y; "swipe just stretches": card shell does not stretch, content shifts ~20 px, and the puck gets past the
lip). M5 Y. M6 Y. M7 N (19.2-19.3 composer text snaps "Late! S" -> "Late! Save me a se" in one frame on the hero; puck dives through the lip;
dashed radial ring 18.6-18.8 reads as a spinner/firework). M8 Y (token becomes the lip, VFX draw with end glints and one sweep). M9 Y (word by
word). M10 board.
Slop / cheap / unclear: the dashed burst ring (18.6-18.8); the rewind is a 0.2 s mint line, not a readable replay; the touch dot turns into a
grey disc at 20.0 s and 21.4 s.
SEEN ONLY FRAME BY FRAME: sweep streak overshoots the lip's left cap (18.7 s); a space before the caret in "Late! S |" (18.1-18.9 s).
FIX (6 items):
1. 20.2-20.8 s: the puck stops OUTSIDE the lip (its bottom edge on the lip top, centre y <= 150 px at 1080), squashes ~15 % flat, a mint ripple
   runs out along the lip from the contact (0.25 s), then it backs up 60 px and fades; it never covers the address pill -> Motion designer
2. 20.0-20.9 s: the card SHELL stretches 80 px (40 css) under the lip with a soft mint overscroll glow (~0.4 alpha) between lip and page, then
   springs back with 6 % overshoot (now only the bubbles shift ~20 px) -> Motion designer
3. 19.0-19.4 s rewind: 0.4 s, the mint scan rises bottom-up and the letters refill one by one behind it (0.03 s apart) with a small rewind tick;
   no one-frame text swap -> Motion designer
4. 18.1-18.8 s: park the peeking puck above the card edge (centre y <= 170 px) so "trip.chat" and the landing chip stay clear; when the lip
   lands (18.5 s) the lip PUSHES the puck up 60 px (ease-out) before it fades; delete the dashed radial ring -> Motion designer / Art director
5. Material and spread: contact shadow under the card (ellipse, ~0.35 alpha, 40 px blur) and the house look's warm ground pool; move card +
   code down so the hero spans ~20-70 % of the height (now 11-64 %, bottom 1560-1920 px empty) -> Art director
6. Re-shoot the proof through "stays put" (to ~22.6 s): mint glow on the composer field (~0.5 alpha, held 0.9 s); dimmed code keeps >= 3:1;
   the touch dot fades to alpha 0, not to a grey disc -> Motion designer
CRITIC: proof NOT YET (35/50 build score; re-proof after fixes 1-4, LOOK and MOTION each need 7+).

## Critic on the motion proof, round 2 (18 Dec)
CLIENT NOTES: 0 of 0 hold (no draft yet). LOCKED: 0 of 0 hold (no locked list yet).
PROOF REVIEW (studio critic, independent session, 18 Dec 2026; 81-motion-proof-v2.mp4, 18.5-23.4 s, watched at 360 px, then full size only to locate):
GRADE: LOOK 7, MOTION 7 (sheet 18 Dec; weakest: MOTION, 20.8-21.2 s, the puck stops ~40 px ABOVE the lip, so "the lip stops it" is implied, not seen).
Build score: board STORY 8 + CLARITY 8 + SOUND plan 7 + proof LOOK 7 + MOTION 7 = 37/50, under 40: NO BUILD on this proof (second and last proof round: owner chat decides).
Round-1 fixes: 1 PARTIAL (puck stays clear of "trip.chat" and a mint ripple runs out along the lip 20.9-21.1, but the puck's bottom edge stops at
y ~160 px while the lip top is at ~200 px: it flattens ~14 % in mid-air and never touches). 2 FIXED (content stretches under the lip with a mint
glow band and springs back, 20.8-21.5). 3 FIXED (19.9-20.4 letters refill one by one behind the rising mint scan; no one-frame swap). 4 FIXED (puck
parked above the edge 18.5-19.0, pushed up and out when the lip lands; dashed ring gone). 5 PARTIAL (card 10-65 % of height, code to 75 %, bottom
1600-1920 px still empty near-black #04031x; no warm pool is visible on the ground and the contact shadow does not read at 360 px). 6 PARTIAL
(field glow on "stays" 23.03, held 0.77 s to the send; dimmed code ~3:1 OK; the touch dot still fades through a grey disc to a dark disc on the
card centre, 21.3-21.6).
LOOK: L1 Y. L2 Y (ground #110e1d family, hero #2b3a6b). L3 Y (mint only). L4 N (glossy body, but no visible contact shadow or warm ground pool at
phone size: the card floats). L5 Y (puck, dot, code card, caption). L6 Y. L7 Y. L8 Y (code mono ~40 px; dimmed line ~3:1). L9 Y (the contain chip
crosses the pill only in transit, 19.0-19.1). L10 weaker than Ref 42: no warm light on the ground, bottom fifth empty.
MOTION: M1 Y (stretch 20.8-21.5 then the composer holds still with the glow). M2 Y. M3 Y. M4 N (contain -> lip Y, swipe -> stretch Y; puck ->
lip has no contact, so the reaction has no cause). M5 Y (lip, then the field on "stays"). M6 Y. M7 N (dot greys then leaves a dark disc on the
hero centre 21.3-21.6; the puck greys as it exits 21.23-21.3). M8 Y. M9 Y. M10 board.
SEEN ONLY FRAME BY FRAME: a one-letter gap before the caret while the rewind refills ("Late! Save me  |", 20.0-20.3).
FIX (5 items, most important first):
1. 20.8-21.2 s: drop the puck until its bottom edge sits ON the lip top (bottom ~y 200 px at 1080, ~40 px lower than now), flatten 15 % only while
   in contact, start the mint ripple from the contact point on that frame, then back up 60 px and fade -> Motion designer
2. Ground: the house look's warm pool (sand/amber, ~0.25 alpha, ellipse ~900 x 260 px) under the card at y ~1300-1560 and a contact shadow that
   reads at 360 px (~0.45 alpha, 40 px blur, offset 24 px); move card + code down ~120 px so the bottom empty band is under 12 % -> Art director
3. 21.3-21.6 s: fade the touch dot AND its shadow/halo together to alpha 0 in 0.2 s (no grey or dark disc on the card); same for the puck's
   exit (alpha only, no greying) -> Motion designer
4. 23.03-23.8 s: hold the "stays" field glow 0.9 s (send at >= 23.93) -> Motion designer
5. Rewind 20.0-20.3: keep the caret flush after the last refilled letter (no space before the caret) -> Motion designer
CRITIC: proof NOT YET (37/50 build score). Fixes 1-3 are small and are the 3 points that block 40; owner chat decides whether they go into the build
without a third proof.
