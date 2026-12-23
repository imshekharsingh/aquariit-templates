# showreel-95-spinwobble (main web reel Nº 85, post Sun 27 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: a checkout's loading spinner wobbles: its arc swings off its own ring like a loose wheel, because CSS turns an SVG shape around the SVG's box
  (the whole drawing), not the shape's own middle. Fix: transform-box: fill-box + transform-origin: center; the arc spins in place, the order completes.
  Topic from the 23 Dec web growth study (Sun 27 entry; visible moving fault family: wiggle/jump/wobble).
CLIENT'S WORDS: 23 Dec 09:00 IST rework web reels to the November winners' pattern (design/nov-look.md); 23 Dec (via coordinator) build ahead
  before the weekly limit resets on the 25th.
- Scene: scripts/explainer/95-spinwobble.html (from 92-textjump.html, itself from numbers.html Nº 09), house look web-nov-classic, amber accent.
TRIED AND REJECTED: a "BOX MIDDLE" label inside the drawing (sat on the arc); a deck count-up from 0 px before the swing (read as "0 px off").
STEP: build, local draft, bar review, cloud draft, finish render, unhide.
NEXT: voice pack + LOCAL DRAFT, then the independent bar review.

## LOCKED
- the November look (design/nov-look.md): question hook that leaves ~2.6 s, one small card, amber accent, red only on the loose arc
- the fix plays in place on the same card (Ref 49, client 20 Dec); the card acts on every line (client 22 Dec)
- no drawn hands (client 16 Dec)

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked; main web reel for Sun 27 Dec 20:00 IST

## SCOUT
SCOUT (23 Dec): MDN transform-box (mdn/content files/en-us/web/css/reference/properties/transform-box/index.md, read 23 Dec 2026): "fill-box: The
  object bounding box is used as the reference box"; "view-box: The nearest SVG viewport is used as the reference box"; MDN's example: with
  transform-origin 50% 50% and transform-box: fill-box "the rectangle spins in place. Without it, the transform origin is the center of the SVG canvas".
DO NOT SAY: that every spinner wobbles; that the fix is needed on plain HTML elements (fill-box acts as content-box there).
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why does your loading spinner wobble? / It should spin in place. / Instead, the arc swings around, like a loose wheel. / The browser turns it around the whole drawing, not the arc's own middle. / Here's the fix: transform box, fill box. / Now it turns on its own centre, and spins clean. / Works on spinners, gears and fan icons.

WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
