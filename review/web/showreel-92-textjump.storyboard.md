# showreel-92-textjump: STORYBOARD v1 (23 Dec 2026, web TRIAL for Wed 23 Dec 20:00 IST; replaces 89-readjump, which stays hidden as the fallback)

Rework on the client's ask (23 Dec 09:00 IST): same topic as 89, rebuilt on the pattern of the three November winners (number wiggle, flat list,
page scroll behind popup): their fonts, colours, simple opening and pacing. Scene built straight from scripts/explainer/numbers.html (the winner's own
source), look from design/nov-look.md (house look web-nov-classic). Cap ~$10.

## Idea in one line
You're reading an article on your phone; a banner loads late above it and keeps swapping, and every line you're reading jumps. The page kept no space for it.
Give the banner's box a min-height: the space is saved before it loads, the banner drops in, your line stays put.

## Topic test
Layout-jump winner family (19-numbers wiggle). Same topic and facts as 89-readjump (MDN min-height, read 22 Dec 2026); different reel, not posted.

## Script (6 lines, 53 words; real timing from the voice pack)
1. "Why does the text jump while you read?" hook question (8 words, as the winners' 8-word hooks)
2. "A banner loads late, above the article."
3. "It pushes every line down, and you lose your place."
4. "Here's the fix: min height on the banner."  the turn
5. "The space is saved before it loads, and your line stays put."
6. "Works on ads, embeds and promo bars."
Send line (mono label, keep frame): "Send this to whoever runs your blog."

## Shots (one small screen + its deck, still camera; the winners' scale moves)
0.0: the article card at .62 under the question, mid-jump: the banner grows, the lines shove, the reading mark is left behind (red tick at the old line).
~2.6 s: the title leaves, the card rises to full size; HUD "YOUR LINE MOVED · N PX" in red. Jumps on "late", "down", "lose"; the mark stays still
0.7 s after each and then hunts. Deck: "0 px" with a red bracket, "KEPT FOR THE BANNER".
"Here's the fix:": the card shrinks to .62, the deck types `.banner { min-height: 80px; }`, ticks per line. "Now": the slot opens amber dashed 80 px,
deck "80 px KEPT BEFORE IT LOADS". "loads": the banner drops in, no line moves; "put": the mark reads on (amber). "Works": the uses chips land one by
one; banners rotate in the kept slot every ~1.3 s while you read on; "SEND THIS TO WHOEVER RUNS YOUR BLOG".

## Roles (side pieces, 2)
reading mark = your eyes (no hand), deck = the number (0 px -> code -> 80 px -> uses).

## Board score (builder; the bar reviewer grades the draft)
STORY 8 (fault, the turn, the fix landing in the same slot), CLARITY 8 (one screen, one number). Projected only.
