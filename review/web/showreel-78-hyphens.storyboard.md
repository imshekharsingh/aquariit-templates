# showreel-78-hyphens: STORYBOARD v3, Ref 42 grammar + richness (16 Dec 2026)

Why v3: the from-scratch camera-journey build (draft #5, 38/50) read to the client as "a slideshow, top to bottom" (16 Dec 13:31 IST): static cards with
a camera panning between them. Ref 42 (client 9/10) does the opposite: the camera is almost still, ONE hero spot holds the eye, and every new thing
grows out of the last one, arrives into the spot or transforms there (~19 moves per 10 s, median 0.37 s, 36 % with overshoot). The client approved a
motion test in that grammar, then asked for richness (illustrated glossy hero, colourful pieces, light on the ground) and three rounds of it.
Test v3 = /mnt/project-files/78-ref42-test/test-rich-v3.html (scenes 1-2 below, already built and seen by the client). This board extends it to the whole story.

Script (unchanged, timed on the real voice, passes PACE, 52 words, speed 1): voice.at 0.2 / 3.74 / 7.5 / 10.94 / 14.59 / 18.13, DUR 22.0.
"On a phone, your justified text is full of gaps. | You set hyphens to auto, and still, nothing splits. | Here's the catch: the browser doesn't know
your language. | Add a lang attribute to your html tag. | Now, long words split, and the gaps close up. | Send this to whoever builds your blog."

## The idea in one line
One glossy blog card with an illustrated backpack is the hero. The fault lives in it, the tools grow out of it (code window, browser globe, html tag),
the fix flows back into it, and it ends calm and even. The camera never moves; the hero spot (y 26-62 %) is always the centre of attention.

## The stage (css px, 540 x 960; camera fixed)
- HERO SPOT: x 50-490, y 236-700. Whatever owns the story moment sits here, centred; the thing it came from steps back behind it (scale .88, brightness .6).
- THE ARTICLE (hero object): sky-paper card 340-440 wide, radius 30, dark bezel ring + notch + moving glass sheen. Top: an illustrated sunset
  mountain photo (142 tall) with a glossy amber backpack (150 x 176, mint bottle pocket, swinging zip pull, light sweep) breaking out of the photo
  above the card edge. Below: the justified paragraph, Sora 26/36, coral gap marks drawn live in every justified space.
- SUPPORTING TILES: 4 glossy app-style tiles (66 px, <3 % of frame each) round the hero: water drop (blue), feather (violet, blurred), mountain (mint,
  blurred), "Aa" (amber). They orbit slowly, jolt outward on each fault beat, pop on their cue; in scene 3 three of them become the language tiles.
- LIGHT: warm coral pool on the ground under the hero while the fault lasts; turns teal when lang lands, sky at the end. Sparks rise from the gaps.
- CAPTION PILL fixed at y 742 (live words, key words coral, fix words mint). Hook top-left y 128 for 0-2.5 s.

## Frames
| # | Time | Voice | Hero spot | What grows / arrives / transforms | Hand-over out |
|---|------|-------|-----------|-----------------------------------|---------------|
| 1 | 0.0-3.7 | "On a phone, your justified text is full of gaps." | The article, full size | FRAME 0 finished and mid-fault: the column is already narrowing (real CSS justify), gaps yawn wider live, coral marks pulse, sparks rise. Hook "Justified text full of gaps?" on at 0.0. 1.35 s: the widest gap pops out as a chip "27 spaces" (back ease) onto the photo; tiles jolt; backpack hops. 2.4 s: chip dives back into the paragraph. | The glossy "{ }" icon pops out of the article (2.52-2.84) into the centre of the spot. |
| 2 | 3.7-7.5 | "You set hyphens to auto, and still, nothing splits." | Code window (opens OUT of the icon, 2.86-3.26), article steps back behind it | Window lines slide in; the icon settles in its title bar; `hyphens: auto` lights on "hyphens" (3.95). 5.0: "unbelievably" lifts out of the paragraph, flies into the window, tries to split at 5.95 (a coral hyphen spark), fails and snaps back with a shake; the backpack shakes "no". 6.3: "Words split 0" counter lands beside it (ring pulse). | 7.1-7.5: the window folds back into its icon; the icon flips into a glossy browser globe in the same spot. |
| 3 | 7.5-10.9 | "Here's the catch: the browser doesn't know your language." | Browser globe (glossy blue sphere with meridians, 150 px), article behind | A coral "?" bubble pops off the globe on "catch". Three tiles fly in from the orbit and become language tiles EN / FR / DE circling the globe; a small glossy dictionary book beside it stays shut (lock glint). On "language" (9.6) the globe wobbles and the tiles stutter: it can't pick one. | 10.6-11.0: the globe squashes and stretches into a wide `<html>` tag pill in the same spot. |
| 4 | 10.9-14.6 | "Add a lang attribute to your html tag." | The `<html ▢>` tag pill (mono 34 px), a lit empty slot | A dashed arc draws from the EN tile to the slot (10.9-11.3), the EN tile rides it and lands as `lang="en"` in mint with a landing ring on "lang" (11.4); FR/DE dim and fall back into orbit as plain tiles; the dictionary book opens and light pours out; ground light turns teal; music lifts. | 13.9-14.6: the tag shrinks to a small mint badge and drops onto the article as it comes forward to full size again. |
| 5 | 14.6-18.1 | "Now, long words split, and the gaps close up." | The article, full size, now with the mint `lang="en"` badge on its photo | A mint light passes down the paragraph line by line; each row flips in place (old row folds, new row opens; rows .12 s apart): `unbeliev-ably`, `light-weight`, `extra-ordinarily` split with mint hyphens, coral marks shrink to nothing, sparks turn mint. Readout chip "Widest gap 27 → 4" pops off the paragraph on "close up". Backpack happy hop, tiles pop in a ring. | 17.9: the readout docks under the article. |
| 6 | 18.1-22.0 | "Send this to whoever builds your blog." | The article, calm, even text | A glossy paper-plane tile peels off the article and loops out toward the viewer on "send"; the backpack settles; tiles drift home; a one-line summary chip `<html lang="en"> + hyphens: auto` sits under the article. Last 0.6 s: the column starts to narrow again so the loop joins frame 0. | Loop. |

## Colour story
- Frame family: deep navy ground #0f1424 -> #0a0d17, dark bezels and windows (#1b2338).
- Content family: sky-paper card (#9dbce6 -> #86a9d9) with navy ink; the illustration (sunset purple-pink, amber backpack) is the one warm picture.
- Problem accent: coral #f49674 (gap marks, chip, spark, "?", counter 0). Fix accent: mint #5fd6ad (lang token, hyphens, badge, mint sparks).
- Tiles: blue / violet / mint / amber glossy, each under 3 % of the frame; blurred ones sit back.

## Motion and sound
- Camera still. Something meaningful moves every ~0.4-0.6 s; one leader at a time; 1/3 of arrivals overshoot (back ease), the rest ease out.
- Never stacked panels: a new owner of the spot grows out of the old one, the old one steps back or transforms; no cuts, no fades, no camera pans.
- Inner life always on: zip pull swing, light sweep on the backpack, sun breathing, tile orbit, sparks.
- Sound (HyperFrames recipe, scripts per event): one numpy cue per on-screen event (pop, chip, window open, failed-split bonk, counter thunk, globe wobble,
  arc whoosh + landing chime on lang, row-flip ticks, readout ding, paper-plane swoosh); quiet pad that moves from a minor colour to major at 11.4 s;
  soft pulse that drops under the explaining lines; bed ~6 dB under voice; every cue clear of key words by 150 ms.

## Checks this board must satisfy
Frame 0 = the fault mid-action and finished (nothing drawing at 0.0); hook by 0.5 s; text 36 px+ as drawn (card text 26 css at .88 scale = 46 px OK;
code 22 css = 44 px); all text inside x 30-480 / y 125-785 css; SPREAD (spot fills y 26-72 %, tiles + light fill the rest); caption band clear;
calm plan: the CALM gate must accept Ref 42 pace (declare the scene's fast beats in qa.calm_moves or relax the gate for this grammar: decide at build).

## Critic on board v3, round 1 (16 Dec ~15:15 IST): projected 37/50, REVISE. Changes taken into this board:
1. NEVER STACKED: from 2.9 s the article stays centred and steps back BEHIND the current owner (scale .88, brightness .6, at most 6 % up:
   article top 236 -> 190). The owner (window / globe / tag) is centred at y 30-50 %: window 440 x 264 at top 250 (centre y 40 %);
   globe centre (270, 380); tag pill centre (270, 380). Words that leave the paragraph emerge from behind the owner's edge (z above it).
   The test's 3.0 s layout (article at 14-42 %, window under it) is replaced.
2. BEAT LISTS for scenes 3-6 (word times are estimates from voice.at; the build pins them on the real voice; no hold over 1.2 s):
   - S3 7.5-10.9: 7.1-7.5 window folds into icon -> 7.5 icon flips into globe (back ease) -> 7.62 coral "?" pops off the globe ("catch") ->
     8.1 / 8.35 / 8.6 drop, feather, Aa tiles fly in and turn into EN / FR / DE tiles ("browser") -> 8.9 dictionary book slides in beside, shut ("doesn't know") ->
     9.0 lock glint -> 9.6 globe wobble + tiles stutter ("language") -> 10.0 "?" bounces again -> 10.6-11.0 globe squash/stretch into the tag pill.
   - S4 10.9-14.6: 10.9 dashed arc draws EN -> slot -> 11.15 EN tile rides the arc ("lang") -> 11.45 lands as lang="en" mint + ring + chime ->
     11.7 FR/DE dim and drift back to orbit as tiles -> 12.1 book unlocks ("html") -> 12.4 book opens, light pours out, ground light teal ("tag") ->
     12.9 mint glint runs along the tag -> 13.5 tiles pop in turn -> 13.9-14.6 tag shrinks to a mint badge and drops onto the article as it comes forward.
   - S5 14.6-18.1: 14.6 article at full size, badge lands with a ring ("Now") -> 15.0 mint light starts down the rows ("long words") ->
     FIRST SPLIT on "split" (~15.6): unbeliev-ably, row flips -> 15.75 light-weight -> 15.9 extra-ordinarily -> 16.1-16.6 rows below flip .12 s apart,
     coral marks shrink to nothing ("the gaps") -> 16.8 readout "Widest gap 27 -> 4" pops off the paragraph ("close up") -> 17.2 backpack hop + tiles ring pop ->
     17.9 readout docks under the article, bottom edge above y 71 %.
   - S6 18.1-22.0: 18.13 paper-plane tile peels off the article ("Send") -> 18.5 loops out toward the viewer, swoosh -> 19.1 take-away card rises
     ("builds") -> 19.4 mint underline draws under lang -> 19.9 backpack settles, tiles drift home -> 20.6 sparks rise mint -> 21.4 column begins to narrow
     (loop join to frame 0) -> 22.0 loop.
3. PAYOFF PINNED: first split on the word "split", all three splits done and "27 -> 4" up by "close up".
4. ENDING: the take-away is `<html lang="en">` in mono 40 css+, mint, on a dark glossy card under the article (with `hyphens: auto` 26 css under it),
   readable as a saveable last frame from 19.1 to 22.0.
5. FRAME FILL: all tiles inside x 4-96 % (tile x >= 22, <= 496); warm ground light at y 72-90 % (behind the caption pill) so the bottom is not empty;
   readout and take-away card end above y 71 %.
6. Kit and refs: Kit PL (look/grade moods: warm fault, teal at 11.45, sky end), PB (draw for the arc and underline, carry for the badge),
   PS (cue per event). Ref patterns: RS-42 (Ref 42) camera movement <= 1 %, ~19 moves per 10 s, median move ~0.37 s, ~1/3 with overshoot.
   Sound cue times = the beat times above, each 150 ms+ clear of the key words (gaps, hyphens, splits, language, lang, split, close up, send).
Projected with 1-4 done: 41-42 (critic). BUILD on the client's budget go.

---
## Superseded: board v2 (camera journey up a wire, built as draft #5, 38/50, read as a slideshow)

Why a new scene: draft #3 (35/50) patched the old structure (page becomes code becomes page, a 1.6x to 1x step-back that read as a squeeze).
Client 16 Dec 11:58 IST: build today's reel from scratch, design first. This board is judged (40+/50) before any code.

Script (timed on the real voice, passes PACE, 52 words, speed 1): voice.at 0.2 / 3.74 / 7.5 / 10.94 / 14.59 / 18.13, DUR 22.0.

## The idea in one line
Trace the fault to its root. The gappy paragraph sits at the bottom of one tall world; a thin wire runs up from it through its CSS rule to the
`<html>` tag at the top (the cascade, drawn). The camera climbs the wire to find the cause, the fix lands at the root, and a mint pulse runs all the way
back down and closes the gaps. One world, one camera, no cuts, no fades, no becomes: every section change is the camera travelling along the wire.

## The world (css px, 540 wide; world is 540 x 2140, camera never zooms out below 1.0 except the last pull-back to 0.9)
- ROOT (world y 0-420): `<html>` code card (navy-on-sky mono) with a soft lit slot after `<html`, and beside it three little language books (EN, FR, DE), closed.
- RULE (world y 600-1000): the CSS card `p { text-align: justify; hyphens: auto; }` with a "Words split" dial reading 0 in coral, and a test strip under it
  holding one long word, `unbelievably`.
- PAGE (world y 1180-2140): a phone screen (thin bezel, sky-paper page) showing a blog post: headline + a justified paragraph at 30 css px, 6 lines,
  giant gaps. This is frame 0.
- THE WIRE: a 3 px line from the paragraph's top up through RULE to ROOT, slightly curved, on the navy ground; it carries the coral fault upward and the
  mint fix downward. Living world (PB.world) drifts behind, quiet around the wire.

## Frames
| # | Time | Voice | Camera | On screen | Transition out |
|---|------|-------|--------|-----------|----------------|
| 1 | 0.0-3.3 | "On a phone, your justified text is full of gaps." | On PAGE at z 1.0, already drifting in (1.0 -> 1.05 toward the worst row) | FRAME 0 finished: the phone fills the frame, the paragraph already gappy, coral "rivers" (vertical runs joining the gaps line to line) already lit and pulsing; a reading bar is mid-pass, each gap flares as it's reached. Hook "Justified text full of gaps?" big at the top, on from 0.0 (no draw-in). | The coral rivers drain UP out of the paragraph into the wire (3.0-3.5); the camera follows them up. |
| 2 | 3.3-7.2 | "You set hyphens to auto, and still, nothing splits." | Climb 0.9 s (3.3-4.2) along the wire to RULE; settle with a soft overshoot; slow drift while held | The coral pulse arrives at the CSS card; `hyphens: auto` underlines in light as it's said; the test strip tries to split `unbeliev-ably`: a hyphen spark appears, fails, the word snaps back (twice, 5.0 and 6.2); the "Words split" dial stays at 0 and nudges each time. | The coral pulse leaves the top of the card and climbs on (7.0). |
| 3 | 7.2-10.8 | "Here's the catch: the browser doesn't know your language." | Climb 0.9 s (7.0-7.9) to ROOT, a little closer (z 1.08) | The `<html>` card with its empty lit slot; the three language books beside it, closed; a coral scan light runs over them, a coral "?" over the slot on "language". Giant word: "language?" in the slot area. | Camera pushes into the slot (10.6-11.2). |
| 4 | 10.8-14.4 | "Add a lang attribute to your html tag." | Push to z 1.18 on the tag line; hold | The EN book lifts off the stack, flies an arc into the slot and lands as the token `lang="en"` (mint, travel beat with pop at "lang"); the FR/DE books dim and settle; the slot locks with a mint ring; the ground light turns teal. | The mint pulse leaves the tag and drops into the wire (14.0); camera follows it down. |
| 5 | 14.4-18.0 | "Now, long words split, and the gaps close up." | One long dive 1.3 s (14.1-15.4) down the wire past RULE (the dial flips mint as the pulse passes) to PAGE at z 1.0 | The pulse carries the counter chip down and docks it on the phone; the reading bar passes again and each line reflows: long words split with a mint hyphen (`unbeliev-ably`, `light-weight`, `extra-ordinarily`), the coral rivers retract line by line, the chip ticks 1-2-3. | Camera pulls back (17.8). |
| 6 | 18.0-22.0 | "Send this to whoever builds your blog." | Pull back to z 0.92 so the wire is seen running mint all the way up out of frame | The phone, even text, the mint wire above it; end pill "Send this to whoever builds your blog." rises at ~19.6 and holds 2.4 s. | End. |

## Colour story (one family + one accent, 75's model)
- Frame family: deep navy night ground #0a0f1a, wire in a cool slate.
- Content family: sky-paper (page #8fb2e2 -> #7ea3d6; code cards #7fa9dc -> #6e98cc) with navy ink. One family for all three nodes.
- Problem accent: coral #f49674 (rivers, the 0 dial, the "?", the failed spark, the climbing pulse). Fix accent: mint #5fd6ad (lang token, hyphens, the pulse down, the dial after).
- Mood: warm coral-lit navy while the fault is hunted, deep teal the frame lang lands, calm sky night at the end (PL.grade).

## Motion and sound
- Style: glide (one continuous camera; overshoot small). Each section = one camera move + a 2.4 s+ hold with 2-3 things alive (one leading).
- Nothing assembles at 0.0; the only draw-ins are the token's mint ring and the hyphens.
- Sound: PS score tense -> lift at the landing -> resolve; a rising whoosh on each climb, a falling one on the dive; a bright tick for each split (the signature); bed at .7.

## Checks this board must satisfy
Frame 0 = the fault, mid-action, finished; hook by 0.5 s; no squeeze (camera never goes from >1.1 to 1.0 in the opening); text 36 px+ as drawn at every zoom;
SPREAD: the phone fills y 59-82 % in frames 1, 5, 6; the next node peeks in the lower third during 2-4 (the wire + the node below).

## Critic round 1 on the board (16 Dec ~12:10 IST): projected 38/50, REVISE (small). Changes taken into the build:
1. Frame 5: dive 0.9 s (14.0-14.9), rivers start retracting in the last 0.2 s of the dive, first mint hyphen ~15.2 s on "split".
2. Frames 2-3: the NEXT node (above) peeks at y 14-24 % with the wire glowing up toward it; the node just left stays below as a dimmed hint.
3. Frame 3: book spines read "EN" / "FR" / "DE" plus a "dictionary" label (20 css px+); the slot reads `<html ▢>` as a lit box (no dashed line);
   on "language" (~9.6 s) the books shake and flick so 2-3 things act at once.
4. Frame 6: no zoom below 1.0. The mint counter chip (carried down in frame 5) sits docked on the wire at y ~20-32 %, the phone y ~36-82 %,
   reading bar still looping; the end pill comes in with the voice at 18.1 s.
5. Text: every label 20 css px+ at its smallest zoom; CSS card code on 3 lines (`p {` / `hyphens: auto;` / `}`) with `text-align: justify;` as a dim line;
   captions fixed at y ~80 %, the climbs keep clear of them.
6. Sound: each whoosh ends 150 ms+ before the next key word; bed dips under voice at 3.6-3.9 and 7.3-7.6 s.
Projected with changes: 42-43. BUILD.
