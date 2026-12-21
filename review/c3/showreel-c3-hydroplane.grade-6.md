# showreel-c3-hydroplane: grade, round 6, voice v2 (independent critic, 21 Dec 2026)
Critic built no part of this reel. Looked at: all 40 page7 frames (/mnt/project-files/fullsize/showreel-c3-hydroplane/page7, fallback timing, no voice); 16 stills filmed WITH the real voice pack 2b746bc65925 (0.3, 3.3, 3.8, 5.9, 7.3, 8.6, 9.0, 10.3, 10.7, 12.4, 13.6, 14.6, 15.4, 16.1, 17.7, 18.5 s) and the scene's event times (window.__T); words.json of the real voice; the bar sheet review/c3/showreel-c3-hydroplane.bar.jpg at full size; the FACTS line (California DMV handbook, Hydroplaning). I cannot hear: the voice is judged on the script and the word times.

CLIENT NOTES: 0 of 0 hold (no draft in the app; studio decides, posting-plan 1). Client reaction outside the file (owner chat): "the voiceover was unclear" -> scored below as CLARITY.

## (a) The script, heard once
"You hit a puddle, and your car starts sliding. / That's hydroplaning: your tires are on water, not road. / Turns out, braking now can throw you into a skid. / Ease off the gas slowly, until your tires find the road. / On water, ease off and don't brake."
- Each round-5 voice fault is gone: the topic is named on line 2 (3.77-4.77 s, 1.0 s for the word) as the cause, not a label at the end; "puddle" now matches the hook on screen; one tense (present); "now" replaces the vague "here"; the fix says its result ("until your tires find the road"); the last line is a rule (where + what), not a copy of line 4.
- Source: matches the DMV lines ("riding on water because the tires lose all contact with the road"; "applying the brakes ... could throw the vehicle into a skid"; "Slow down gradually"; "Do not use the brakes"). Nothing claimed past the source.
- Left, not blocking: line 3 is the fastest: "braking now can throw you into a" is 7 words in 1.66 s (8.52-10.18, about 4.2 w/s) with only 0.075 s after "Turns out" - the warning is clear but quick. "not road" (6.27-7.22) is clipped next to "find the road" later; both read fine at phone speed.
- Pace: 46 words, 0.26-18.27 s = 2.55 w/s; sentence gaps 0.59 / 0.55 / 0.59 / 0.63 s.

## (b) Voice and screen where they meet (real voice)
- 0.3 s hook "Hit a puddle. Now you're sliding." while the voice says "You hit a puddle ... sliding" (0.61 / 2.11 s): match.
- 3.3 s title "Tires on water, not road" in (title 2.89 s); caption "That's hydroplaning:" lights on the word (3.77 s): match.
- 5.9 s "water, not road." caption with the "water" tick at the tire (water 5.67 vs word 5.82): match.
- 6.87 s brake flare + twitch lands under "not road", 1.65 s before the voice says "braking" (8.52 s; a second pulse at 8.37). It reads as the driver's reflex that line 3 then names; kept by design (cause before its name), noted only.
- 10.03 s slew, "skid" goes vermilion; word 10.18 s: match.
- 12.15-12.5 s tires drop to the road and the teal contact patches draw (T.settle = slowly - .05, T.draw +.3) while the voice is on "slowly" (12.35); the voice's new result clause "until your tires find the road" comes 13.21-15.23 s, "road" at 14.48 s. The picture shows the result 2.3 s before the voice says it: at 13.6 and 14.6 s the car is already parked on dry road while we hear "until your tires find the road". This is the one place the new script and the old picture disagree. -> FIX 1.
- 15.87 s "On water:" card in at 15.72 s, the teal line lights on "ease" (16.54), "brakes off" mark at 17.22 on "brake" 17.57: match. Card text = voice text.

## (c) Picture
Nothing broken in the 40 frames: no pop, overlap, cut-off text; text 36 px+ and inside x 500 / y 787 (css); the empty title pill at 3.5 s on page7 is the no-voice fallback (with the voice the title is in at 2.89 s, frame 3.3 s). Same picture that held the bar in round 5.

GRADE round 6 (critic, 21 Dec 2026): GRADE: STORY 9, LOOK 8, MOTION 8, SOUND 8, CLARITY 8 = 41/50 (sheet 18 Dec; vs its card); PREMIUM animation 8/10 (t 10.0 slew on "skid"), cleanliness 8/10 (t 5.9 tire band), premium 7/10 (t 18.5 end card); REF PATTERNS: 4 of 4 on screen; LOCKED: 4 of 4 hold
- STORY 9: cause -> name -> warning -> fix with result -> rule; one told story, now in the voice too.
- LOOK 8: unchanged from round 5 ("brakes off" pill over the rear-glass corner keeps it from 9).
- MOTION 8 (was 9): the settle that was keyed to the old line end ("slowly") now runs 2.3 s ahead of the line's new result word "road" (14.48 s).
- SOUND 8: cannot hear; word times show clean gaps and a full second on "hydroplaning"; the fast stretch in line 3 keeps it from 9.
- CLARITY 8 (script): each line says one thing and the source backs it; held from 9 by the 2.3 s settle/voice gap and the quick line 3.

## BAR: HOLDS (line at the end of review/c3/showreel-c3-hydroplane.md; picture unchanged since round 5)

## FIX (1 item)
1. 12.15 s -> 14.5 s, Motion designer: key the tires' drop to the new result word, not the old line end. In scripts/explainer/c3-hydroplane.html replace `T.settle = T.slowly - .05; T.draw = T.settle + .3;` with a settle whose touch-down lands on "road" (2nd "road", 14.48 s), e.g. `T.road2 = at('road', 2, T.l4 + 3.0); T.settle = T.road2 - .35; T.draw = T.settle + .3;` (or a slow descent from "slowly" 12.35 s that touches on "road" 14.48 s). Then re-shoot 12.4 / 13.6 / 14.6 s with the voice and re-run the local draft. No script change needed.
Optional, not blocking: line 3 could breathe ("Turns out, braking now ..." with 0.25 s+ after "out") if the voice pack allows it; Scriptwriter.

CRITIC: NOT READY: 1 (tires settle 2.3 s before the voice says "until your tires find the road"; 12.15 s vs 14.48 s)
