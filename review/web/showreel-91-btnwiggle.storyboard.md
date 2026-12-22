# showreel-91-btnwiggle: STORYBOARD v1 (23 Dec 2026 ~00:30 IST, web TRIAL for Thu 24 Dec 20:00 IST)

New scene (storyboard-first rule 2) on the 89-readjump page-card world (kit blocks as inlined there): K12 clean-UI page card + K13 in-place fix.
Read first: CLAUDE.md, design/core.md, design/posting-plan.md, design/trial-plan.json, memory growth-audit-22dec (Prashant 22 Dec: all in on web,
November winner families; use the spare weekly usage before the Wed 04:30 IST reset). Cap ~$10, at most 2 draft rounds.

## Experiment (one variable)
Length 13-15 s, a second test after 83-email (13 s, 2,261 reach at ~41 h, hold 67 %: the best new web reel in December). Everything else is our
usual mould (calm voice, house look, in-place fix, keep frame). Read 24 h / 72 h reach, 3-s skip, hold and shares against 89-readjump (~23 s).

## Idea in one line
You tap Add to cart; the label turns "Adding…", then "Added", and each label resizes the button, so the quantity stepper beside it slides away
from your thumb. Stack every label in one grid cell: the button keeps its widest size and nothing moves.

## Topic test (core 1; November winner family: wiggles and jumps, 19-numbers, 46-tabwiggle, 35-list)
A fault the viewer felt on their own phone, already happening in frame 0. Not a reel before (captions.json read 23 Dec): 46-tabwiggle = bold tab
widens (hidden bold copy); 19-numbers = digits (tabular-nums); 79-aspect = late photo. This one = a button whose LABEL changes on tap. Main web reel
for Thu 24 (90-iconwords: icon font names on slow load) agreed this topic, no overlap with fonts, flash or late loads.

## Facts (primary source: MDN, mdn/content, read 23 Dec 2026)
- grid-area: "specifies a grid item's size and location within a grid"; grid-area: 1 / 1 puts every label in row 1, column 1 (one shared cell).
- visibility: hidden: "The element box is invisible (not drawn), but still affects layout as normal." Hidden labels keep the cell as wide as the widest.
- DO NOT SAY: that a fixed width in px is the fix (it breaks with translations); that browsers do this by themselves.

## Script (5 lines, 35 words)
1. "Tap Add to cart, and the buttons jump." (8) the viewer's moment
2. "Adding is shorter, so the plus runs from your thumb." (10)
3. "Stack every label in one grid cell." (7) the turn + fix
4. "Now nothing moves." (3)
5. "The widest label sets the width." (6) formula, the reason (SCRIPT CLEAR: no repeat of line 3)
Send line (pill, keep frame): "Send this to whoever built your shop."

## Shots (one page card, still camera, one 5 % lean-in at the turn): THE BUTTON ROW ACTS ON EVERY LINE
0.0: frame 0 mid-action: you just tapped, "Adding…": the button has shrunk, the stepper mid-slide (speed streaks), counter "Jumped 1×".
"jump": "Added": narrower again, the stepper jumps. Then back to "Add to cart": it grows, the stepper slides right. "Adding": you tap, it shrinks.
"plus": your tap ring lands where the plus was (dashed vermilion box); the plus is not there. "thumb": "Added", it jumps once more ("Jumped 5×").
"Stack": a mint dashed cell opens round the button to its widest label, the camera leans in; the code card drops over the foot and types
`.btn { display: grid; }` / `.btn span { grid-area: 1 / 1; }`; "grid" and "1 / 1" fly to the cell; on "cell" the button turns mint (PR.restyle).
"Now": tap, "Adding…", "Added": the width never changes. "moves": your tap lands on the plus: 2. Keep frame (L5): formula + send pill; the labels
keep cycling and the plus keeps counting up while the button and stepper stay still.

## Roles (side pieces, 3)
tap ring = your thumb (no hand), the counter = how often it jumped, code card = the fix.
