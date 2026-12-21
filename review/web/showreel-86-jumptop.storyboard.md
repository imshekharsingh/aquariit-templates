# showreel-86-jumptop: STORYBOARD v1 (21 Dec 2026, web, posts Tue 22 Dec 20:00 IST; day-ahead build 21 Dec 11:00 IST)

New scene (storyboard-first rule 2) grown from the web starter (bar reel 82-signpad head only). Read first: CLAUDE.md, design/core.md (21 Dec
review: at most 3 things in 0-3 s, one fixed title, in-place fix), design/grade-sheet.md, design/house-looks.json, design/posting-plan.md.

## Idea in one line
You scroll down a recipe, tap "Show all steps", and the page flies back to the top photo; the "button" is really a link to `#`, and `#` means
the top of the page. Make it a real `<button type="button">` and the steps open right where you are.

## Topic test (core 1, posting-plan 1)
A fault the viewer caused with their own finger on their own phone (tap a "Show more / Read more / Load more" on a long page and get thrown
to the top). Felt loss: you lose your place and scroll all the way down again. Searchable words: "page jumps to top when I tap", "href #
jumps to top", "show more button scrolls to top". Sequel of the winner theme "the page moves on you" (layout jumps). Not done before: no web
reel used `href="#"`, fake link buttons or a jump to the top (captions.json grep, 21 Dec). Different world from 85-jumpbar (shop tab bar):
a recipe page, the jump is to the TOP, the fix is HTML not CSS.

## Facts (primary source: MDN content repo, files/en-us/web/html/reference/elements/a/index.md, read 21 Dec 2026)
- "You can use `href="#top"` or the empty fragment (`href="#"`) to link to the top of the current page, as defined in the HTML specification."
- "Anchor elements are often abused as fake buttons by setting their `href` to `#` ... then listening for their `click` events." ...
  "Use a `<button>` instead. In general, you should only use a hyperlink for navigation to a real URL."
- `<button type="button">`: no default behaviour (MDN button: type "button" has no default behavior; it does not submit a form, so it is safe
  inside a recipe form too). On screen: `<a href="#">` -> `<button type="button">`. Said: "a link to hash", "type button".
- Honest scope (caption): the jump happens when the script on the link does not cancel it; the fix removes the jump for good.

## Script (6 lines, 55 words; timed on the real voice, speeds 0.85-0.95, ~2.4 w/s)
1. "You scroll down the recipe, tap Show all steps, and you're back at the top." (15)
2. "Scroll down again. Same jump." (5)
   [breath 0.5 s]
3. "That Show all is a link to hash, and hash means the top of the page." (15)
4. "Make it a button. Type, button." (6)
5. "Now the steps open right where you are." (8)
6. "Links go places. Buttons do things." (6)   <- formula, lands on the keep frame
Planned voice.at 0.3 / 4.6 / 7.4 / 11.6 / 14.4 / 17.0; DUR ~20.6 s; last word ~19.2 s (1.4 s end hold).
Hook: (title from 0.0 s, 6 words) "You tapped. / Back to the top." ("top." in vermilion as coloured text, no pill behind it). It STAYS as the one
fixed title to the end (core 2, 21 Dec). Second person, a physical action, the wrong result, zero jargon. The term (`href="#"`) arrives at 7.9 s.
Opening count (0-3 s): 3 = the recipe page (hero) mid-jump, the finger ring on the link it tapped, the title.
Send line: on-screen pill on the keep frame (from 18.4 s, 2.2 s): "Send this to whoever built your recipe site." Caption: first line "Tapped Show
more and got thrown back to the top? One HTML change fixes it." / last lines: the same recipient + the one-word question "Seen this? yes / no".

## The world (one world; css px on the 540 x 960 stage; house look web-ink-vermilion, no look wait)
- GROUND: ink #10111d, its own lifted pool (#191a2e / lift #4c468c at .14) under the card.
- HERO = THE RECIPE PAGE, a phone web page (pu-card, K12), x 60-480, y 196-652 (420 x 456 = 51 % of the frame width, middle of the frame).
  Address bar (pu-bar + pu-addr "lumo.kitchen"). Content (scrolls under the bar, page coords):
  0-210 a dish photo (inset 16, radius 18): a shallow bowl, pale pasta ribbons in paper #f4f2ee with soft #8a8aa0 shade, two mint basil
  leaves are NOT used (mint is the fix colour): leaves in lift #4c468c tint; a lemon wedge in paper. Lit top-left, contact shadow in the bowl.
  226 title "Lemon garlic pasta" (pu-title) · 262 "20 min · 2 servings" (pu-label) · 306 "Steps" (pu-label caps-free)
  340 / 396 / 452 steps 1-3 (number disc + pu-body: "Boil the pasta", "Zest one lemon", "Warm the garlic") · 512 the LINK "Show all 8 steps"
  (pu-body 600, vermilion #f0603a, underline 2 px) = THE SUBJECT (data-hero) · 560+ steps 4-8 (hidden until the fix; they unfold).
- SCROLL RAIL: the page's scroll thumb on the card's right edge (soft #8a8aa0); it lights paper-white and FLIES up on each jump.
- FINGER: a touch dot with a 3-dot trail (no drawn hand), as on 82.
- CODE CARD (from 11.3 s): one line, x 60-480, y 672-728, mono 21 css: `<a href="#">` (`#` in vermilion) -> `<button type="button">`
  (`button` in mint). Stays for the keep frame.
- Captions: kit captions at y .795. Marks (PR.mark) inside the frame, 18 css italic.

## Frames
| # | Time | Voice | Hero spot | What acts / travels / reacts | Hand-over out |
|---|------|-------|-----------|------------------------------|---------------|
| 1 | 0.0-4.5 | L1 | page | FRAME 0 finished, mid-fault: the page is mid-flight upward (content 60 % of the way from the steps to the photo, slight vertical motion streaks on the content only), the rail thumb mid-flight, the finger ring still on the spot where the link was, the title. 0.0-0.5 s: the page lands on the photo with a 3 % overshoot, the rail thumb hits the top and bounces. 1.0-3.4 s: the finger drags the page back down in three eased strokes (0.45 s each, page coasting between) to the steps; on "tap" (~3.0 s) it taps the link: the link dips, PP.fault ring 0.2 s, and on "back at the top" (~3.9 s) the page FLIES up again (0.35 s, streaks) and lands on the photo. | page at the top |
| 2 | 4.5-7.4 | L2 | page | Faster: two quick drags (0.4 s) bring the steps back; on "Same jump" (~6.0 s) tap, the page flies up a third time; this time the "#" leaves a short vermilion trail up the rail (the first hint of the cause). 6.6-7.3 s breath: the page settles on the photo, the dish photo breathes (soft light sweep), rail glows. | camera starts its one push-in on the breath |
| 3 | 7.4-11.4 | L3 | page (CAMERA push-in 1.0 -> 1.16 toward the link, 7.2-8.0 s) | The page is back at the steps (one drag under the push). On "link to hash" (~8.6 s) a tag pill `href="#"` deals out of the link (PV.drop) and sits on the link's right; on "hash means" (~9.6 s) the `#` token lifts out of the pill and travels up the rail to the top of the page; on "the top of the page" (~10.4 s) the page follows it up (slower, 0.6 s, so the eye sees cause then effect) and the `#` lands on the photo as a small vermilion pin "#top". | camera eases back (11.0-11.6 s) |
| 4 | 11.4-14.2 | L4 | page + code card | 11.3 s the code card drops in (PV.drop) with `<a href="#">`. The page is at the steps again (pulled down under the camera move). On "button" (~12.2 s) IN-PLACE FIX on the hero: PR.restyle turns the link into a real button where it sits: the underline retracts, a quiet pill body (pu-btn surface) grows round the words, weight 600, colour paper; same moment the code line retypes `<button type="button">` (cover wipe, the `#` leaves). On "Type, button" (~13.2 s) the button's edge lights mint once (PV.draw light pen, 0.5 s) and the `#top` pin on the rail fades. | GRASP: the button, still |
| 5 | 14.2-17.0 | L5 | page | 14.3 s the finger taps the button (press 0.15 s, ripple mint). On "open" (~15.0 s) steps 4-8 unfold BELOW the button in place (each row slides down 0.3 s, 0.1 s apart), the page does not move a pixel: the rail thumb stays put (it shrinks, the page got longer), the title band and photo stay off-screen. On "right where you are" (~16.0 s) a mint dashed mark draws beside the button: "you stay here". | keep frame |
| 6 | 17.0-20.6 | L6 | page held | KEEP FRAME: the fixed page holds (the button, the open steps), PR.mark teacher marks 0.35 s apart: "button: stays" on the button, "link: goes" on a small dimmed before-chip (the old `href="#"` pill, small, left, dim). Formula pill under the code card on "Links go places. Buttons do things." Send pill from 18.4 s. Hero breathes (K1 light), nothing new enters after 18.6 s. | loop: frame 0 |

## Pace (core 5; storyboard-first 11)
| time | GRASP / FLOW | eye must take in | hero | Moves: | Around the hero: | voice |
|---|---|---|---|---|---|---|
| 0.0-0.6 | FLOW | the page flying up | page lands | page lands + overshoot (0.5), thumb bounce (0.3) | finger ring fades | talking |
| 0.6-1.2 | GRASP 1 (the fault) | you're at the photo | page held at top | photo light sweep, rail glow fades | finger lifts | talking |
| 1.2-3.4 | FLOW | scrolling back down | page moves | 3 drags 0.45 s + coasts (6 moves) | thumb follows, trail | talking |
| 3.4-4.5 | FLOW | tap, jump again | page flies | tap dip, fault ring, fly 0.35, land 0.3 | thumb flies | talking |
| 4.5-6.6 | FLOW | same thing, faster | page | 2 drags, tap, fly, # trail (5 moves) | thumb, trail | talking |
| 6.6-7.3 | breath | the photo again | held | photo sweep, rail glow, push starts | soft | PAUSE |
| 7.3-8.6 | FLOW | back at the link (camera in) | page drag 0.5 | push-in 0.8, drag, settle | thumb | talking |
| 8.6-10.8 | GRASP 2 (the turn) | `#` = top | link held, then page follows | pill drop 0.35, # travel 0.6, page up 0.6, pin lands 0.3 | rail lights, photo pin | talking, slow |
| 10.8-12.1 | FLOW | camera back, code drops, page down | page | camera 0.6, code drop 0.4, drag 0.5 | code types | talking |
| 12.1-13.6 | GRASP 3 (the fix) | the link BECOMES a button | button held in place | restyle 0.45 (body, underline, colour), code retype 0.4, light pen 0.5 | pin fades | talking |
| 13.6-16.4 | FLOW | tap, steps open, page stays | page still, steps unfold | tap 0.15, ripple 0.4, 5 rows x 0.3 (0.1 apart), thumb shrink 0.4, mark 0.35 | thumb steady | talking |
| 16.4-20.6 | keep frame | the answer in one glance | held | 2 marks 0.35 s apart, formula pill 0.35, send pill 0.35; then breathing light only after 18.6 | K1 light waves | L6 then end hold |
Read time: title 6 words all reel; `href="#"` pill 2 words 8.6-11.4 s; code line from 11.3 s to the end; formula 6 words 17.0-20.6 (needs 2.5 s);
send pill 8 words 18.4-20.6 (needs 3.2 s: start it at 17.4 s with the formula, under it).
Rhythm: fast (0-6.6) / slow (breath + turn) / fast (fix, tap) / held end. No two GRASP beats back to back.

## Roles (storyboard-first 7a)
- Finger dot: the viewer (no hand).
- Scroll rail thumb: where you are on the page; it flies on every jump, stays put after the fix (the proof).
- Dish photo: the top of the page, where the jump throws you; it receives the `#top` pin.
- `href="#"` pill: the cause, revealed; then the small dimmed "before" on the keep frame.
- Code card: the fix, retyped in place.
At most 4 side pieces at once (finger, rail, pill, code card).

## Code acts (7b; K2 PT.lines + PT.act)
- `<a href="#">`: the `#` (vermilion) is the same token that flew up the rail at the turn; on "button" it leaves the line (PT.act 'into' the rail
  top, where the `#top` pin fades) and the line retypes.
- `<button type="button">`: `button` (mint) flies into the link and the link restyles into a button where it sits (PR.restyle).

## Kit pieces (storyboard-first 9; required pieces ON from the starter head)
- K13 in-place fix (REQUIRED, Monday audit 21 Dec): PR.restyle link -> button on "button" (bg, color, weight, underline off), PR.mark teacher marks on
  the keep frame ("button: stays", "link: goes"), K13b marks stay in frame. PR.cues into CUES.
- K12 clean UI: pu-card, pu-bar/pu-addr, pu-title / pu-label / pu-body, pu-btn (quiet, becomes the subject only at the fix), PU.stack for the steps.
- K14 real parts: PP.fault on the link tap (ring + shake, no glitch lines), PP.status not needed (a page card, not a device).
- K11 PV.drop (pill, code card), PV.draw light pen on the new button's edge (the fix arriving, 13.2 s; not at 0 s).
- K1 scene light (PX): the subject (link, then button) is the light; rail, pill and code card catch it; waves on each jump landing and the fix.
- K2 code that acts (PT), K3 colour (PC.use house look), K4 form light (card and button lit from top-left), kit sound PS (score tense -> lift on
  the fix 12.2 s -> resolve on the steps opening 15.0 s).
Ref patterns: RS-49-1/2/4 (one still hero fixed in place on the spoken word, teacher marks, formula), RS-48-5 (a source releases the item: the
pill out of the link), 21 Dec design study "name who to send it to" (send pill), 20 Dec "keep frame".

## Direction per beat (rule 10)
1. movement: the fly-up eases in hard (0.35 s, ease-in then a 3 % overshoot and settle); drags ease out with coast; light: the photo when you
   land, then the link before each tap; camera still; sound: a soft swish per drag, a rising whoosh + dull thud on each jump landing.
2. movement: quicker drags, the same fly; light: the `#` trail; sound: the same whoosh-thud (recognisable, a little louder the third time).
3. movement: one push-in (0.8 s, inout), the `#` arcs up the rail (0.6 s), the page follows it (0.6 s); light: the `#` token is the brightest
   spot; sound: a low ratchet as `#` climbs, a click as the pin lands.
4. movement: restyle 0.45 s ease-out, small 2 % overshoot on the button body; light: light pen on the button edge; sound: a bright latch on
   "button" (the score lifts).
5. movement: rows unfold with 0.1 s stagger and follow-through; light: the opening rows, rail stays dim; sound: soft paper ticks per row, a
   warm resolve on "open".
6. movement: marks draw 0.35 s; light: breathing on the button; sound: channel signature once, bed resolves.

## Colour story (C1-C7)
Ink ground and tinted neutrals (#262839 / #1a1b28 surfaces). Vermilion #f0603a ONLY on the link (the fault), the `#` and the `#top` pin
(<= 2 % of the frame). Mint #5fd3a0 ONLY on the fix (button edge light, `button` token, the "stays" mark, ripple). Dish photo in paper and
soft neutrals with a lift-violet tint so it never competes with the subject.

## Sound plan
Bed ~6 dB under the voice, room tone on. Score tense (0-12.2) -> lift (12.2 the fix) -> resolve (15.0 steps open). Hits only on picture events
(jumps, tap, pin, latch, rows), no hit more than 6.5 dB over the bed (stems); "top", "same jump", "hash", "button", "open", "do things" stay
clear (key-word duck). At most 3 sounds in any second. Signature once at 17.0.

## Checks it must meet
Frame 0 = fault mid-action; title by 0.0 s; 3 things in 0-3 s; text 36 px+ at 1080; SPREAD; caption band; UI CLEAN: PASS; PALETTE MATCH;
motion floor (still share <= .15, median move <= .55 s, >= 2.5 actions/s); last word 1.2-1.5 s before the end.

## Critic, board v1 (21 Dec 2026)
Independent critic (built none of this reel). Sheet: design/grade-sheet.md, board round: STORY + CLARITY on the text, SOUND on the cue plan; LOOK and
MOTION pending the motion proof. Facts checked against MDN content repo (a/index.md lines 176-180 and 349; button/index.md lines 147, 162, 243): all hold.
No review file review/web/showreel-86-jumptop.md yet, so no LOCKED list or CLIENT notes to check (LOCKED: 0 of 0; CLIENT NOTES: 0 of 0).

BOARD GRADE: STORY 8, CLARITY 7, SOUND 7 (LOOK, MOTION: proof pending). STORY + CLARITY = 15/20 -> **REVISE** (needs 16).

STORY: S1 Y (own finger, own phone, lost place). S2 Y (page mid-flight at 0.0). S3 Y ("You tapped. Back to the top.": you, action, wrong result,
6 words, no jargon). S4 N (at 0.5 s the page has LANDED on the photo: a page at its top looks normal; the tapped link is off-screen, only the
title tells it). S5 Y. S6 Y (0.5 s breath 6.6-7.3). S7 Y (restyle on "button" 12.2, steps on "open" 15.0). S8 Y ("Links go places. Buttons do
things."). S9 Y (MDN). S10 N (56 words, not 55, in 0.3-19.2 s = 3.0 w/s; L1 15 words in 4.3 s and L3 16 words in 4.2 s = 3.5+ w/s; at 2.3 w/s
this script needs ~24 s of voice, ~26 s total, over the 25 s cap).
CLARITY: C1 Y. C2 Y. C3 N (send pill 8 words 18.4-20.6 = 2.2 s, needs 3.2 s; the board names the fix but the frame table still says 18.4).
C4 Y (kit caption band .795). C5 Y (tap, steps unfold, rail stays: strong). C6 Y (term at 8.6 s after the breath, `#` travels to the top).
C7 Y. C8 N (formula pill "under the code card" (y 728+) and the send pill (no y given) land on the caption band at y ~763; keep frame carries
title, code line, 2 marks, before-chip, formula, send pill and captions = 7 texts). C9 N (formula up 3.6 s; reading it twice needs ~4 s).
C10 Y ("Your Show more is a link to #, which means top of page; make it a button and the steps open where you are.").
SOUND (cue plan): So1 N (the landing whoosh-thud sits ON "top" ~3.9-4.3 and on "Same jump" ~6.0, the hook's key words). So2 Y. So3 Y. So4 Y.
So5 N (score lifts at the fix 12.2, not at the turn 8.6; the turn gets only a ratchet). So6 Y (17.0). So7 Y. So8 Y (nothing in the plan
threatens it; confirm on the draft). So9 N (14.2-15.3: tap, ripple, 5 paper ticks 0.1 s apart, warm resolve = 8 sounds in ~1 s). So10 Y.
Board rules: Roles Y, Code acts Y, Kit pieces Y (K13 named), Pace table with Moves / Around the hero Y (no empty or "hold" row), Hook words Y,
Send line Y (caption ends "Seen this? yes / no"), 0-3 s = 3 things Y (page incl. rail, finger ring, title; keep the L1 live caption short,
it is a 4th text), one fixed title Y.

Changes (ranked by impact):
1. Script to ~43 words so it reads at 2.3 w/s inside ~20.6 s, then re-time voice.at on the real voice and re-pin every beat. E.g. L1 "You tap
   Show all steps. Back to the top." (8) / L2 "Scroll down. Tap. Same jump." (5) / L3 "It's a link to hash, and hash means top of the page." (11)
   / L4 "Make it a button. Type button." (6) / L5 "Now the steps open where you are." (7) / L6 unchanged (6). -> Scriptwriter
2. S4: make the 0.5 s still tell the fault without the title: start frame 0 at ~30 % of the flight (not 60 %) and land at ~0.8 s, so at 0.5 s the
   vermilion "Show all 8 steps" link and the finger ring are still in the bottom third of the card with the streak running up from them. -> Motion designer
3. Keep frame layout (C8): give the formula and send pill exact y. Formula replaces the code line's slot (code card shrinks to y 640-680 or
   retires at 16.8 s), send pill below the caption band (y >= 820 css) or captions off on the keep frame; drop the dimmed before-chip (its job is
   done by the "link: goes" mark) so the end holds at most 5 texts. -> Art director
4. Read times (C3, C9): send pill from 17.4 s in the frame table (3.2 s up); formula on screen from 16.6 s (>= 4.0 s) or end hold 1.5 s. -> Scriptwriter / Motion designer
5. Sound: score LIFT at the turn (8.6 "link to hash"), RESOLVE on "button" 12.2 and warm on "open" 15.0; land each jump thud >= 0.15 s after
   "top" / "jump" end, low band only; rows 4-8 = one paper riffle, not 5 ticks (<= 3 sounds a second). -> Sound designer
6. Fix beat 12.1-13.6 (posting-plan 7.3, one change per word): today 5 things start at 12.2 (restyle, code retype, `button` token flight, `#`
   leaving, pin fade). Order it: `button` token leaves the code line 11.9 -> lands in the link on "button" 12.2 -> restyle 0.45 s; `#` exit and
   pin fade after 13.4; light pen on "Type, button" 13.2. -> Motion designer
Revised board to be scored again (no projection recorded).

## STORYBOARD v2 (21 Dec 2026, builder; answers the 6 board changes; everything not named here stays as v1)
1. Script (47 words, timed on the real voice; speeds 0.85-0.92):
   L1 "You scroll down, tap Show all steps, and you're back at the top." (12) · L2 "Scroll down. Tap. Same jump." (5) · [breath 0.5 s]
   L3 "It's a link to hash, and hash means top of the page." (11) · L4 "Make it a button. Type, button." (6) ·
   L5 "Now the steps open where you are." (7) · L6 "Links go places. Buttons do things." (6). Target DUR ~22.5 s, last word 1.3-1.5 s before the end.
   All frame times in v1 move with the real voice.at; the beats stay on their words.
2. Frame 0 = 30 % of the flight: the vermilion "Show all 8 steps" link and the finger ring sit in the card's lower third with short streaks
   running up from them; the page lands at 0.8 s (3 % overshoot). The 0.5 s still shows link + ring + moving page + title.
3. Keep frame layout (at most 5 texts: title, code line, 2 marks, formula + send): code card y 652-700 stays; from L6 the kit captions stop and
   the FORMULA sits as a fixed line at y 712-740 ("Links go places. Buttons do things.", "do things" mint); the SEND pill at y 750-782
   ("Send this to whoever built your recipe site.", 18 css). The dimmed before-chip is dropped (the "link: goes" mark does its job).
4. Read times: formula from L6 start to the end (>= 4.0 s incl. a 1.5 s end hold); send pill from L6 start + 0.4 s (>= 3.2 s).
5. Sound: the score LIFTS at the turn ("link to hash"), RESOLVES on "button", warms on "open"; each jump thud lands >= 0.15 s after "top" /
   "jump" ends, low band only; steps 4-8 open with ONE paper riffle; <= 3 sounds in any second.
6. Fix beat, one change per word: the `button` token leaves the code line ~0.3 s before "button" and lands in the link on "button" ->
   PR.restyle (0.45 s: pill body + colour + underline off); the `#` exits the code line and the `#top` pin fades only after "Type"; the light pen
   traces the new button on the second "button".
