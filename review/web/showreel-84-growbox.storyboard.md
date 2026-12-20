# showreel-84-growbox: STORYBOARD v1 (20 Dec 2026, web, post Mon 21 Dec 14:00 IST; day-ahead build 20 Dec 11:00 IST)

New scene from scratch (storyboard-first rule 2). Read first: CLAUDE.md, design/core.md, design/grade-sheet.md, design/house-looks.json.
House look: web-ink-vermilion (studio default, client pick B 19 Dec); type, weights, hero sizes and spacing start from
review/web/looks/showreel-colour-study/proof.html (light Inter 600/700, flat surfaces, calm hero size), not from an older reel.

## Idea in one line
You type a long review on your phone and the box stays two lines tall, so every new line pushes the one before out of sight; one CSS line
(`field-sizing: content`) lets the box grow with your words, and the lost lines drop back into view.

## Topic test (core 1)
A fault the viewer caused with their own thumbs (typing a review / reply / delivery note in a web text box) on their own phone. Felt loss: you can't
reread what you wrote, you scroll inside a tiny box to check. Searchable words: "text box too small on phone", "textarea auto grow", "field-sizing".
Number-wiggle mould: one visible annoying fault, one calming fix that is satisfying to watch (the box grows, lines fall back in).
Never posted: showreel-51-fieldsize (29 Nov, old kit) was built as a backup and parked unposted; this is a new scene and a new story.
Fresh angle: as of Safari 26.2 and Firefox 152 it works in every major browser (Baseline), so "one line" is now true for everyone.

## Facts (primary sources, read 20 Dec 2026)
- MDN content repo files/en-us/web/css/reference/properties/field-sizing/index.md: "`field-sizing: content` overrides the default preferred sizing
  of form elements. This setting provides a way to configure text inputs to shrinkwrap their content and grow as more text is entered."
- Same page: `fixed` "Sets a fixed size for the element. This is the default value." (= "the box has a fixed size" is the default.)
- Same page, textarea: "If <textarea> elements are unable to grow due to a width constraint, they will start to grow in height to display
  additional rows of content. When a height constraint is then reached, they will then start to show a scrollbar." and "rows/cols ... have no effect"
  with content. Using max-height alongside is "quite effective" (post text mentions max-height as the cap).
- mdn/browser-compat-data css/properties/field-sizing.json: Chrome 123, Edge 123, Firefox 152, Safari 26.2 (iOS mirror), not experimental, standard track.
- On screen (valid CSS): `textarea {` / `  field-sizing: content;` / `}`. Said: "field sizing, content".

## Script (5 lines, 52 words; timed on the real voice, Voice check; speeds 0.85-0.95)
1. "You're typing a long review, and the box stays two lines tall." (12)
2. "Each new line pushes the last one out of sight." (10)
3. "The box has a fixed size, so it never grows." (10)   [one breath before this line]
4. "One line fixes it: field sizing, content." (7)
5. "Now the box grows with your words, and you can read it all." (13)  (send-worthy line; lands on the keep frame)
Planned voice.at 0.3 / 5.6 / 10.4 / 14.9 / 18.6; last word ~23.1; DUR ~24.5 (1.4 s end hold). ~2.3 w/s planned, slowed on the voice.
Term only from 14.9 s (after the turn at 10.4). Topic in plain words ("typing", "box", "out of sight") said in the first 9 s.

Hook (caption at 0.0 s, 6 words): "You typed. Your words slid away." -> stays 0.0-3.6 s (needs 2.5 s). Second person + physical action + wrong result, no jargon.
Opening count (things on screen at 1.5 s): 3 = the review page with its two-line box (hero), the keyboard with a lit key, the hook.

## The world (one world, css px on the 540 x 960 stage; house look web-ink-vermilion via PC.use; text 18 css+ = 36 px+)
- GROUND: ink #10111d with its own lifted pool (#191a2e, lift #4c468c haze) under the card, grain on.
- PAGE CARD (context): one phone web page x 70-470 (400 wide), y 210-640, radius 29, surface #262839 -> #1a1b28, 1 px top rim, contact shadow #02020a.
  Top bar "shop.review" (Inter 600 18 css, soft #8a8aa0). Product row y 262-310: a small jacket swatch tile (40 css, rounded, surface tone, no photo)
  + "Rate your jacket" (Inter 700 22 css, text #f4f2ee) + five small stars (4 lit paper, 1 soft).
- HERO: the TEXT BOX (textarea), paper #f4f2ee, x 90-450, starts at y 330 with height 2 lines: Inter 500 20 css, line-height 30, padding 12
  -> 84 css tall (y 330-414). Ink text #191a2e. Caret + focus ring (2 css) in vermilion #f0603a. A slim scroll thumb inside its right edge (soft).
  Hidden text = the earlier lines, clipped above the box's top edge (in the turn they show as an x-ray ghost stacked above the box).
  After the fix it grows to 5 lines (y 330-492), then 6 (y 330-522).
- SEND button under the box: vermilion pill "Post review" (Inter 700 18 css, paper text) x 300-450, y 432-474 at rest; it rides down as the box grows.
- KEYBOARD (the viewer's typing, no drawn hands): a compact phone keyboard x 60-480, y 660-790, surface #1a1b28, 3 rows of rounded keys
  (#262839, 18 css letters soft); the key being typed lifts and lights paper for 0.12 s. Leaves (slides down) at 14.6 s.
- CODE CARD (from 14.7 s): rises out of the keyboard's slot (RS-48-5 a source releases the item) to x 60-480, y 668-768, #1a1b28 with 1 px rim,
  JetBrains Mono 500 19 css (38 px): `textarea {` / `  field-sizing: content;` / `}` (24 chars x 11.4 = 274 css: fits). Token `content` mint text on a dark key box.
- HEIGHT BRACKET (turn and keep frame): a thin bracket on the box's right outside edge (x 458-470) from its top to its bottom with a chip:
  turn "fixed" (Inter 700 18 css, paper on #262839, a small lock pin); after the fix it stretches in mint to the new bottom with chip "fits".
- Hook band y 100-176, Inter 800 38 css, 2 lines "You typed." / "Your words slid away." ("slid away." in vermilion text, no pill behind it).
- Caption pill y 805 (PL.captions, y <= .795 of frame). Nothing important under y 795. Side buttons zone x > 500 kept clear.

## Frames (every change is a hand-over in the hero spot; one camera move for the turn, never a cut, fade or pan between static cards)
| # | Time | Voice | Hero spot | What acts / travels / reacts | Hand-over out |
|---|------|-------|-----------|-------------------------------|---------------|
| 1 | 0.0-5.4 | L1 "You're typing a long review, and the box stays two lines tall." | Box | FRAME 0 finished and mid-fault: the box holds 2 lines, line 3 half-typed ("so I'd siz|"), the top line already half cut by the box's top edge (mid-scroll), caret on, a key lit, hook on. Letters keep arriving (~9 chars/s), each lights its key. 0.9 s: the line wraps; the whole text slides up one line (0.28 s, eased), the top line slips under the box's top edge and is gone; the scroll thumb shrinks and drops. 3.0 s: a second wrap, same push. On "two lines tall" (~4.6 s) the box's outline brightens once (light on what the voice names). | text keeps arriving |
| 2 | 5.4-9.8 | L2 "Each new line pushes the last one out of sight." | Box | Typing goes on; 6.4 s wrap: on "pushes" the outgoing top line visibly gets shoved up and clipped (it rises 6 css above the edge with a soft fade inside the clip mask). 7.6-9.0 s ("out of sight"): the touch dot (paper dot 24 css, halo, no hand) lands in the box and drags down: the box scrolls back one line to show "The jacket fits well..." (you check), then the dot lifts and the next typed letter snaps the text back to the bottom (the annoying part). Scroll thumb follows. | 9.3-10.2 s breath: typing stops, caret blinks, keys idle-breathe, the box's light pulses slowly |
| 3 | 10.2-14.4 | L3 "The box has a fixed size, so it never grows." | Box (CAMERA: one push-in 1.0 -> 1.18 toward the box, 10.2-10.9 s) | X-RAY: on "the box" (~10.5 s) the hidden lines appear as ghosts stacked ABOVE the box's top edge (soft #8a8aa0 at .35, one by one, 0.12 s apart, each rising 6 css into place): the words still exist, the box just hides them. On "fixed size" (~11.6 s) the height bracket draws down the box's right edge (0.3 s) and the "fixed" chip with its lock pin drops beside it (PV.drop). On "never grows" (~13.3 s) the box's bottom edge bulges down 6 css under the text's push and snaps back with a stiff spring, the lock pin shakes once. | 14.0-14.6 s: camera eases back to 1.0; ghosts stay (dim .25); keyboard slides down out of frame |
| 4 | 14.6-18.4 | L4 "One line fixes it: field sizing, content." | Box + code card | 14.7 s: the code card rises out of the keyboard's slot (PV.drop with spring). `textarea {` types (14.9 s): `textarea` lights and a hairline traces the box's outline (the selector names the box). Line 2 types on "field sizing" (15.9 s). On "content" (~17.2 s) the token `content` lifts out of line 2 (PT.act), arcs up into the box's bottom edge; the box GROWS: PV.draw traces the box's new outline with a mint light pen (0.55 s, from the top-left key side) while the bottom edge eases down 3 lines (0.6 s); the ghost lines drop back INTO the box one by one (0.1 s apart) and turn ink; Send rides down with the reflow; the lock pin pops off the bracket and the bracket stretches in mint to the new bottom, chip flips "fixed" -> "fits". | 18.0 s: code card dims in place (>= 3:1); light returns to the box |
| 5 | 18.4-24.5 | L5 "Now the box grows with your words, and you can read it all." | Box | 18.6 s: typing resumes (caret types "Fast delivery too!" ~9 chars/s, no keyboard); on "grows" (~19.5 s) the text wraps and the box grows one more line live (0.3 s eased; Send rides down; the mint bracket stretches with it). On "your words" the newest line lights. KEEP FRAME 21.6-24.5 s (design-study 20 Dec): the whole review readable in one glance, the old 2-line height as a dimmed dashed outline inside the box top + "fixed" ghost chip (before) beside the mint bracket "fits" (after), the code line under it; nothing new enters; the box breathes (specular drifts), K1 light stays on it. On "read it all" (~22.8 s) a mint tick lands on Post review (cue 0.25 s after the last word). | loop: frame 0 is the 2-line box mid-type; the last frame cuts to it cleanly (both are the same page) |

## Pace (core 5; storyboard-first 11)
| time | GRASP / FLOW | eye must take in | hero | Moves (new move ~every 0.5 s) | Around the hero | voice |
|---|---|---|---|---|---|---|
| 0.0-2.6 | FLOW | typing, the push-out | box holds place, text slides up | letters arrive, keys light (each 0.12 s), wrap push 0.9 s, thumb drops | keys light in turn, caret | talking |
| 2.6-4.2 | FLOW | second push | box | wrap push 3.0 s, thumb, keys | keys, caret | talking |
| 4.2-5.4 | GRASP 1 (the fault, 1.0 s) | two lines, the top one clipped | still, large, outline lit 4.6 | letters still arrive | keys light, caret blinks | talking, slow |
| 5.4-7.6 | FLOW | the shove on "pushes" | box | wrap shove 6.4, letters, keys | keys, thumb | talking |
| 7.6-9.3 | FLOW | you scroll back to check, it snaps back | box scrolls 1 line and back | dot lands 7.6, drag 7.8-8.3, lift 8.6, snap 8.9 | thumb follows, keys idle | talking |
| 9.3-10.2 | breath | nothing new to read | still | caret blink, box light pulse, key idle breathe | keys breathe | PAUSE |
| 10.2-11.4 | FLOW | camera in, ghosts above the box | still, camera pushing | push-in 10.2-10.9, ghosts rise 10.5-11.0 (5 x 0.12 s) | keyboard dims to .6 | talking |
| 11.4-12.6 | GRASP 2 (the turn, 1.2 s) | "fixed": bracket + lock | still, large | bracket draws 11.6, chip drops 11.8, lock pin settles 12.1 | ghosts drift 2 css | talking, slow |
| 12.6-14.6 | FLOW | bulge and snap back, camera out | bottom edge bulges 13.3 | bulge 13.3, lock shake 13.5, camera back 14.0, keyboard out 14.3 | ghosts | talking |
| 14.6-17.1 | FLOW | code arrives, names the box | still | card rises 14.7, line 1 types 14.9, outline trace 15.2, line 2 types 15.9 | ghosts, bracket | talking |
| 17.1-17.9 | FLOW (draw 0.55 s) | content -> the box grows | grows 3 lines | token arc 17.2, PV.draw 17.3-17.85, ghosts drop 17.4-17.8, Send rides, bracket stretches | lock pops 17.5 | talking |
| 17.9-18.6 | GRASP 3 (the fix, 0.7 s) | the whole review back in view | still, large | chip flips "fits" 18.0, code card dims 18.1 | bracket glows | short pause |
| 18.6-21.6 | FLOW | grows live as you type | grows 1 line 19.5 | letters, wrap 19.5, Send rides, newest line lights 20.3 | bracket stretches | talking |
| 21.6-24.5 | KEEP FRAME | before vs after + code | still, breathing | tick on Post review 23.35, specular drift | nothing new enters | last word ~23.1 |
Read time: hook 6 words 0.0-3.6 s (needs 2.5 s); chip "fixed" 11.8-24.5 / "fits" 18.0-24.5 (1 word each); code 3 lines 14.9-24.5 s; typed text is not narrated read text (it is the object).

## Roles (storyboard-first 7a)
- Keyboard: the viewer's typing, the cause (each key lights as its letter lands); leaves before the fix and gives its slot to the code card.
- Touch dot: the viewer's thumb checking back (no hand).
- Scroll thumb: shows the hidden text exists (and that you must scroll).
- Ghost lines: the words that are still there but hidden (the turn's x-ray); they become the fix's reward when they drop back in.
- Height bracket + chip "fixed"/"fits": the mechanism (the default fixed size), then the result.
- Code card: the fix; its token goes into the box's edge.
- Post review button: the result, rides with the reflow, takes the final tick.
At most 4 side pieces at once (keyboard, thumb, ghosts, bracket / code card, bracket, ghosts, Send).

## Code acts (storyboard-first 7b; K2 PT.lines + PT.act)
- `textarea {`: `textarea` lights and a hairline traces the box's outline (the selector names the box).
- `field-sizing: content;`: `content` leaves the line, arcs into the box's bottom edge, and the box grows (PV.draw on the new outline), pulling the ghost lines back in.
- `}`: closes quietly, dims with the card.

## Kit pieces (storyboard-first 9; weekly-audit.md "TODAY'S BUILD INPUTS 20 Dec")
- K4 form light (PO, new today): the paper box (data-pc hero), the page card and code card (surface) lit as forms from the top-left key; nothing to call.
- K11 VFX hero draw (PV.draw): the box's grown outline drawn at 17.3-17.85 s (the fix arriving), from top-left; GRASP 3 starts at its end. Not at 0.0 s.
- K11b PV.drop: the code card rises/springs out of the keyboard slot (14.7 s); the "fixed" chip drops (11.8 s).
- K1 scene light (PX): the paper box is the light (data-hero); card edges, keys, bracket and code card catch it; waves on the shove, the bulge and the grow.
- K2 code that acts (PT): as above.
- K3 colour (PC.use('web-ink-vermilion' set)): ground #10111d, vermilion only on caret, focus ring and Post review; paper #f4f2ee box; mint #5fd3a0 only on
  content token, grown outline, bracket "fits" and the tick (<= 2 %); neutrals tinted from the ground.
- PB beats: travel (token), become (box grows), deal (chip, code card), hold (grasps). PS score tense (0-10.2) -> lift (17.2 grow) -> resolve (23.35 tick).
Ref patterns: RS-48-5 (a source releases the item: the code card rises out of the keyboard's slot), RS-48-4 (a tick lands: Post review), design-study 20 Dec
"Keep frame" (last ~2.9 s one readable before/after frame with the fix line).

## Direction per beat (rule 10)
1. movement: text slides up with a 0.28 s ease-out and a 2 css settle; keys pop 1.5 css and return; light: the caret line, then the box outline on "two lines tall"; camera still; sound: soft key taps grouped per word (<= 3 a second), a low "thup" on each push.
2. movement: the shoved line rises with anticipation (dips 1 css first); the dot's drag eases in, the snap-back is quick (0.18 s); light: the clipped top line, then the dot; sound: a slightly heavier thup on "pushes", a soft tick on the snap-back.
3. movement: one push-in (eased 0.7 s), ghosts rise one by one, the bulge springs back stiffly (overshoot 1 css); light: the ghosts, then the lock; sound: a soft glassy shimmer for the x-ray, a low clunk on the bulge.
4. movement: card rises with a spring; token arc 0.45 s ease in-out; the grow 0.6 s eased with a 3 css overshoot; ghosts fall 0.1 s apart; light: the token, then the pen tip, then the box; sound: typing ticks (stop by 16.6 s), a bright latch on the grow.
5. movement: live grow 0.3 s eased; then stillness with breathing; light: the newest line, then the whole box; sound: soft taps, a mint chime 0.25 s after "all" + channel signature.

## Colour story (colour study rules C1-C7)
Ground ink #10111d with its own pool (#191a2e). Page card #262839 (tinted neutral). Paper #f4f2ee box (top L). Hero hue vermilion #f0603a ONLY on caret, focus ring and
Post review (5-8 % of the frame). Signal mint #5fd3a0 ONLY on the content token, grown outline, bracket "fits" and tick (<= 2 %). Ghosts soft #8a8aa0. No other hues.

## Sound plan
Bed ~6 dB under the voice, room tone on; PS score tense (0-10.2 s) -> lift (17.2 s grow) -> resolve (23.35 s tick). Hits only on the picture events above; no hit more than
6.5 dB over the bed (stems); key words "two lines", "out of sight", "fixed size", "never grows", "content", "read it all" ducked clear; no hit ON the last words (tick 0.25 s after).
At most 3 sounds in any second (key taps grouped per word; taps stop before the 17.2 s latch). Signature once with the tick.

## Checks this board must meet
Frame 0 finished and mid-fault (2-line box with the top line clipped, line 3 half-typed, key lit, hook on; nothing draws in at 0.0); hook by 0.5 s; text 36 px+ at 1080 as drawn
(box text 20 css, code 19 css, chips 18 css); text inside x 30-500 / y 90-795; SPREAD (page card y 22-67 %, keyboard / code card 69-82 %); no drawn hands, no real logos or
brands; motion floor (still share <= .15, median move <= .55 s, 2.5+ actions/s); keep frame from 21.6 s.

## Critic on board v1
Critic: independent studio critic session, 20 Dec 2026 (built nothing in this reel). Board text only; facts re-read at the primary sources
(MDN content field-sizing/index.md: "fixed ... This is the default value", textarea grows in height then shows a scrollbar; browser-compat-data
css/properties/field-sizing.json: Chrome 123, Edge mirror, Firefox 152, Safari 26.2, iOS mirror, not experimental, standard track): all match.
CLIENT NOTES: 0 of 0 hold (no draft yet). LOCKED: 0 of 0 hold (review/web/showreel-84-growbox.md does not exist yet, so no locked list or hand-off line to check).

GRADE: STORY 9, LOOK proof pending, MOTION proof pending, SOUND plan 9, CLARITY 7 = board 25/30 (sheet 18 Dec; weakest: CLARITY, 10.5-18.0 s and the keep frame, ghosts stacked above the box land on the product row, the "fixed"/"fits" chip has no room right of the bracket, key code and chips at the 18-19 css floor; fixes 4-7 below)

STORY
- S1 Y (0.0) your own thumbs typing a review on your own phone.
- S2 Y (0.0) frame 0 mid-fault: 2 lines, top line half cut, line 3 half typed, key lit; nothing draws in.
- S3 Y (0.0) "You typed. Your words slid away.": second person, physical action, wrong result, 6 words, no jargon until 14.9.
- S4 Y (0.5) box with a half-cut top line + scroll thumb + hook names it; marginal: the half-cut line is ~6 px at 360 px, and the first slide only starts at 0.9 (fix 9).
- S5 Y (0.3-23.1) you typing / it pushes out / fixed size / one line / grows and you read it all.
- S6 Y (9.3-10.2) breath before L3 at 10.4.
- S7 Y (17.2) grow starts 17.3 on "content" (0.1 s); but the token is still in flight until ~17.65, so the effect precedes its cause (fix 8).
- S8 N (18.6-23.1) "Now the box grows with your words, and you can read it all." describes the picture; 13 words, not a line anyone forwards.
- S9 Y facts as above; on-screen CSS valid.
- S10 Y 52 words over 0.3-23.1 = 2.28 w/s, last word 1.4 s before 24.5; but L5 runs 13 words in ~4.5 s = 2.9 w/s and L2 ~2.7 w/s (fix 10).

CLARITY
- C1 Y one hero (the box) throughout; 0.3-3.6 has three reads at once (hook, typed text, live caption of L1, near-duplicate words) (fix 9).
- C2 N (14.9-24.5) the key line `field-sizing: content;` is 19 css (12.7 px at 360 px) and the payoff chip "fits" 18 css: readable, not big.
- C3 Y hook 6 w 3.6 s (needs 2.5); chips 1 w; code ~5 w 9.6 s; captions L1-L5 each up >= words/3+0.5.
- C4 N caption pill at y 805 css = .839 of frame, against the board's own "y <= .795" and "nothing important under y 795".
- C5 Y (17.2-21.6) the box is seen growing and the lines dropping back.
- C6 Y term from 14.9, after the turn at 10.4; token into the box edge explains it.
- C7 Y sound off: hook, bracket "fixed" -> "fits", ghosts dropping back carry it.
- C8 N (10.5-18.0) ghosts: 5 lines x 30 css above the box top (330) = y 180-330, over the top bar and "Rate your jacket" + stars (262-310); even 3 ghosts (240-330) overlap the product row. (11.8-24.5) chip "fixed" + lock pin is ~95 css wide: right of the bracket (470) it runs to ~565, off the 540 stage and into the x>500 side zone; the bracket at 458-470 sits on the card's own edge (470).
- C9 Y (21.6-24.5) keep frame 2.9 s, chip + code readable twice (code card dimmed: keep it >= 4.5:1, fix 7).
- C10 Y "Your phone's review box stays two lines tall and hides what you typed; field-sizing: content makes it grow with your words."

SOUND (plan)
- So1 Y key words listed and ducked clear. So2 Y bed ~6 dB under. So3 Y every hit tied to a picture event. So4 Y <= 6.5 dB over bed.
- So5 N score is tense 0-10.2, then nothing named at the turn; the lift sits on the fix (17.2) and the resolve on the tick, one step late (fix 11).
- So6 Y signature once with the tick. So7 Y room tone on. So8 Y gate-enforced, confirm on draft. So9 Y taps grouped <= 3/s, stop before 17.2. So10 Y tense typing -> latch -> chime reads as release.

Also seen (no point lost): plan geometry does not add up (box 2 lines 330-414 is right; 5 lines = 330-504 not 492, 6 lines = 330-534 not 522); tick time given as 22.8 in frame 5 and 23.35 in Pace; line count: 5 ghosts but the box grows 2 -> 5 lines, so 2 lines would still be hidden after the fix ("read it all" false on screen).

VERDICT: BUILD (STORY 9 + CLARITY 7 = 16, no layer under 7). Apply fixes 1-8 to the board before the motion proof (the proof is the 17.2 fix moment, where 4-6 and 8 sit).

FIX (11 items, smallest first)
1. Tick: one time, 23.35 (0.25 s after "all" at 23.1); remove "~22.8" in frame 5 -> Sound designer.
2. Box heights: 5 lines y 330-504, 6 lines 330-534; Send rides to 522-564 then 552-594 (card bottom 640 keeps 46) -> Art director.
3. Line count: hidden lines = ghosts = lines that drop back: 3 ghosts (not 5), grow 2 -> 5 so every line is in view at 18.0, then 6 at 19.5 -> Art director.
4. Caption pill: put it where the kit's band really is and make the board agree; if the rule is <= .795 (763 css), lift keyboard/code card to y 640-750 and card bottom to 625 -> Art director.
5. Ghost room: from 10.4 the product row ("Rate your jacket" + stars, 262-310) folds up and dims to .15 (0.3 s, eased) so the 3 ghosts sit at 240-330 on clear ground; it returns at 18.0 -> Art director.
6. Bracket chip: move "Post review" to x 90-240 and put the "fixed"/"fits" chip under the bracket's bottom end, x ~350-450; pull the bracket in to x 452-462 (8 css off the card edge) -> Art director.
7. Sizes: code 24 css (24 chars x 14.4 = 346 css, fits the 420 card with 37 css pads), chips 22 css; dimmed code card stays >= 4.5:1 -> Art director.
8. Token timing: token lifts on "sizing" (~16.75), 0.45 s arc, hits the box edge on "content" (17.2); PV.draw and grow 17.2-17.8, GRASP 3 from 17.8 -> Motion designer.
9. Opening: first wrap slide at 0.35-0.63 so the push is in motion at 0.5; live caption pill starts at 3.6 (the hook alone carries 0-3.6) -> Motion designer.
10. L5 to ~9 words, a line worth sending, e.g. "Now the box grows with you, and nothing hides." (9 w, ~3.9 s at 2.3 w/s; last word ~22.5, DUR ~23.9) -> Scriptwriter.
11. Score: lift at the turn (10.4, with the x-ray shimmer), resolve on the grow (17.2), signature with the tick -> Sound designer.

## Critic on motion proof v1
Critic: independent studio critic session, 20 Dec 2026 (built nothing in this reel). Clip /mnt/project-files/web-84-growbox/84-motion-proof-v1.mp4
(5.0 s, 1080x1920, 30 fps, silent; reel 13.2-18.2 s; proof times below are clip time, reel = +13.2). Watched as 5 fps sheet at phone size first,
then 10 fps strips of the grow and full-size frames at 0.2 / 1.8 / 3.0 / 5.0 s; side still beside sample-B (Ref 42) at 1.5 s.
CLIENT NOTES: 0 of 0 hold (no draft yet). LOCKED: 0 of 0 hold (review/web/showreel-84-growbox.md still does not exist: no locked list, no hand-off line).
LAB (scripts/qa/ref-lab.py on the clip): still share 0.12 (<= .15), actions 5.2/s (>= 2.5), median move 0.48 s (<= .55), longest gap 0.6 s: motion floor MET.

GRADE: STORY 9 (board), LOOK 7, MOTION 7, SOUND 9 (plan), CLARITY 7 (board) = 39/50 (build score; weakest: LOOK and MOTION at the grow, 1.8-2.6 s: the box jumps 3 lines in ~0.2 s, then the paper goes grey under a sliding mint band, and the ghost lines never visibly drop back in; fixes 1-3)

LOOK
- L1 N (0.0-5.0) one hero, but the page card's lower third is empty (the keyboard's old slot, ~140 css of bare card between Post review and the card bottom) and from 2.8 the top headline "Now the box grows." repeats the live caption under the code: two reads of the same words split the focus.
- L2 Y web-ink-vermilion as set: ink ground with its pool, paper box, vermilion only on caret/ring/Post review, mint on token, bracket, "fits".
- L3 Y one hot colour at a time; vermilion ring and mint pen meet only on the box outline at 1.9-2.6, no clashing panels.
- L4 Y paper box lit from top-left with rim and contact shadow; Post review pill has its glow shadow.
- L5 Y <= 4 side pieces (code card, bracket+chip, Post review, ghosts / product row).
- L6 Y clean ground, no bands or blotches at full speed.
- L7 N (2.0-2.6) during the grow the whole box turns grey and see-through with a mint band sliding down inside it; (0.0-1.8) the third ghost line is half under the box's top rim, reading as doubled text.
- L8 Y all text >= 36 px as drawn (code 38 px, chips ~36 px); board fix 7 (code 24 css, chips 22 css) not applied.
- L9 N (2.6-5.0) the dashed "old height" line runs straight through "so I'd size down one. The" (reads as a strike-through); (0.0-5.0) a stray small tail glyph sits after "fixed" / "fits" inside the chip.
- L10 Y beside sample-B at 1.5 s it would not look out of place; weaker: ours is one flat card with an empty lower third, Ref 42 has side pieces in depth around the hero.

MOTION
- M1 Y floor met (0.12 / 5.2/s / 0.48 s); eye test vs Ref 42: 0.0-0.8 feels a beat slow (only the code line's first word and the caption move) but never waits.
- M2 N (1.8-2.0) the grow is a ~0.2 s jump with no visible ease or the planned 3 css overshoot (board: 0.6 s eased); the token's arc (1.2-1.8) is eased and good.
- M3 Y no cut, fade or pan; the code card holds the keyboard's slot.
- M4 Y cause (token "content" lifts 1.2), travel (arc 1.2-1.8 into the bottom edge), reaction (box grows 1.8, chip flips "fits" 2.6, live grow 4.0).
- M5 N (2.0-2.6) on "content" the hero dims to grey; the brightest thing on screen is the mint caption "content.", not the box.
- M6 Y longest gap 0.6 s; something moves in every 0.2 s frame.
- M7 N (1.8-2.0) the ghost lines vanish and the text is simply there inside the box (no drop-back, planned 0.1 s apart); (2.8-3.0) "Rate your jacket" row and the top headline pop in together.
- M8 Y the code acts on the object: `textarea` lights with the box, the token flies into the box's edge and the box grows.
- M9 Y captions light word by word on their spoken time ("One line fixes it:", "field sizing,", "content.", "Now the box grows").
- M10 Y carried over from the board (loop to frame 0 planned; whole reel needed).

VERDICT: REPROOF (39/50, under 40; no layer under 7). The look and the idea work; three visible faults at the payoff moment cost the point.

FIX (8 items; what a viewer notices at full speed)
1. Grow (1.8 s): 0.6 s eased with a 3 css overshoot, bottom edge visibly travelling; the 3 ghost lines fall INTO the box 0.1 s apart and turn ink as they land (now they just vanish) -> Motion designer.
2. Keep the box paper bright through the grow (2.0-2.6 it greys out under a sliding mint band): PV.draw traces only the outline, the brightest spot stays the box on "content" -> Motion designer.
3. Dashed old-height marker: sit it in the gap between lines 2 and 3 (or as a tick on the bracket outside the box), never through glyphs (2.6-5.0) -> Art director.
4. Remove the stray tail glyph after "fixed" / "fits" in the chip (0.0-5.0) -> Motion designer.
5. One read of "Now the box grows": drop the top headline (or the caption) for 2.8-5.0; if a headline stays, it enters eased, not popped -> Art director.
6. Fill or close the empty lower third of the page card (0.0-5.0): shorten the card to end ~24 css under Post review, or lift the code card into the slot -> Art director.
7. Ghosts stop 6 css above the box top rim (0.0-1.8; third ghost now under the rim) -> Motion designer.
8. "Rate your jacket" row returns with a 0.3 s eased unfold, staggered 0.15 s from any headline (2.8 s) -> Motion designer.
