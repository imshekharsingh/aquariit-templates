# showreel-82-signpad: STORYBOARD v1 (19 Dec 2026, web, post Sun 20 Dec 14:00 IST; day-ahead build 19 Dec 11:00 IST)

New scene from scratch (storyboard-first rule 2). Read first: CLAUDE.md, design/core.md (12 principles), design/grade-sheet.md, design/house-looks.json.

## Idea in one line
You sign for a parcel with your finger on a web page, the page scrolls under your finger and the signature snaps off halfway; one CSS line on the
pad (`touch-action: none`) tells the browser the finger is a pen there, so the stroke runs clean and the page stays still.

## Topic test (core 1)
A fault the viewer caused with their own finger (drawing a signature on a delivery / rental / KYC web page) on their own phone. Felt loss: the
signature breaks, you clear and retry. Searchable words: "signature pad scrolls page", "page scrolls when drawing on canvas", "touch-action none".
Sequel of the winner theme "page moves under your thumb" (number wiggle mould: one visible fault, one calming fix). Not used before: 43-tapzoom used
`touch-action: manipulation` (double-tap zoom); this is `none` on a drawing surface, a different fault and a different value.

## Facts (primary source, read 19 Dec 2026, MDN content repo files/en-us/web/css/touch-action/index.md + element/pointercancel_event)
- "By default, panning (scrolling) and pinching gestures are handled exclusively by the browser. An application using Pointer events will receive
  a pointercancel event when the browser starts handling a touch gesture." (= the stroke stops: the page took the finger.)
- `none`: "Disable browser handling of all panning and zooming gestures."
- "The most common usage is to disable all gestures on an element ... that provides its own dragging and zooming behavior, such as a map or game surface."
- pointercancel fires "if after the pointerdown event is fired, the pointer is then used to manipulate the viewport by panning, zooming, or scrolling."
- Baseline (widely available). On screen (valid CSS): `.pad {` / `touch-action: none;` / `}`. Said: "touch action, none".
- Accessibility note (MDN): `none` also blocks pinch zoom ON THAT ELEMENT only; we put it on the pad, never on the page (caption says "on the pad only").

## Script (5 lines, 55 words; to be timed on the real voice, Voice check; speeds 0.85-0.95)
1. "You go to sign for your parcel, and the whole page scrolls away." (13)
2. "Your signature snaps off halfway. Clear it, try again. Same thing." (11)
3. "The phone reads your finger as a scroll, not a pen." (11)   [one breath before this line]
4. "One line on the pad fixes it: touch action, none." (10)
5. "Now your finger just draws, and the page stays put." (10)
Planned voice.at 0.3 / 4.8 / 9.9 / 13.6 / 17.7, DUR about 22.8 s, last word about 21.3 s (1.5 s end hold). ~2.5 w/s planned, slowed on the voice.
Term only from 13.6 s (after the turn). The topic in plain words ("page scrolls", "sign") is said at 1-3 s.

Hook: (caption at 0.0 s, 5 words) "You signed. The page scrolled." -> stays 0.0-3.4 s. Second person + physical action + wrong result, no jargon.
Opening count (things on screen at 1.5 s): 3 = the delivery page with its pad (hero), the touch dot with the broken ink tail, the hook.

## The world (one world, css px on the 540 x 960 stage; house look web-ink-vermilion, the studio default since the client's pick B this morning)
- GROUND: ink #10111d with its own lifted pool (#191a2e) under the card (C7), grain on.
- PAGE CARD (context): a glossy phone web page "Parcel delivery" x 60-480 (420 wide), y 230-700 at rest, surface #262839 -> #1a1b28, 1 px top-left
  rim (#ffc9b5 at .35), contact shadow tinted #02020a. Top: a small address pill "track.parcel" (22 css, soft #8a8aa0), a line "Parcel A27 · Sign
  to receive" (Sora 700 26 css, text #f4f2ee). Right edge: the page's SCROLL RAIL (a slim 6 css pill, soft #8a8aa0 at .5) = the browser's scroll.
- HERO: the SIGNATURE PAD, a sheet of paper #f4f2ee (the brightest material, L .96) x 90-450, y 340-560, with a hairline baseline and a small "x"
  at its left, top-lit gradient, specular line on its top edge, contact shadow on the page. The INK is the hero hue vermilion #f0603a (stroke 5 css,
  round caps, a slight pressure taper). The ink line is the story's own object (C1).
- BUTTONS under the pad, y 590-640: "Clear" (text button, soft) at x 100-200; "Confirm" (vermilion fill #f0603a -> #c8401f, paper text) x 300-450,
  greyed (.45) while the pad is empty or broken.
- TOUCH DOT (the finger, no drawn hand): a paper-white dot 26 css with a soft halo and a 3-dot fading trail; it fades by alpha only (no grey disc).
- CODE CARD (from 13.4 s): deals UP out of the pad's bottom edge (RS-48-5 a source releases the item) to x 60-480, y 712-780, surface #1a1b28 with
  a 1 px rim, mono 22 css (44 px): `.pad {` / `  touch-action: none;` / `}` (21 chars on line 2 x 13.2 css = 277 css: fits easily).
  The token `none` uses the hero hue's lighter step on a key box (C6).
- Hook text: top band y 100-170, Sora 800 40 css, 2 lines "You signed." / "The page scrolled." with "scrolled." in vermilion on a key box.
- Caption pill y 800 (kit captions). Nothing important under y 790.

## Frames (every change is a hand-over in the hero spot; one camera move per section change, never a cut, fade or pan between static cards)
| # | Time | Voice | Hero spot | What acts / travels / reacts | Hand-over out |
|---|------|-------|-----------|-------------------------------|---------------|
| 1 | 0.0-4.7 | L1 "You go to sign for your parcel, and the whole page scrolls away." | Pad | FRAME 0 finished and mid-fault: the ink already reads "Ash" in a looping hand from the "x", the dot is mid-stroke heading down-right, the page is already 40 css above rest (scrolling), the rail is lit and 30 % down. 0.0-0.6 s: the dot keeps dragging down; the page (pad with it) keeps sliding UP under the finger, so the dot's path on the paper runs off the pad's bottom edge; the ink line stops dead at the frame the page started moving with a tiny ragged end (pointercancel); the dot keeps going with NO ink (its trail turns hollow). 0.6 s: the dot lifts (alpha fade); the page coasts and settles 120 css higher with the pad half under the hook band... then eases back to rest (the user scrolls back) by 2.4 s, showing the broken "Ash-" with its ragged tail. On "scrolls away" (~3.3 s) the rail pulses paper-white once. | the broken signature holds; Confirm stays greyed |
| 2 | 4.7-9.4 | L2 "Your signature snaps off halfway. Clear it, try again. Same thing." | Pad | On "snaps off" (~5.4 s) the ragged end flicks: a small vermilion spark breaks off the tail and falls (the snap made visible). 6.3-6.6 s: GRASP landing, pad still. On "Clear it" (~6.9 s) Clear presses (dip 2 css), the ink wipes left-to-right off the paper (a paper-white wipe 0.3 s). On "try again" (~7.6 s) the dot lands at the "x", draws "A" cleanly (0.4 s), starts the "s" and the page lurches up 60 css again: the ink snaps again at the same spot, the rail lights. "Same thing." (~8.6 s): the page settles back on the one broken "As-" (the first attempt was cleared). | 9.0-9.7 s: the breath: everything still, light dims 15 %, only the rail keeps a slow glow |
| 3 | 9.7-13.3 | L3 "The phone reads your finger as a scroll, not a pen." | Pad + rail (CAMERA: one push-in 1.0 -> 1.22 toward the pad's right half, 9.7-10.5 s) | The dot touches down on the pad and drags slowly (0.8 s); as it moves, a paper-white "scroll" arrow ghost (vertical double chevron) rises out of the rail and SNAGS the dot's trail: the trail bends toward the rail (the browser grabs the finger), the ink stops; a small chip "scroll" (Sora 800 28 css, paper on #262839) deals out of the rail on "scroll" (~11.0 s). On "not a pen" (~12.3 s) a chip "pen" (vermilion key box) appears beside the dot, greyed and struck out. | 12.9-13.4 s: camera eases back to 1.0 (the one move back), chips fold into the rail, the dot fades |
| 4 | 13.4-17.5 | L4 "One line on the pad fixes it: touch action, none." | Code card under the pad | 13.4 s: the code card deals UP out of the pad's bottom edge to y 712-780 (PV.drop with spring). `.pad {` types (13.6 s): `.pad` lights and a hairline traces the paper's outline (the selector names the pad). Line 2 types on "touch action" (14.8 s). On "none" (~16.0 s) the token `none` lifts out of line 2 (PT.act), travels on an arc to the pad's top-right corner and becomes a mint SEAL: PV.draw traces the pad's whole edge with the light pen (0.55 s, mint #5fd3a0, the tip brightest), one sweep across the paper, settle + bloom; the rail beside the pad dims to .2 (the browser lets go of the pad). The line glows while it acts, dims after. | 17.1 s: code card dims in place (>= 3:1); light returns to the pad |
| 5 | 17.5-22.8 | L5 "Now your finger just draws, and the page stays put." | Pad | 17.6 s: the dot lands at the "x". On "just draws" (18.0-19.6 s) it draws the whole signature "Asha" in one smooth looping stroke with a pressure taper (1.5 s, eased, the ink tip has a tiny highlight); the page does not move a pixel (the rail stays dim; the hook band and pill are still: proof by stillness). GRASP 3, the aha: 19.6-20.6 s the dot lifts, the finished signature holds still, a mint underline draws under it (0.3 s). On "stays put" (~20.9 s) Confirm lights from grey to vermilion and presses; a mint tick lands on it: "Signed" (RS-48-4 a tick lands). End hold 21.3-22.8 s: paper breathes (specular drifts), the ink catches the light. | loop: the dot re-enters mid-stroke for frame 0 |

## Pace (core 5; storyboard-first 11)
| time | GRASP / FLOW | eye must take in | hero | side pieces | voice |
|---|---|---|---|---|---|
| 0.0-0.6 | FLOW | the drag, page sliding | pad moving with the page | dot drags, rail moves | talking |
| 0.6-2.6 | FLOW | page settles back | pad returns to rest | rail settles | talking |
| 2.6-4.7 | GRASP 1 (the fault) | broken "Ash-" with ragged end | still, large | quiet; rail one pulse on "scrolls away" | talking, slow |
| 4.7-6.3 | FLOW | the snap spark | still | spark falls | talking |
| 6.3-6.8 | landing | broken line | still | quiet | short pause |
| 6.8-9.0 | FLOW | clear, retry, snaps again | pad lurches 60 css and back | dot, Clear | talking |
| 9.0-9.7 | breath | nothing new | still | quiet | PAUSE |
| 9.7-12.9 | GRASP 2 (the turn) | the rail grabs the finger: "scroll, not a pen" | still, camera pushed in | chips deal from the rail, dot slow | talking, slow |
| 12.9-15.9 | FLOW | camera back, code arrives | still | code card drops from the pad | talking |
| 15.9-16.6 | FLOW (draw 0.55 s) | none -> mint seal on the pad | still | token arc, PV.draw on the pad edge | talking |
| 16.6-17.6 | landing | sealed pad, rail dims | still | code dims | short pause |
| 17.6-19.6 | FLOW | the smooth signature | still | dot draws | talking |
| 19.6-20.6 | GRASP 3 (the aha, slowest) | finished signature, page did not move | still, large | none | PAUSE |
| 20.6-22.8 | FLOW then rest | Confirm, "Signed" tick | still | Confirm button | last word ~21.3 |
Read time: hook 5 words 0.0-3.4 s (needs 2.2 s); chips "scroll" 11.0-12.9 / "pen" 12.3-12.9 (1 word each: 0.83 s needed, "pen" gets 0.6 s -> start "pen" at 12.1 s); code 3 lines 13.6-22.8 s.

## Roles (storyboard-first 7a)
- Touch dot: the viewer's finger (no hand).
- Scroll rail: the browser's scroll, the villain; it grabs the finger (turn), then lets go (fix).
- Clear button: the retry, which makes "same thing" visible.
- Code card: the fix; its token becomes the seal on the pad.
- Confirm button: the result (the job gets done).
At most 4 side pieces at once (dot, rail, chips, Clear / code card).

## Code acts (storyboard-first 7b; K2 PT.lines + PT.act)
- `.pad {`: `.pad` lights and a hairline traces the paper outline (the selector names the pad).
- `touch-action: none;`: `none` leaves the line, arcs to the pad and is drawn on as the mint seal around the pad (K11 PV.draw); the rail lets go.
- `}`: closes quietly, dims with the card.

## Kit pieces (storyboard-first 9; today's audit inputs, weekly-audit.md "TODAY'S BUILD INPUTS 19 Dec")
- K11 VFX hero draw (PV.draw): the mint seal drawn around the pad at 15.9-16.5 s (the fix arriving), from the key-light side (top-left); next GRASP is the
  landing at 16.6 s. Not at 0.0 s.
- K11b PV.drop: the code card drops/springs out of the pad's bottom edge at 13.4 s; the "scroll" chip drops out of the rail at 11.0 s.
- K1 scene light (PX): the paper is the light (data-hero on the pad); page edges, rail, buttons and the code card catch it; waves on the snap and the seal.
- K2 code that acts (PT): as above.
- K3 colour (PC.use): house look web-ink-vermilion set (ground #10111d, hero vermilion #f0603a only on the ink + Confirm, paper #f4f2ee, mint #5fd3a0 only on the
  seal / underline / tick, neutrals tinted from the ground).
- PB beats: travel (token), become (token -> seal), deal (chips, code card), hold (grasp). Kit sound PS: score tense (0-9.7) -> lift (seal 16 s) -> resolve (Confirm 20.9 s).
Ref patterns: RS-48-5 (a source releases the item: the code card rises out of the pad), RS-48-4 (a tick lands: "Signed" on Confirm), RS-47-2 not used (no
value readout in this story: the stroke is the readout).

## Direction per beat (rule 10)
1. movement: the drag eases in, the page slides with inertia and settles with a 4 % overshoot; light: the ink tip, then the ragged end; camera still; sound: soft pen scratch that cuts dead with the ink + a scroll whoosh.
2. movement: the spark breaks with anticipation (the tail bends 2 css, then snaps); the Clear wipe eases; light: the ragged end, then the paper; sound: a small dry snap on "snaps", a paper wipe on "Clear", a second snap on the retry.
3. movement: one push-in (eased 0.8 s), the trail bends slowly toward the rail; light: the rail grabbing; sound: a low ratchet as the rail grabs.
4. movement: code card drops with a spring, token arc 0.5 s ease in-out, light-pen trace 0.55 s; light: the token, then the seal; sound: typing ticks (end by 15.6 s), a bright latch on the seal.
5. movement: one continuous eased stroke, then stillness; light: the ink tip, then the whole signature; sound: a smooth pen glide (no cut), mint chime on "stays put" + Confirm press + channel signature.

## Colour story (colour study rules C1-C7)
Ground ink #10111d with its own pool (#191a2e). Page card #262839 (tinted neutral). Paper #f4f2ee (top L). Hero hue vermilion #f0603a ONLY on the ink and Confirm
(5-10 % of the frame). Signal mint #5fd3a0 ONLY on the seal, the underline and the tick (<= 2 %). No sand, no coral, no amber.

## Sound plan
Bed ~6 dB under the voice, room tone on; PS score tense (0-9.7 s) -> lift (16.0 s seal) -> resolve (20.9 s Confirm). Hits only on picture events above, gains so no hit is
more than 6.5 dB over the bed (stems); key words "scrolls away", "snaps off", "scroll", "none", "stays put" ducked clear. At most 3 sounds in any second (typing ticks stop
before the 16.0 s latch). Signature once at Confirm.

## Checks this board must meet
Frame 0 finished and mid-fault (ink "Ash" on the paper, dot mid-stroke, page moving, hook on; nothing draws in at 0.0); hook by 0.5 s; text 36 px+ at 1080 as drawn; text
inside x 30-510 / y 90-790; SPREAD (page card y 24-73 %, code card 74-81 %); no drawn hands, no real logos or brands; FLICKER: the Clear wipe is an eased 0.3 s wipe.

## Critic on board v1
CLIENT NOTES: 0 of 0 hold (board, no draft yet). LOCKED: 0 of 0 hold (no locked list yet; no review/web/showreel-82-signpad.md yet).
BOARD REVIEW (studio critic, independent session, 19 Dec 2026): GRADE: STORY 8, LOOK proof pending, MOTION proof pending, SOUND plan 8, CLARITY 8
= board 16/20 (sheet 18 Dec; weakest: STORY S10, 55 words cannot fit the board's own times at ~2.3 w/s; the beat times hold only at 2.9-3.8 w/s per line).
Roles, Code acts, Kit pieces (K11, K11b, K1, K2, K3, PB, PS), Hook, Direction per beat and Pace lines: all present (rules 7-11 hold). House look
web-ink-vermilion is in house-looks.json (client pick B, 19 Dec 09:06 IST).
STORY: S1 Y (own finger, own phone, a parcel signature). S2 Y (0.0: ink on the paper, dot mid-stroke, page 40 css off rest and moving, hook on;
nothing draws in). S3 Y (0.0 "You signed. The page scrolled.": you + action + wrong result, 5 words, no jargon). S4 Y (0.5: displaced page +
broken ink + hook). S5 Y. S6 Y (9.0-9.7 breath). S7 Y (20.9 "stays put" with Confirm lighting on the word; the stillness proof is 17.6-20.6).
S8 Y (last line plain and quotable; the sendable line is really L4). S9 N (4.7-5.4 "snaps off halfway" and 7.6 a clean "A" then a break on the
"s": the quoted MDN lines say the browser takes the touch "when the browser starts handling a touch gesture", i.e. at the first move of a drag
that can pan, so the stroke dies within its first few px, not after a letter; every other quote and the Baseline / pad-only notes hold).
S10 N (55 words, voice.at 0.3 -> last word 21.3 = 2.62 w/s overall; per line with the pace map's pauses: L1 2.9, L2 3.0, L3 3.2, L4 ~3.8 ("none"
at 16.0), L5 "and the page stays put" in 20.6-21.3 = 7 w/s after a mid-sentence pause; at 2.3 w/s speech alone is ~24 s + ~3 s of pauses).
CLARITY: C1 Y. C2 Y (hook 40 css, chips 28 css, code 22 css). C3 N (12.1-12.9 "pen" chip 0.8 s < 0.83 s needed, and the frame table still says
12.3). C4 Y (text x 30-510 / y 90-790). C5 Y (17.6-19.6 whole signature, page and rail still). C6 Y (term 13.6, after the 9.7 turn; token ->
seal, rail dims). C7 Y (captions + broken ink + chips carry it; see fix 5 on the rail's size). C8 N (0.4-2.4: page card lifts 120 css, top to
y ~110, under the hook band y 100-170 while the hook is up; 13.4-22.8: three code lines at 22 css need ~110 css with padding, the card is y 712-780
= 68 css; header "Parcel A27 · Sign to receive" Sora 700 26 css is ~28 chars ~410 css in a 420-wide card). C9 Y ("Signed" on Confirm 21.0-22.8,
1 word). C10 Y ("Drawing a signature with your finger on a web page scrolls the page and breaks the stroke; touch-action: none on the pad
makes the finger draw and the page stay still.").
SOUND plan: So1 N (5.4 the dry snap sits ON "snaps"; 20.9 chime + Confirm press + signature sit ON "stays put", the last words). So2 Y (bed ~6 dB
under the voice). So3 Y (every hit tied to a picture event in Direction). So4 Y (<= 6.5 dB over the bed, stems). So5 Y (tense 0-9.7, lift 16.0,
resolve 20.9). So6 Y (once, at Confirm). So7 Y (room tone on). So8 Y (gate, pending). So9 N (20.9: chime + press + signature + the tick's PB
landing; 16.0-17.0: token travel + latch + seal draw + PS lift, with the kit's automatic sounds not counted). So10 Y.
Verdict: BUILD (STORY + CLARITY 16, neither under 7), with fixes 1-4 in the board before the proof (fix 2 changes frame 0 and L2; fix 4 is the proof moment).
Motion proof: the word "none" through the end of the clean signature, ~4.5 s (board times 15.9-20.6; retimed by fix 1): token lifts, arcs, the
mint seal is drawn around the pad, the rail dims, then the finger draws "Asha" in one stroke with the page dead still, held on GRASP 3.
FIX (6 items, most important first):
1. Voice: cut to ~46 words and retime voice.at on the real voice (speeds 0.85-0.95, ~2.3 w/s): e.g. L1 "You sign for your parcel, and the page
   scrolls away." (10), L3 "Your phone reads that as a scroll, not a pen." (10), L5 "Now your finger draws, the page stays put." (9); L2 per
   fix 2. The GRASP 3 pause goes AFTER "put" (hold >= 0.8 s), never mid-line; DUR ~24.5-25 s, last word 1.2-1.5 s before the end -> Scriptwriter
2. Fact: show the break where the source puts it. Either the Scout records a real phone test (a plain canvas pad, default touch-action) that shows
   a mid-stroke break and notes it here, or: frame 0 = two or three dead ticks (each <= 15 css) at the "x" and the page sliding; the 7.6 s retry =
   the dot lands, ~10 css of ink, the page lurches; L2 like "You get one little tick, then the page moves. Same thing." -> Scout / Scriptwriter
3. Text fit: page lift at 0.0-2.4 capped so the card top stays >= y 180 (lift <= 50 css, or the hook band moves to y 60-130 above it); code on ONE
   line `.pad { touch-action: none; }` mono 20 css (40 px; 28 chars ~336 css in ~380 css inner), card y 712-780 kept (or 3 lines in a 110 css card
   with the page card raised so it ends <= y 786); header "Sign for parcel A27" Sora 700 22 css (~260 css) -> Art director
4. Seal timing (the proof moment): the token lifts on "none", arcs 0.35 s, then PV.draw 0.55 s = word + 0.9 s; the landing hold starts on the
   draw's last frame and lasts >= 0.5 s; line 2 stays lit until the draw ends, then dims (>= 3:1). Now 15.9-16.5 cannot hold a 0.5 s arc plus a
   0.55 s draw -> Motion designer
5. GRASP 2 (9.7-12.9) is busy for a grasp (camera push, arrow ghost, trail bend, two chips): do the push 9.4-10.0 in the flow, the snag 10.0-10.8,
   then hold still 10.8-12.9 with only the chips; "pen" chip from 12.0, both chips held to >= 12.9 (0.83 s); the rail 12 css wide, thumb ~120 css,
   paper at .8 while lit, so the villain reads at 360 px (6 css at .5 is ~4 px on a phone) -> Motion designer / Art director
6. Sound: no hit on a key word: the snap 0.05 s after "off" ends, the chime after "put" ends; the channel signature into the end hold (~1 s after
   the last word) so no second has more than 3 element sounds; list the kit's automatic sounds (PB travel/land, PV.draw, PX waves) in the 16-17 s
   and 21 s counts -> Sound designer
CRITIC: board BUILD (proof pending; not a READY).

## Board v2 (builder, 19 Dec ~11:40 IST): critic fixes 1-6 taken
1. Script, 50 words (time on the real voice; speeds .85-.95; GRASP 3 pause after "put"):
   L1 "You sign for your parcel, and the page scrolls away." (10)
   L2 "You get one tiny tick of ink, that's it. Try again, same thing." (11)
   L3 "Your phone reads that as a scroll, not a pen." (10)   [breath before]
   L4 "One line on the pad fixes it: touch action, none." (10)
   L5 "Now your finger draws, the page stays put." (9)
   Planned at 0.3 / 4.2 / 8.6 / 12.2 / 16.4; DUR about 22.5 s; last word ~20.2 s, then the aha hold and end hold.
2. Fact-true picture (MDN: the browser takes the touch as soon as it starts panning, pointercancel): the ink dies in its first few pixels.
   Frame 0 = ONE tiny vermilion tick (about 12 css) at the "x" with a ragged end, the dot already 70 css past it on the pad and moving, the page
   content sliding up WITH the finger (a pan moves the page with the finger, so the dot and the pad travel together). The retry (L2) gets another
   ~10 css tick before the page lurches. Nothing says "halfway". Clear is dropped from the voice (the retry starts with Clear pressed silently).
3. Layout: the page is a phone viewport card x 60-480, y 200-640 (440 tall); its address bar stays fixed and the CONTENT scrolls under it, so the
   card never rises under the hook band (hook y 90-180). Header "Sign for parcel A27" Sora 700 22 css. Code on ONE line `.pad { touch-action: none; }`,
   DM Mono 20 css (~336 css), card x 60-480, y 652-716 (caption pill at ~754 stays clear).
4. Seal timing: `none` lifts on its word, arcs 0.35 s into the pad's corner, then PV.draw traces the seal 0.55 s; the landing hold starts on the
   draw's last frame (>= 0.5 s); code line glows until the draw ends, then dims.
5. GRASP 2: camera push 1.0 -> 1.2 in the breath (just before L3), the snag (a paper-white link from the rail thumb to the dot, the trail bends) in
   the first 0.8 s of L3, then still with only the chips moving; "pen" chip from L3 start + 2.2 s (>= 0.9 s up). Scroll rail 12 css wide,
   thumb 110 css, paper at .8 when lit.
6. Sound: snap 0.05 s after "tick" ends; chime and the channel signature in the end hold, after "put"; typing ticks end 0.4 s before the seal latch;
   counted with the kit's automatic sounds: <= 3 element sounds per second.
Proof moment: from "none" through the clean signature (about 15.0-19.5 s on the planned times).

## Critic on board v2 + motion proof v1
CLIENT NOTES: 0 of 0 hold (board + proof, no draft yet). LOCKED: 0 of 0 hold (no review/web/showreel-82-signpad.md yet; the builder's hand-off is "Board v2" above).
PROOF REVIEW (studio critic, independent session, 19 Dec 2026): GRADE: STORY 9, LOOK 7, MOTION 9, SOUND plan 10, CLARITY 9 = build score 44/50
(sheet 18 Dec; STORY/CLARITY/SOUND from the board v2 text, LOOK/MOTION from 82-motion-proof-v1.mp4 watched at 360 wide at 8 fps and 10 fps, then full size
to locate; proof t + 14.8 = scene time; weakest: LOOK, 14.8-19.8 clipped header + violet band + see-through "none" at the corner, fixes 1, 3, 4).
Measured: ground L .14-.17 hue 274-279 C .03 (bottom corners L .11), paper #fdfcf5 L .98, ink / Signed #ed4825 C .21 hue 33, greyed Confirm L .33 C .017,
code card tinted hue 209-239 C .03 while lit, back to the ground hue 276 by 19.4. Page stillness 16.5-19.4: address bar and rail edges drift 3 px (invisible).
Kit / refs in the window: K2 PT.act (token leaves the line, 15.1) Y, K11 PV.draw seal (15.45-15.95) Y, K1 bloom + sweep (16.05) Y, K3 set Y;
RS-48-4 tick lands ("Signed" + mint tick 18.4) Y; RS-48-5 and PV.drop sit before the window (13.4 s), checked on the draft.
STORY (board v2): S1 Y. S2 Y (0.0: one 12 css tick at the "x", dot 70 css past it, content sliding; nothing draws in). S3 Y (hook unchanged, 5 words).
S4 Y (0.5: hook + tick + displaced dot; the tick alone is ~8 px at 360, the caption carries it). S5 Y. S6 Y (breath before L3 at 8.6). S7 Y (proof: the
token lifts 0.2 s after "none" at 15.1; the stroke starts on "draws" at 16.8). S8 Y. S9 Y (v2 fix 2: ink dies in its first px, matches the MDN
pointercancel quote; "halfway" gone). S10 N (planned per line: L1 2.8, L2 2.75, L3 10 words 8.6-~11.8 = 3.1 w/s, L4 2.6, L5 2.4; last word ~20.2 with
DUR 22.5 = 2.3 s before the end, rule 1.2-1.5 s).
LOOK (proof): L1 Y (16.2-19.8 one poster: paper pad the hero, one focal point). L2 Y (web-ink-vermilion as set, numbers above). L3 Y (mint owns 15.4-16.1,
vermilion owns 16.8-19.8; see fix 6 on the ring). L4 Y (top-lit paper, rim, contact shadow, specular sweep 16.05). L5 Y (code card, buttons, rail, dot,
caption: each has a job). L6 N (14.8-19.8: a violet lift band across the lower page card, x 600-1000 px, y 1180-1270, reads as a smear on the content
bars at 360). L7 N (15.4-15.7: the token sits see-through over the pad's top-right corner and the rail while the seal pen starts at the top-left;
visible at 360 in the 8 fps sheet). L8 Y (smallest text "Sign here" / code ~40 px at 1080). L9 N (14.8-19.8: the scrolled header's descenders show as
broken glyph marks just under the address bar, x 190-360 px, y 488-500). L10 Y (beside Ref 42 full-41.50s at the same kind of moment, held 19.4;
weaker: Ref 42 has one accent on a calm card, ours adds a full-glow mint ring and a violet band; side image kept at /tmp only, not saved to review/).
MOTION (proof): M1 N (15.95-16.2: the seal's landing hold is ~0.25 s and busy (tick cut, sweep, dot landing), board v2 fix 4 asked >= 0.5 s still; the
aha hold 18.5-19.8 holds). M2 Y (eased token arc 15.1-15.4, eased stroke 16.8-17.7, Confirm press 18.2). M3 Y (no cut, fade or pan). M4 Y ("none":
token acts, travels, seal reacts; "draws": dot, ink, page stays). M5 Y. M6 Y (no still over 1.5 s outside the aha). M7 Y (see frame by frame).
M8 Y (the token leaves the line and seals the pad). M9 Y (caption words light on their placeholder times: "none." 14.9, "draws," 16.8, "stays put." 17.1).
M10 Y (carried from the board: rests on "Signed" and loops to frame 0).
SOUND plan (board v2): So1 Y (snap after "tick", chime after "put"). So2 Y. So3 Y (the proof puts Confirm and the tick after "put" too, 18.2-18.4).
So4 Y. So5 Y. So6 Y (signature in the end hold). So7 Y. So8 Y (gate pending). So9 Y (counted with the kit's sounds). So10 Y (plan: tense, lift, resolve).
CLARITY (board v2, checked on the proof): C1 Y. C2 Y ("none." caption + token). C3 Y ("pen" chip >= 0.9 s, hook 3.4 s). C4 Y (caption at ~782 css,
inside 790). C5 Y (16.8-17.7 the whole signature, page still). C6 Y. C7 Y. C8 N (14.8-19.8: the header text cut by the address bar, as L9).
C9 Y ("Signed" 18.4 on). C10 Y ("Drawing a signature with your finger scrolls the page so only a tick of ink lands; touch-action: none on the pad lets
the finger draw and the page stay put.").
SEEN ONLY FRAME BY FRAME: 15.1-15.15 a doubled "none" (the lifted token over the line's fading copy); 16.0 the old tick cuts out in one frame and
16.27 flashes back for one frame (33 ms, on the hero); 17.2-17.5 the dot's grey trail discs sit on the ink like smudges; 16.5-19.4 the page drifts
3 px up (the board says "not a pixel").
FIX (6 items, most important first):
1. Token -> seal as one object: at 15.4 the token shrinks into the pen tip AT the corner it lands on and the seal is drawn from that corner (no
   see-through "none" left at the corner 15.4-15.7, no second start at the top-left); the line's copy blanks on the lift frame (15.1) -> Motion designer
2. Landing hold (v2 fix 4 not met): the seal ends 15.95 -> still hold >= 0.5 s with only the bloom; clear the old tick INSIDE the draw with the specular
   sweep as an eased 0.2 s wipe (no 1-frame cut at 16.0, no 1-frame return at 16.27); the dot lands after the hold (>= 16.45) -> Motion designer
3. Clipped header (14.8-19.8, x 190-360 px, y 488-500): scroll the content so "Sign for parcel A27" is either fully under the address bar (>= 10 px
   clear) or fully visible; give the bar's bottom edge a 12 px fade mask -> Art director (layout) / Motion designer (scroll offset)
4. Violet band (14.8-19.8, x 600-1000 px, y 1180-1270): move the lift pool under the pad (C7: the ground's own gradient under the hero, <= .2 alpha)
   or remove it; nothing lit on the content bars -> Art director
5. Pace: time on the real voice at .85-.90 so no line runs over ~2.6 w/s (L3 is planned at 3.1) and set DUR = last word + 1.4 s, with the aha hold
   (>= 0.8 s) and the Signed tick inside that 1.4 s (now 2.3 s planned) -> Scriptwriter
6. Hero finish: the "s" of the signature reads as a "z" ("Azha" at 360, 17.2-19.8): give it a round top loop; and dim the mint seal ring to ~.4 after
   its landing (from ~16.5) so vermilion owns the aha and mint returns only on the underline and tick (C1 signal <= 2 %) -> Motion designer / Art director
Weakest layer is LOOK at 7; to reach 8: fixes 1, 3, 4.
CRITIC: proof BUILD
