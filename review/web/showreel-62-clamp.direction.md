# Direction card: showreel-62-clamp
GO: owner chat, 2026-12-07 (client approved re-rendering all six 7-8 Dec reels in the handoff owner chat, 7 Dec ~09:45 IST, budget about $15-25 a reel; render 2 for 62-clamp)
Bar: design/premium-standard.md, design/owner-bar.md (Web). Pattern: app ref 37 ONLY (design/refs-report-2026-12-06b.md "Web · pattern ref 37"), pattern not look: their dark slate cards and teal are not used; ours is one warm-white product card of an invented shop on near-black with a sky-blue accent. Craft base: the 59-label / 60-sharp / 61-selectall template (Sora headline, DM Mono tags, one curve cubic-bezier(.22,1,.36,1), 60 px captions low, the inlined motion kit, the bed .3). Stills next to ref 37 per beat: review/web/showreel-62-clamp.stills.jpg.
Client, 6 Dec (reactions, not specs): 61-selectall "too rushed and scattered for such a small element"; "not improving much despite references that are visual delight". Answer: FEWER, CALMER (calm plan in scripts/explainer/clamp.json, checked by scripts/qa/calm-check.mjs).
Topic: design/topic-bank.md Mon 7 Dec (line-clamp; named 62, 61 went to selectall). Fact: MDN line-clamp + browser-compat-data (read 6 Dec 2026).

MEASURABLE TARGETS (the draft and the render must meet all; times from the simulated voice, re-cut to the real voice after the draft):
a. Frame 0 (owner chat fix 1, 6 Dec): the card 475/540 = 88 % of the width, x 5-93 %, y 24-75 % (centre 49.5 %), caption right under it at 76.7 %; headline "Where's the button?" one line, 80 px Sora 800, y 13.3-18.5 % (the safe-zone floor 13 % wins over the ref's 10-14 %), "button" red #ff5f6d; tag BROKEN (red, 36 px mono) and counter 01 / 03 on the card. SUBJECT FILL 52 %.
b. Broken on screen by 0.7 s: the title grows 2 -> 5 lines in 0.1-0.7 s (one move), the Add to bag button leaves the card by 0.4 s, the price is cut by 0.7 s (HOOK BUG 0.40 / 0.70 s).
c. Payoff by 3.05 s: headline "Clamp it to 2 lines" at 2.2 s (0.35 s slide), then ONE morph 2.6-3.05 s: the photo slides up for the code panel (-webkit-line-clamp: 2;) while the title collapses to 2 lines with "..." and the button comes back; the number counts 5 -> 2 at 240 px (120 css) in #7cc4ff.
d. State 2 at about 8.9 s: headline "Any title, still 2", then the title rolls (0.45 s) to a name twice as long, still 2 lines.
e. Proof at about 11.6 s (owner chat fix 2, 6 Dec): headline "Broken vs fixed", then stacked full width (88 %): the hero closes to title, price and button and moves down (FIXED, y 51-75 %) while the broken copy, cropped the same, rises from behind it to the top (BROKEN, y 22-46 %: five lines, price cut, no button), both 0.5 s; card text 56 px, readable at 270 px; labels 40 px mono; held about 3.8 s.
f. CALM (calm-check): 3 beats; longest still per step 1.5 / 5.85 / 1.83 / 3.82 s (all 1.5 s or more); at most 2 elements moving at once; 1 hero move per step (the loop 2); one headline per beat; every change is a move (slide, collapse, roll), no cross-fade of the subject; no hands, no tap dot.
g. Length 17.6 s (17-19, limit 19.5); voice from 1.2 s, ending 1.2-1.5 s before the end, span 77-85 % of the runtime (DUR re-cut after the draft); last frame = frame 0 (card home, photo, 2 unclamped lines, BROKEN 01 / 03, the first headline).
h. Captions 60 px (30 css) Sora 600 on a dark pill, top at 76.7 % (y 736 css), 6 words or fewer, "line clamp two" in the accent.
i. Colour: ground #09090b with a soft drifting spotlight; card #f4f1ea; ONE accent #7cc4ff (hue 205: 49 degrees from 61-selectall's mint 156, 78 from 60-sharp's 283); red only on the fault.

1. Hook: frame 0 is one product card under "Where's the button?", and in 0.7 s its long title pushes the button out of the card | Why: with the sound off a stranger sees a shop button vanish, the everyday annoyance, in the first second.
2. Pacing curve: broken 0-2.2 s (one move, held 1.5 s), fix 2.2-11.6 s (two states, each one morph then a hold of 5.85 s and 1.8 s), proof 11.6-16.3 s (held 3.8 s), loop 16.3-17.6 s | Why: the client found 61 "rushed and scattered"; three beats that each sit still long enough to read.
3. Camera: none, the frame is fixed (drift 0); the card itself shrinks and grows for the proof and the loop | Why: one component on an empty ground is the pattern; the camera adds nothing to a card this size.
4. Light and mood: near-black ground with a soft spotlight drifting slowly behind the card and a slow sheen crossing it; the card is the only lit object | Why: one lit object (ref 37's discipline, gold's "dark room, one lit hero"), and the light keeps the holds alive without moving the content.
5. Type motion: one headline per beat, the old one slides up out of its line as the new one rises in (0.35 s, no fade); the 240 px number counts 5 -> 2 inside the card as the title collapses | Why: one thing to read at a time; the number is the measurement of the fix.
6. Transitions: every change is a morph of the same card (photo -> code panel with the collapse; title roll; shrink to the side-by-side; grow back to frame 0) | Why: ref 37's pattern: the component itself carries the story.
7. Sound moments: a low hit on each bug (0.42, 0.72 s), a tick and a soft swish on each headline, four rising ticks on 5-4-3-2, a resolve chord when the title lands on two lines, a pop on the title roll, a snap on the proof, a swish on the loop | Why: the ear hears break, then click-click-click into place.
8. Rewatch moment: about 13 s, the broken card (price cut, no button) above the fixed one (two lines, button home) | Why: the viewer compares the two shapes and keeps the still.
9. Payoff: "Clamp it to 2 lines" with -webkit-line-clamp: 2; on the card at 3 s, then side by side; the post text carries the four working lines | Why: one concrete line to copy, shown early (A2) and proven at the end.
10. Lab: (a) KEYWORD JUMP: the number 240 px against 52 px card text (4.6x) and 60 px captions | (b) STILL GAP: the holds are deliberate (client's calm brief; window.HOLDS), the light and the sheen move inside them; STATIC STRETCH none, FLOW continuity 65 % | (c) TICKS: a tick on every headline swap and every number step | (d) SOUND: cues on their frames (KM cues), bed .3 under the voice | (e) HUE: 205 against the last web reel's 156 (49 degrees)

Ledger rows (design/learning-ledger.md, web):
L-W30-1: not taken: 2.0+ moving at once and gaps under 1.2 s are the opposite of the client's 6 Dec calm brief; this reel is at most 2 at once with holds of 1.5 s+ (calm-check)
L-W30-2: moves 0.35-0.5 s (median 0.45 s), one curve; overshoot 0 % (calm look); UI responses: the number steps 0.13 s apart
L-W30-3: camera still, 0 cuts, camera share 0 %
L-W30-4: every change a morph of the card (2.6, 9.3, 12.0, 16.3, 16.8 s), caused by the spoken line; no cross-fade of the subject
L-W30-5: captions one line, 60 px at y 76.7 %; the code line "-webkit-line-clamp: 2;" on the card from 3.05 s, its 2 lit in the accent
L-W30-6: key number 240 px, 4.6x the 52 px card text; labels and code 36-42 px
L-W30-7: hero 88 % wide, centre y 49.5 %; nothing important in the top 13 % / bottom 18 %; text clear of the right 120 px
L-W30-8: ground #09090b, ONE accent #7cc4ff; the card lit (top highlight, contact shadow 0 40px 80px -24px)
L-W30-9: cues on their picture events (draft N14 reports; the final MP4 -60..+45 ms)
L-W30-10: voice span 77-85 %, last word 1.2-1.5 s before the end (set after the draft)
L-W30-11: one fix; broken in action at frame 0, the answer by 3.05 s; 17.6 s; last frame = frame 0

STILLS CHECK: APPROVED (session_01AYvWRgdKYfGScstpLCkaSC, 2026-12-06): review/web/showreel-62-clamp.stills.jpg: ref 37 next to ours per beat at 270 px; one card at 83 %, broken by 0.7 s (a, b), fix on screen by 3.05 s (c), side by side (e), last frame = frame 0 (g); calm plan PASS (f); SAFE ZONE ok, OVERLAP none, TEXT FIT ok, STATIC STRETCH none, FLOW cuts 0 / dead runs none / continuity 65 %, CONTRAST 6.1:1. v2 after the owner chat's exact fixes (6 Dec): card 88 % and lower, proof stacked full width; SUBJECT FILL 52 %, SAFE ZONE ok, OVERLAP none, continuity 63 %, CONTRAST 6.0:1.
