# showreel-110-menuunder (main web reel Nº 92, post Sun 3 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a menu with z-index 9999 opens under a card, because the number only counts inside its header. Fix: give the header the number.
  Topic: the study's Sun 3 Jan entry (shaking counter) repeats Nº 84's tabular digits from Sat 26 Dec. This is a fault nearly every builder has fought, seen at one glance, with a one-line fix.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/110-menuunder.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: a low tilt (the card hid the header and the menu).

## LOCKED
- the November look; the page pulled apart into sheets; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN stacking context: an element with position fixed or sticky makes one; "the z-index values of its child stacking contexts only have meaning within its parent's stacking context". Tested in Chromium 24 Dec: sticky header, menu inside it z-index 9999, a later position: relative card: the card covers the menu; header z-index: 1: the menu covers the card.
DO NOT SAY: that 1 is always enough (a card with its own number needs a higher one; the caption says so).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 58 words, 22.27 s, 2.60 w/s (voice pack 4ff7de59b666, af_heart .86)
SCRIPT: Why is your menu stuck under the card? Its z-index is huge, but it only counts inside the header. / The header has no number, so the card lands on top of both. / Here's the fix: number the header, not the menu. / Now the header goes up one, and takes the menu along. / Works on popups, tooltips and dropdowns.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a menu slides open under a card
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the tilt, the landing card, the number and the rising header act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the menu opens on top
10. Facts: PASS: MDN stacking context, tested in Chromium
11. Post data: PASS: captions.json showreel-110-menuunder, channel web, postOn 2027-01-03 14:00, hidden true until the finish render; series Nº 92
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: PASS 734d1c5c (showreel-110-menuunder, 59 s)
