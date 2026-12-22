# showreel-89-readjump: STORYBOARD v1 (22 Dec 2026 night, web TRIAL for Wed 23 Dec 20:00 IST; replaces the 88 FAQ trial, which stays hidden as a spare)

New scene (storyboard-first rule 2) on the 88-accordion page-card world (kit blocks re-inlined): K12 clean-UI page card + K13 in-place fix.
Read first: CLAUDE.md, design/core.md, design/posting-plan.md, design/bar-gate.md, memory growth-audit-22dec (Prashant 22 Dec 22:01 IST: replace the
FAQ trial with a November winner-family fault reel; 22:33 IST: build it tonight on the spare weekly usage). Cap ~$10, at most 2 draft rounds.

## Idea in one line
You're reading an article on your phone; a banner loads late above it, grows, swaps, and every line you're reading jumps. The page kept no room for it.
Give the banner's box a min-height: the room is kept before it loads, the banner drops in, the text stays still.

## Topic test (core 1; growth audit 22 Dec: back to the November winner families)
A fault the viewer felt on their own phone (layout jumps family: 19-numbers wiggle, 35-list, 37-fontswap, 79-aspect), already happening in frame 0.
Not a reel before (captions.json grep 22 Dec): 79-aspect = a late PHOTO shoves a BUTTON under your thumb (aspect-ratio); 37-fontswap = font swap
rewraps; this one = a late BANNER (ad/promo slot) shoves the TEXT you are READING; fix min-height on the slot. Searchable: "text jumps while reading",
"page jumps when loading", "layout shift", "reserve space for ads".

## Facts (primary source: MDN min-height, mdn/content files/en-us/web/css/reference/properties/min-height/index.md, read 22 Dec 2026)
- min-height "sets the minimum height of an element. It prevents the used value of the height property from becoming smaller than the value specified".
  So an empty slot with min-height: 120px is 120 px tall before its banner arrives; a banner up to 120 px tall drops in without moving the text.
- DO NOT SAY: that it stops every layout shift (a taller banner still grows the box; the caption says "keep the room"); that browsers fix it by themselves.

## Script (7 lines, 57 words; real timing from the voice pack)
1. "Text jumps while you read?" (5) hook in their words, mirrors the fixed title
2. "A banner loads late above it, and every line jumps down." (11)
3. "And you lose your place again." (6)
4. "The page never saved room for it." (7)  the turn
5. "Give the banner's box a min height." (7)
6. "Now the room waits, the banner drops in, and your line stays put." (13)
7. "Save the room, and the text stays still." (8) formula
Send line (pill, keep frame): "Send this to whoever runs your blog."

## Shots (one page card, still camera, one 4 % lean-in at the turn): THE ARTICLE ACTS ON EVERY LINE (HERO ACTS)
0.0: frame 0 mid-action: the banner half loaded, the text mid-shove, your reading mark (a soft band = your eyes) left behind on the wrong line, vermilion.
1.05 s: the mark hunts down to your line; you read on. "loads": the banner's picture arrives, it grows, the text drops again, the mark is lost again.
"jumps": the banner swaps for a shorter one, the text jumps UP. "lose": it swaps again, down again; the counter reads "Jumped 4×"; the mark stays lost.
"never": the page reloads: the slot is a dashed vermilion line "0 px kept"; the camera leans in. "room": a ghost of the banner flickers where it lands.
"Give": the code card lands over the foot, `.banner { min-height: 120px; }` types in. "height": "120px" flies into the slot, the dashed box opens to
120 px, turns mint ("120 px kept"); the article takes the fix colour (PR.restyle). "Now": your reading mark (mint) comes back and reads on.
"drops": the banner drops into its room, nothing under it moves. "put": you read on. Keep frame (L7): formula + send pill; banners of three heights
swap inside the kept room every 1.25 s while the mark reads down the lines; the text never moves.

## Roles (side pieces, 3)
reading band = your eyes (no hand), the counter = how often it jumped, code card = the fix.

## Board score (builder; the bar reviewer grades the draft)
STORY 8 (the fault four times, the rewind, the fix landing in the same slot), CLARITY 8 (your mark left behind vs staying with the text). Projected only.
