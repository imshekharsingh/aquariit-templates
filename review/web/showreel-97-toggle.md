# showreel-97-toggle (web TRIAL, post Sat 26 Dec 20:00 IST as an Instagram Trial by the client; experiment 6, result first then rewind)

## REEL CARD (studio-handover)
IDEA: a settings switch whose knob teleports to the other side with no travel feels cheap; fix: a short slide with a slight overshoot,
  transition: translate .3s linear(0, 1.15 60%, 1) (MDN linear() easing). The reel opens on the FIXED switch springing on, the screen rewinds
  (K15 grammar), then the broken switch; a knob-position graph draws a step for the teleport and a curve with one overshoot for the fix.
CLIENT'S WORDS: 23 Dec 06:32 IST "Until December 25th, don't ask me any questions on cost. Go ahead with it." (coordinator: build Fri 25-Sun 27 trials).
- New scene: scripts/explainer/97-toggle.html (from 96-ticker.html, the November look, design/nov-look.md; same look as Sat's main reel 93-tabmono, so the one variable vs our trials is the opening).
- Topic from the web study's Fri 8 Jan slot ("A toggle switch snaps across with no give"); the 8 Jan main slot needs a new topic.
TRIED AND REJECTED: none yet.
NEXT: bar review, cloud draft, finish render, unhide; posted-check ~20:30 IST Sat 26.
STEP: build, local draft, bar review, cloud draft, finish render, unhide.

## LOCKED
- experiment 6: 0-1.1 s the fixed switch springs on and holds, a visible ~0.55 s rewind, the fault from ~1.4 s (design/trial-plan.json ladder; K15 rewind grammar)
- the November look (design/nov-look.md): question hook that leaves ~2.4 s, one small card, amber accent, red on the fault only

## CLIENT
CLIENT NOTES: 0 of 0 hold (no draft yet)
OWNER CHAT CALL 2026-12-23: studio decides (design/posting-plan.md 1); no Good asked; Sat 26 web trial, experiment 6 (client 23 Dec 06:32 IST: go ahead)

## SCOUT
SCOUT (23 Dec): MDN linear() easing (developer.mozilla.org/docs/Web/CSS/easing-function/linear): points joined by straight lines; an output
  value may go above 1 and a percentage sets when it is reached, so linear(0, 1.15 60%, 1) runs to 115 % at 60 % of the time, then back to 100 %.
  Supported in current Chrome, Edge, Firefox and Safari (Safari 17.2+).
DO NOT SAY: that linear() is a physics spring (it is a drawn curve that looks like one); that switches must take exactly 300 ms.
SCOUT: DONE 23 Dec

## SCRIPT
SCRIPT: Why does your switch feel cheap? / You tap it, and the knob just teleports across. / No travel, no give, so it feels broken. / Here's the fix. / Slide it over a third of a second, on a spring curve that overshoots a touch. / It travels, lands, and settles. / Works on switches, tabs and sliders.

## GATE (18 items)
1. Topic: PASS: craft-feel family (button feels dead 1,573): a switch every viewer has tapped; one fix; real CSS (MDN linear())
2. Frame 0: PASS: the small settings card at .62 under the question, the switch springing on (the fixed result first, experiment 6)
3. Safe zone: PASS: title and card inside x 34-506, captions at y 686 left, send line y 764, nothing under the right-side buttons
4. No overlap: PASS: deck label above the captions; graph inside the card; send line below the caption
5. Motion: PASS: the switch springs on, the screen rewinds, then the knob teleports 5 times with a red flash and the graph's step; the code types; the knob slides on the spring 3 times, once slowed on "travels, lands, settles"; the chips land; the switch keeps flipping on the keep frame
6. Subtitles: PASS: scene captions word by word from line 2, 34 px, amber/red keywords
7. Voice: PASS: 6 sentences, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: tape-back on the rewind, a thud on every teleport, a soft tap on every spring flip, ticks while the code types; chord bed
9. Payoff: PASS: the knob travels, overshoots and settles with its curve drawn; keep frame with chips and the send line
10. Facts: PASS: MDN linear() (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-97-toggle, channel web, postOn 2026-12-26 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: one screen and its deck
15. Dead runs: PASS: the switch keeps flipping
16. Continuity: PASS: one screen from 0 to the end
17. Strobes: PASS: no flashes (the teleport outline fades over .55 s; the rewind lines are a bell over .55 s)
18. Element sound (web): PASS: every animated element has a cue (buildCues)

PREMIUM: animation 8/10 (spring vs teleport side by side on one switch, the path graph, the rewind), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
