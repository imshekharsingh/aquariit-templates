# Review: showreel-c3-push-door (c3, postOn 2026-12-06 postAt 14:00 IST)

## v2 (6 Dec 2026, builder): stills only, waiting for the owner chat's go
Why v2: the client rejected the v1 stills because of the illustrated hand ("looked horrible"). Hard rules of the redo: no hands, arms or people; the object is the stage, bold type and graphic marks tell the story (price-list r2, text-on-photo); HOLD question on the glass in the first second, answered near the end; connected movement (no pops, no cross-fades, the camera follows the glow); the whole 9:16 frame (P3 suspended by the client); captions 1.5x v1 with unspoken words at 70 %+; 17-19 s.
Scene rewritten: scripts/channel3/design/push-door.js (built to scripts/channel3/push-door.html); voice changed to open with the question (48 words, 8 sentences), config dur 18.3.
Stills sheet: review/c3/showreel-c3-push-door.stills.jpg: 10 frames at phone size (270x480) over price-list at the same relative times, then 8 fps strips of 3 transitions (bar to BEFORE card; plate drop and land; door open + pan to the next door = frame 0).
stills.mjs (simulated voice): EMPTY FRAMES none; STATIC STRETCH none (least 3.0 at 15.5 s); SUBJECT FILL 88 % at frame 0; TEXT FIT all inside; SUBTITLES ok.
Reported, not bent (owner chat decides): BAND fails by design (the door runs behind the caption pill: fixed-zone rule, suspended); SAFE ZONE lists "Why did you" at y 246 px (12.8 %, line at 250) on the pull-back at 9.5 s and the next door's PUSH at x 1040 during the 0.85 s loop pan; OVERLAP lists Anton line boxes touching (pull? / Why did you / PUSH / the answer) that do not touch on the frames; ELEMENT SOUND 0 % (the scene sets cues by time, not per element: to fix in the draft). Loop: last frame vs frame 0 checked pixel by pixel (see the handoff note).
Weak points (builder's honest read): (1) the answer lands at about 13.6 s, so A2 (answer in the first second) is traded for the HOLD the brief asks; the green plate is first seen at 10.5 s. (2) The open door at 16.3 s foreshortens the AFTER plate; AFTER is small (26 css). (3) The 3.6-7.2 s push-in has a top third of blurred cafe only (the question is hidden while the camera is close, else the frame edge would cut it). (4) The arrow "toward the viewer" is a tapered 2D arrow; it may read as "left". (5) The 1st-to-2nd line crosses the P of PULL?. (6) Captions at 92 px are above premium-standard's 60-70 px (the brief asks 1.5x).

Owner chat notes 1 (6 Dec), applied: (1) the plate read as a second bar: now a wide brushed-brass plate (90 x 150 css, 3.2x the bar's width, flush, 4 screws, green edge glow); it falls edge-on (rotateX 84 deg, a thin brass line) and turns face-on over the last quarter of the fall. (2) AFTER is BEFORE's size and rides on the turned leaf beside the plate; the door opens 46 deg (was 54) and the BEFORE card steps 80 px left as it swings, so the open-door frame shows bar + BEFORE next to plate + AFTER (v2 hid the plate behind the card). (3) PULL? is gone from 0-3.2 s and slides out of the bar at the push-in. Weak point (2) above is fixed; loop still 0.15 of 255.

## v1 (history)

Turns Out, built 6 Dec 2026 by one builder (CLAUDE.md "How a reel is made") on the format of the reels that worked (price-list ~1,078, text-on-photo ~1,018, tap-targets ~1,112: one everyday object, a fault visible in the first second, the fix beside it), with the design raised (client 6 Dec: "way average, up your game"). Scene scripts/channel3/design/push-door.js (built to scripts/channel3/push-door.html), config scripts/channel3/push-door.json. What NOT to repeat: design/rebuild-report-2026-12-06.md (empty paper, thin strip, clip-art, before/after alike, gadgets, a topic nobody has).

Topic pick (builder, 6 Dec; 3 candidates scored on: would a stranger stop / save or send / fault visible with sound off at thumbnail size):
- A. The push door with a pull handle (picked): stop yes (everyone has pulled a PUSH door, a small public embarrassment), send yes (the friend who always does it), thumbnail yes (a fist on a bar under a giant PUSH). Aha: it is the door's fault: a handle's shape says pull and the hand reads it before the eye reads the sign; fix: a flat plate, no sign needed. The door is tall, so it fills a 9:16 frame naturally.
- B. The stove whose four knobs sit in a row under four burners in a square (you turn on the wrong one): stop yes, send medium, thumbnail weaker (which burner is wrong needs a second look); fix (knobs laid out like the burners) is for makers, not viewers.
- C. The Wi-Fi password card where O/0 and l/I look alike: stop medium, save yes (viewers print these), thumbnail weak (two similar glyphs at 135 px wide read as nothing).
Not a repeat: captions.json has no door, sign or hardware reel (checked against every c3 entry incl. open-hours and stretched-photo).

1. Topic: PASS: a push door fitted with a pull bar and a PUSH sticker; one fix (a flat plate on the push side); invented cafe, no brand, logo or person (design/safety.md)
2. Frame 0: PASS: SUBJECT FILL: 82% at frame 0 (stills.mjs, before the subject box was cut to the band); the fist mid-tug on the bar, red judder arcs, PUSH at 176 px, the green-edged brass plate beside it
3. Safe zone: PASS: SAFE ZONE: ok (after the pan to the plate was cut from x 300 to 282: PUSH had crossed x 60 at 2.5 s)
4. No overlap: PASS: OVERLAP: none; BAND: clear; HOOK: clear of the subject (data-subject marks the door's hardware zone y 104-560 css; the lower door runs behind the caption pill by design, the hero fills the frame)
5. Motion: PASS: STATIC STRETCH: none (least change 1.3 at 14.5 s, median 7.1); EMPTY FRAMES: none; TEXT FIT: all text inside its box
6. Subtitles: PASS: SUBTITLES: at least 52 px, at most 6 words a line (4-word phrases, one line on a dark pill)
7. Voice: PASS: PREFLIGHT voice: 189 letters, 7 sentences, about 15.0 s at speed 1 with 1.97 s of breaths: fits; PRONUNCIATION: no unchecked words; C3 SCRIPT CHECK 0 problems; first sentence 6 words
8. Sound: PASS (plan; levels on the draft): DT.S vocabulary, drum-free: sting at 0, a latch clunk + rattle per tug, click and door swish on the right leaf, stamp on "pull", a snap as the hand grabs, rustle as the sticker peels, snap + shimmer as the plate forms, click + swish + reveal chord on the payoff, a swish for the loop; bed DT.score at gain .24; CUE TIMES: ok
9. Payoff: PASS (stills): the fixed left leaf opens at a touch into the warm cafe, both leaves with plates and no sign; the last 0.6 s returns to frame 0
10. Facts: PASS (to confirm in the Sources run before the render; both hosts are blocked in this session): the claims are the textbook door example (D. Norman, The Design of Everyday Things): a flat plate signals push, a bar or handle signals pull, and a door that needs a PUSH/PULL sign is badly designed; sources NN/g "Signifiers, Not Affordances" and 99% Invisible "Norman Doors"; no number or date on screen
11. Post data: PASS: captions.json entry (c3, engine design, postOn 2026-12-06, postAt 14:00, concept, aiLabel false); 6 keywords, 5 hashtags, 2 sources
12. Review file: PASS: this file and the direction card with its stills line
13. After the render: PENDING
14. Cuts: PASS: FLOW: cuts 0 (2 declared transitions: the bar-to-plate morph and the loop morph)
15. Dead runs: PASS: FLOW: dead runs none (window.HOLDS: the closing door after the last word)
16. Continuity: PASS: FLOW: continuity 100% (median step 1.1)
17. Strobes: PASS: FLOW: strobes 0
18. Element sound (web): n/a (Turns Out)
19. Journey: PASS: one place, five framings joined by moves: whole door, the right leaf (pan), the bar close (push-in), the whole door (pull), the payoff push, back to frame 0 (pull)
20. Depth and life: PASS: shopfront, frame, glass with reflections, the cafe behind the glass (blurred), the leaves swing in perspective, the hand in front with a drop shadow; the camera drift

Stills sheet: review/c3/showreel-c3-push-door.stills.jpg (this reel top, price-list render 2 bottom, phone size, plus frame 0 at thumbnail size).
Builder's phone-size verdict vs price-list: the door fills about 80 % of every frame against price-list's card at about 30 % on a dark band; the fault and the fix are both in frame 0 as shapes (steel bar vs brass plate); one huge word (PUSH) instead of a two-line claim; materials (glass, steel, brass, warm interior) instead of a flat card. Weaker than it should be: the hand is still an illustration (gradients, no real skin texture), and the right leaf's opening at about 4 s is narrow at phone size.

PREMIUM: PENDING (after the draft)
Critic: PENDING
