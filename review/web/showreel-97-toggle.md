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

SCRIPT: TIMED 23 Dec 53 words, 22.11 s, 2.40 w/s (voice pack 32bcd632b6c1, af_heart .86, gap .55; spoken 0.07-22.18 s)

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
2. Frame 0: PASS: AUTO SUBJECT FILL: 9% at frame 0 (the winners' small card at .62 under the question, design/nov-look.md); the small settings card at .62 under the question, the switch springing on (the fixed result first, experiment 6)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title and card inside x 34-506, captions at y 686 left, send line y 764, nothing under the right-side buttons
4. No overlap: PASS: AUTO OVERLAP: none; deck label above the captions; graph inside the card; send line below the caption
5. Motion: PASS: the switch springs on, the screen rewinds, then the knob teleports 5 times with a red flash and the graph's step; the code types; the knob slides on the spring 3 times, once slowed on "travels, lands, settles"; the chips land; the switch keeps flipping on the keep frame
6. Subtitles: PASS: scene captions word by word from line 2, 34 px, amber/red keywords
7. Voice: PASS: AUTO PREFLIGHT voice: fits; 6 sentences, af_heart .86 (the winners' voice and speed)
8. Sound: PASS: tape-back on the rewind, a thud on every teleport, a soft tap on every spring flip, ticks while the code types; chord bed
9. Payoff: PASS: the knob travels, overshoots and settles with its curve drawn; keep frame with chips and the send line
10. Facts: PASS: MDN linear() (read 23 Dec 2026)
11. Post data: PASS: captions.json showreel-97-toggle, channel web, postOn 2026-12-26 20:00, hidden true until the finish render; trial
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; one screen and its deck
15. Dead runs: PASS: AUTO FLOW: dead runs none; the switch keeps flipping
16. Continuity: PASS: AUTO FLOW: continuity 43% (calm web line); one screen from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0; no flashes (the teleport outline fades over .55 s; the rewind lines are a bell over .55 s)
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 46 of 46 animated elements have a cue (100%): ok; every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (web trial thread, 23 Dec): stills 0-22.7 s opened at 540x960: frame 0 small settings card under the question, the switch springs on then rewinds, every teleport with the red step on the graph and the track outline, 0 ms deck, code legible at 12.4 s on the small card, the slowed flip with +15% at the peak, 300 ms deck, chips and send line clear of the caption
PREMIUM: animation 8/10 (spring vs teleport side by side on one switch, the path graph, the rewind), cleanliness 8/10 (one screen, one deck, one accent), premium 8/10 (the November winners' type and colour)
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

LOCAL DRAFT: FAIL 6e8b7f48 PACE 0.0s 1 problem(s): sentence over 4.5 words/s (a short line over 4.0), not heard, or a pause out of range: "Why does your switch feel cheap?" 4.48 words/s at 0.0 s |
UI CLEAN: PASS (showreel-97-toggle; 2026-12-23T07:51Z)
SCRIPT CLEAR: PASS (showreel-97-toggle; 2026-12-23T07:51Z)
HERO IDLE: PASS (showreel-97-toggle; 2026-12-23T07:51Z)
HERO ACTS: PASS (showreel-97-toggle; 2026-12-23T07:51Z)
PREFLIGHT-ALL: PASS 6e8b7f48 (showreel-97-toggle, 45 s)

## LAB lines (2026-12-23, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 128 px at 1080 wide, 3.6x the median word (36 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.34
- LAB ticks: 0.09 high-band ticks a second against 3.26 picture actions a second; 28 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +24 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -13.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.5 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -15 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 270 deg, saturation 9 %))
- OWNERCHECK N7 PASS: median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +24 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)
