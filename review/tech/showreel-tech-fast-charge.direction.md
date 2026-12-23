# Direction card: showreel-tech-fast-charge (board v3, 23 Dec 2026; replaces the draft 6 card)

1. Hook: frame 0 finished: our phone (9-53 % x) mid-race on our 20 W charger, battery at 55 % rising, bolt icon; only phone + charger + fixed title "Why does the last 20 % / take forever?" + "Nº 1" tag from 0.0 s; voice "Your phone races to eighty percent." | Why: core 2 (the viewer's own moment), <= 3 things in 0-3 s (board v3 review).
2. Pacing curve: FLOW race 0-2.6; GRASP crawl on "forever" (clock wakes and spins, keys swing); GRASP turn 1.0 s on "That's on purpose" (battery blooms); FLOW glass: pour, GRASP 0.8 s on the 80 % line, drops; FLOW back in the phone; GRASP 0.8 s on the 40 W lead; FLOW verdict; keep frame from the send line. | Why: core 5 pace map (board v3 Pace table).
3. Camera: one journey: room x1.0 -> push x1.25 into the phone on the turn -> back to x1.0 on line 5 -> push x1.25 for the two glasses -> pull out x1.0 for the verdict, 3 % idle drift. | Why: core 6 continuity; side pieces step out while zoomed (nothing cut at the edge).
4. Light and mood: graphite ground, quiet bokeh, cobalt pool from the phone, a bloom on "purpose", the clock face catches a cream light, lime once the verdict lands. | Why: core 8, house look tech-graphite-cobalt.
5. Type motion: title 26/30 css; K12 UI type (value 46, labels 19-20 css Inter 600-800); "Slowing down" restyles to cobalt 800 on "purpose" (PR.restyle); captions 30 css to the verdict. | Why: 36 px+ at 1080; Ref 49 in-place fix.
6. Transitions: none: the battery outline morphs into the glass and back, the one glass splits into two, the charger number flips in place, the story card restyles, the verdict card rises into its place. | Why: core 6, in-place fix.
7. Sound moments: opening hit; tick before "eighty"; clock ticks on the crawl; lift after "purpose"; swish on the morph; pour; one shared drip tick (>= 0.34 s apart); swish back; tick on "longer"; tick on the flip; swish on the split; ticks as 40 W then 20 W reach the line; stamp hit; tick before "hurry"; resolve after "overnight"; swish on the send card; series resolve. All 80 ms+ off the key words. | Why: core 11, sound carries each beat so the story reads with eyes on the glass.
8. Rewatch moment: the battery turning into a glass that pours fast and then fills drop by drop. | Why: the one picture anyone gets, seen in one move.
9. Payoff: keep frame: two glasses (40 W ahead), verdict card "Faster charger?" DEPENDS, Buy if / Skip if, source pill; clock at morning; send card "Send this to someone / buying a fast charger."; the verdict stays on under NEXT. | Why: design-study 22 Dec verdict card, posting-plan 5 send line.
10. Lab: facts only from apple.com/batteries/why-lithium-ion (fast to ~80 %, then trickle to extend lifespan); the glass is said as a comparison; no minute claims; our own phone and charger, no logos; text 36 px+ as drawn.


Look: house tech-graphite-cobalt (ground #16171a/#101113/#08090a, hero cobalt #2b55ff/#1838d6, rim #c8d7ff, cream #efece2, lime #9be15a for verdict and keys tag only).
One world, one camera: the phone (hero, 236 x 400 css at x 50, y 222) on a desk with its 20 W charger (x 340, y 440); a wall clock (110 css, x 372, y 236) and keys on a hook (x 300, y 366) wake on "forever".

Targets (measurable):
- 0-3 s: phone + charger + fixed title only (<= 3 things); hook on screen at 0.0 s; battery fill 55 -> 80 % lands on "eighty".
- Turn ("That's on purpose"): battery outline blooms cobalt; "Slowing down" restyles to cobalt 800 (PR.restyle); camera push 1.0 -> 1.3 in 1.4 s.
- Glass: battery outline morphs into the glass in 0.6 s; thick pour 50 -> 80 % line; GRASP 0.8 s on the 80 % line (line turns cobalt, 3.5 px); drops every 0.5 s, one notch each, ring on the water.
- Back in the phone (line 5): morph back in 0.6 s, camera to 1.0, drops continue to full, lime "lasts longer" pill on "longer".
- Split: charger flips 20 W -> 40 W on "faster"; 0.5 s later two glasses (86 css wide in screen units, ~112 css painted at 1.3), labels 20 W / 40 W at 20 css; 40 W reaches 80 % 0.8 s before 20 W; both top up with 5 drops; 40 W brims first.
- Verdict: card at y 636 rises (0.45 s), header "Faster charger?", DEPENDS stamp on "Worth", Buy row on "hurry" (keys swing), Skip row on "overnight" (clock whirls to morning, "Morning" pill drops), source pill.
- Send card 3.2 s+ before the kit NEXT card; nothing under the end card.
- Text 36 px+ at 1080 everywhere; story card only in the room views (hidden when the camera zoom passes 1.025).
- Sound: lift on "purpose", one shared drip tick (>= 0.34 s apart), resolve after "overnight", signature resolve at the end; cues 80 ms+ off eighty / forever / purpose / hurry / overnight / the last word.
Kit PL: none: own scene drawing on the K12 clean-UI kit (pu-card, pu-label) and the series kit POS
Kit SC: none: one continuous camera through one room, no ShotCraft recipe fits the morph

STILLS CHECK: APPROVED (builder, 23 Dec 2026): local stills 0.3-27.8 s match lines 1-9: frame 0 phone + charger + title only, clock and keys from "forever", glass and two glasses clear of the title, verdict card with the source pill top-right, verdict kept under NEXT.
