# showreel-c3-hydroplane: DRAFT grade, round 4 (independent critic, 21 Dec 2026)
Critic built no part of this reel. Looked at: every full-size page5 frame (38 frames, 0.0-19.0 s; local draft PASS b9316c38) one by one at 1080x1920 for 0.0, 0.5, 6.0, 9.0, 19.0 and as 1080-wide crops of the tire/water band (y 1180-1480) for all 38; the contact sheet review/c3/showreel-c3-hydroplane.fullsize-page5.jpg; the bar sheet review/c3/showreel-c3-hydroplane.bar.jpg at full size; the scene diff of 72fbb6e. Scope asked: the 4 round-3 fixes and anything new they broke. I cannot hear: SOUND carried from round 3.

CLIENT NOTES: 0 of 0 hold (no draft in the app; studio decides, posting-plan 1)

## Round-3 fixes: did they land
1. Water sheet as a flat film: LANDED (0.0-11.0 s). No bevel, no front face, no drop shadow; a soft blurred film in road perspective with a thin 1.5 px wave line and ripple rings at each tire, about y 1320-1380 at 1080. It reads as a puddle on the road.
2. Sliding at frame 0: LANDED. At 0.0 and 0.5 s the body is already turned (roof bar and window skewed, left corner low), spray fans off both rear tires and the near road edges have moved against the car. With the sound off, 0.5 s reads as a car going sideways on water; 3.0 s makes the bigger step.
3. Red reflection blobs: LANDED. Replaced by two soft 12x24 css streaks under the lights (5.3-11.0 s, x about 160 and 860 at 1080); they read as reflections in the film.
4. Water I-beam at the tire gap: LANDED. Tick at x about 230, y 1300-1340 (about 36 px), directly under the left tire, label "water" under it (5.3-10.2 s).

## New fault from fix 4
- 6.2-10.4 s: the red dashed "road" lozenge (scene line 3725, `rect x = tx0 + 10`, 68x12 css, HERO red, dash 6 5, opacity pulsing sin(t*9)) is positioned off the tick, and the tick moved, so it now floats at x about 245-385, y 1325-1350 at 1080: half under the left tire, half in the gap, unlabelled, pulsing about 1.4 times a second in the reel's hottest colour right beside the "water" label. At full size it reads as a leftover selection box; at phone size as a blinking red smudge beside the hero. Clearest at 6.5, 7.0, 8.0, 8.5, 9.0 s. This is the one thing between this draft and the bar.

DRAFT REVIEW round 4 (critic, 21 Dec 2026): GRADE: STORY 9, LOOK 7, MOTION 9, SOUND 8, CLARITY 9 = 42/50 (sheet 18 Dec; vs its card); PREMIUM animation 8/10 (t 10.2 rigid yaw), cleanliness 7/10 (t 0.5 water now a film; t 6.5-10.2 the dashed red box), premium 7/10 (t 19.0 clean end); REF PATTERNS: 4 of 4 on screen; LOCKED: 4 of 4 hold

- STORY 9: frame 0.5 now shows the fault, so the hook and picture agree from the first frame. Same story as round 3.
- LOOK 7: the water is fixed and the car is finished, but the pulsing red dashed box at 6.2-10.4 s sits beside the hero in the hottest colour. What keeps it from 8 once that goes: the end "brakes off" pill sits on the rear-glass corner (19.0 s, x 115-350, y 878-932), and the scene is flat mist with no light event of its own.
- MOTION 9: slide from frame 0 holds; rigid yaw, eased rewind, settle on "slowly", rings on "brake" unchanged.
- SOUND 8: unchanged from round 3 (cue file and meters; So10 still N, no person has listened).
- CLARITY 9: "water" is now named at the tire; the red box next to it competes with the label for 4 s.

Nothing else is broken at phone size: no cut, pop, overlap or cut-off text in the 38 frames; text 36 px+ and above y 1574 at 1080.

## BAR (same session): BELOW: finish N (line in review/c3/showreel-c3-hydroplane.md)

## FIX (1 item)
1. 6.2-10.4 s, scene line 3725: remove the red dashed "road" rect, or if it stays, make it a solid steady (no pulse) ink-grey 2 px tread line ON the road directly under the left tire (x = tx0 - 34 css to tx0 + 34, y = BY), never red and never blinking. Removal is the safer change. -> Motion designer

CRITIC: NOT READY: 42/50, all four round-3 fixes landed and nothing else broke, but BAR is BELOW on finish for the pulsing red dashed box at 6.2-10.4 s that fix 4 pushed beside the tire. One line in the scene; after it, a re-run of the local draft and a look at the 6-10 s frames by a reviewer clears it.
