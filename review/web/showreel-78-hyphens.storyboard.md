# showreel-78-hyphens: STORYBOARD (from scratch, 16 Dec 2026)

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
