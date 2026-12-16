# showreel-c3-lift-buttons: STORYBOARD v2 (16 Dec 2026, takes the v1 critic's six changes)

Topic, safety and fact: as v1 (below). Voice sample run 49836864020 (speed .9): v1 lines read 3.3 w/s, clear; re-time v2 at the build.

## Script v2 (45 words)
1. "The lift doors are closing, and you hit the wrong button." (0.2)
2. "Open and close are the same three shapes, turned around." (3.8)
3. "Turns out, a symbol alone is easy to misread. It needs a word." (7.3)
4. "So put the word right next to it: open." (11.2)
5. "Now nobody has to guess, even in a hurry." (14.4)   DUR ~18.6

## Look (critic fix 4/5; Turns Out L2 colours on a lift-lobby object)
Doors (back layer, full frame) warm graphite steel #3d3833 -> #2a2622, blur 4 px, vertical brushed sheen; amber #f2b45c lives ONLY in the
door gap (light from the lobby) and spills a soft floor pool when the doors are open. HERO: the satin-steel plate #d4d6d9 -> #9a9ea3, 400 x 330,
radius 28, the brightest thing in frame; a floor display strip on top of the plate (dark glass, amber-free warm white "G" and a down arrow).
Buttons 170 px, black glass #111 with a chrome ring; symbols 100 px wide, warm white #fff4e2. Fault: pencil vermilion #D93A22. Fix: cobalt
#2348E0 (ring + the word OPEN). Hook: Instrument Serif, "Which one" 56 css px, "opens" italic vermilion 104 css px, "the door?" 56 px, y 110-260.
Caption top y 720 (75 %). Three supporting tiles (88 px, glossy, <3 % each): a shopping bag (kraft tan), a hand-cursor "tap" tile (steel),
a "?" tile (vermilion on cream); they live in the side columns x 20-108 / 432-520, y 330-610, drift, jolt on events, pop on cues.

## Frames (still camera; hand-overs only)
| # | Time | Voice | Hero spot | What arrives / transforms | Out |
|---|------|-------|-----------|---------------------------|-----|
| 1 | 0.0-3.8 | 1 | plate; finger already ON ">|<" (clock starts 0.4 s into the press) | 0.0 doors 120 px apart and closing, amber gap; 0.25 hook on; 0.4 pencil rings the pressed button vermilion; 0.6-1.0 the pencil writes OPEN under the other button (A2, the answer visible at 1 s) and taps it twice; 1.2 doors thud shut (2-frame shudder), amber gap gone, floor display flips G -> arrow; 1.8 finger lifts; 2.4 the three tiles travel in to the side columns; 3.0 bag tile jolts (left behind) | the close symbol lifts off its button on "Open and close" |
| 2 | 3.8-7.3 | 2 | the close symbol, 170 px, over the plate (plate steps back .9, dims to 70 %) | 4.4 its two triangles spin 180 deg in place (0.37 s, 0.08 s stagger): it IS open; 5.3 spin back: close; 5.9 the open symbol rises beside it, both bars flash; 6.5 tap tile wiggles | the symbols drop back into their buttons |
| 3 | 7.3-11.2 | 3 | plate; finger hovers between the buttons | 7.6 the pencil ERASES the OPEN label (on "alone"); 8.2 and 9.4 the doors tick closer in the back (the gap re-opened at 7.3 for the retry); finger wobbles L-R 0.35 s steps; 9.0 "?" tile pops into the hover point | pencil swings in on "So put the word" |
| 4 | 11.2-14.3 | 4 | plate | 11.3-11.9 the pencil writes OPEN (cobalt) under the open button, 12.4 CLOSE (smaller, steel) under the other; 12.8 the open ring turns cobalt; tiles nod | doors re-arm: gap at 120 px, closing |
| 5 | 14.3-18.6 | 5 | plate | 14.5 doors closing again, 14.9 finger goes straight to OPEN, press 3 % in + spring; 15.3 doors bounce open, amber floods, floor pool; 15.6 bag tile hops through the gap; 16.4 end line "Label the button." (Inter Tight 600, 62) | 18.3 doors start closing = frame 0 loop |

Motion target: no gap over 1.0 s, 17+ moves / 10 s, median 0.33-0.45 s. Sound as v1.

## STORYBOARD v1 (kept for the record) (16 Dec 2026, Turns Out auto-build for Thu 17 Dec)

Topic test (16 Dec audit): a real everyday shop object (the lift in a mall) fills frame 0; the flaw (two arrow buttons that are near mirror
images) is obvious at phone size in 1 s because the doors are already closing on you and your finger is on the wrong one. Fresh topic: no
lift, elevator or button-symbol reel in captions.json, topic-bank or c3-queue. Sibling of our hits push-door (door says one thing, does
another) and stove-knobs (which control is which). Safety: no people shown (a cartoon hand only), invented mall, no brands.

Fact (primary source, read 16 Dec 2026 via the Sources workflow, run 49836770356): NN/g "Icon Usability": "Due to the absence of a standard
usage for most icons, text labels are necessary to communicate the meaning and reduce ambiguity." and "a text label must be present alongside
an icon to clarify its meaning". The voice claims only that (plus what the viewer sees: the two arrows mirror each other). No statistic.

## Script (v1, ~47 words; voicecheck sample dispatched 16 Dec, speed .9; times below are planned, pin from the run)
1. "The lift doors are closing, and you hit the wrong button."
2. "Open and close are two arrows, almost mirror images."
3. "Turns out, a symbol on its own makes you stop and think."
4. "So put the word right next to it: open."
5. "Now your hand finds it before the doors do."
Planned voice.at 0.2 / 3.9 / 7.4 / 11.0 / 14.2; DUR ~18.5 (A1: 17-19.5 s).

## The idea in one line
One brushed-steel lift button panel is the hero; the doors behind it are closing; your finger hits "close" by mistake; the two symbols lift
out and fold onto each other (mirror images); the pencil writes OPEN under one button; replay: the finger goes straight to it and the doors
bounce back open.

## The stage (css px, 540 x 960; camera STILL, Ref 42 grammar: one hero spot, things arrive and transform in it)
- BACK LAYER: the lift doors, full width, y 0-960, brushed steel with a warm vertical sheen, a dark gap that narrows (frame 0: gap 120 px and
  closing). Soft blur 2 px so the hero reads; a warm amber mall light spills through the gap (the light narrows as the doors close).
- HERO SPOT (x 70-470, y 300-640, centre y ~49 %): the button plate, 400 x 300, radius 28, satin steel (#c9ccd0 -> #8d9196), 1 px top
  highlight, no dark outline, contact shadow on the wall. Two round buttons 150 px, glossy black glass with a chrome ring; symbols lit
  warm white (open = triangles pointing apart with the bar between: "<|>"; close = triangles pointing in: ">|<"), drawn as SVG.
- THE HAND: a stylised fingertip (warm tan, lighter nail, soft shadow), never near-white.
- HOOK: Instrument Serif, y 120-230, "Which one opens the door?" with "opens" italic vermilion, 200 px+ on "opens"? (no: 6 words, 2 lines,
  ~84 css px; the fault word italic). Caption pill y 742 (top 75 %).
- PROPS: the red pencil (rings the wrong button, writes OPEN), a small tilt chip "mirror" with a dashed axis.

## Frames (every change is a hand-over in the hero spot; no cuts, no fades, no camera pans)
| # | Time | Voice | Hero spot | What arrives / transforms | Hand-over out |
|---|------|-------|-----------|---------------------------|---------------|
| 1 | 0.0-3.8 | 1 | panel; finger already on ">|<" at 0.0 (scene clock starts 0.4 s into the press) | button glows on, doors slam the last 120 px by 0.5 s with a 2-frame shudder, the amber light snaps off; pencil rings the pressed button vermilion by 0.5 s; hook on by 0.4 s | the two symbols lift off their buttons on "Open and close" |
| 2 | 3.8-7.3 | 2 | the two symbols, grown to 170 px, side by side over the panel (panel steps back .9, dims) | a dashed vertical axis drops between them; the left symbol flips across it and lands on the right one: they almost coincide (only the bar position differs) | the pair splits back towards their buttons |
| 3 | 7.3-10.9 | 3 | panel back; the finger hovers between the two buttons | finger wobbles left-right (hesitation), a "?" tile pops, the doors tick closer in the back (2 small steps) | the pencil enters on "So put the word" |
| 4 | 10.9-14.1 | 4 | panel | the pencil writes OPEN under the open button (draw-in, 0.6 s), then CLOSE under the other (smaller, faster); the open button's ring turns the fix colour | rewind: doors open again, finger lifts |
| 5 | 14.1-18.5 | 5 | panel | replay of frame 1: doors closing, the finger goes straight to OPEN, press (3 % in, spring back), doors bounce open, amber light floods back; end line card "Label the button." | hold, then loop to frame 0 (doors closing) |

## Colour story (client 16 Dec: no colour patches, one premium combination)
Frame family: warm graphite + satin steel (neutrals, warm 30-40 deg). Content: the lit symbols warm white. Problem accent: pencil vermilion
#D93A22 (Turns Out fault colour). Fix accent: soft mint-teal #57c9a6 (one ring + the word OPEN). The amber mall light (#f2b45c, low alpha)
is the mood: on when the doors are open, gone when they shut. Nothing else coloured.

## Motion and sound
Still camera; the doors are the clock of the story (closing = tension, bounce open = release). Moves 0.3-0.45 s with a small overshoot;
idle life: the steel sheen drifts, the button glow breathes, the finger never stops still. Sound (ours to own): door rumble + soft thud at the
shut, a hard click on the wrong press, a dry tick per door step, pencil scratch on the writing, a warm chime + door whoosh on the open; bed
-6 dB under voice, score tense (1-3) -> lift (4) -> resolve (5).

## Checks it must meet
Frame 0 mid-fault (doors moving, finger down, nothing drawing in); hook by 0.5 s; text 36 px+ as drawn; SPREAD; caption band clear of the
panel; 17-19.5 s; one fix (A3); fix on screen early enough to meet A2 (the OPEN label is shown as a ghost under the button at 1.6-2.4 s,
then written for real at 11 s: CHECK with the critic).

## Critic projection (board v1)
Critic, 16 Dec 2026. PROJECTED: STORY 7, LOOK 7, MOTION 6, SOUND 8, CLARITY 7 = 35/50. REVISE (bar 44).
Weakest MOTION: nothing new 0.5-3.8 s (3.3 s gap; C5 max 1.2 s), ~13 moves/10 s vs ~19. Frame 2 cannot work: each symbol is left-right
symmetric, so flipping it across an axis gives itself, not the other.

FIX (6):
1. Frame 2 (3.8-7.3 s): close symbol at 170 px; its two triangles each spin 180 deg in place (0.37 s, 0.08 s stagger) and it becomes open, then back. Line 2: "Open and close are the same three shapes, turned around." -> Scriptwriter, Motion. +2
2. No gap over 1.0 s, 17+ moves/10 s: 1.2 s doors thud + light off; 1.8 finger lifts; 2.4 three 88 px tiles (lift, hand, "?") travel into side columns x 20-108 / 432-520, y 330-610 (door ticks 8.2 / 9.4 s in beat 3). -> Motion. +1.5
3. A2: pencil writes OPEN under the open button 0.6-1.0 s after the wrong press, erases it on "on its own" (~7.6 s), rewrites 11.0 s; drop the ghost. -> Motion. +1
4. Fix accent cobalt #2348E0 (L2 C1), not mint; doors #3d3833 -> #2a2622, blur 4 px, so the plate (#d4d6d9 -> #9a9ea3) is the brightest thing; amber only in the gap. -> Art director. +1.5
5. Buttons 170 px, symbols 100 px wide, warm white #fff4e2 on #111 glass; "opens" 104 css px (208 at 1080, C4), rest of hook 56 px; caption top y 720 (75 %). -> Art director. +1
6. Line 3 "Turns out, an icon alone is ambiguous; it needs a word."; line 5 "Now nobody has to guess." -> Scriptwriter. +0.5
All six: ~42-43, still under 44; re-project v2.

(a) Partly: at 360 px the symbol is ~60 px, each triangle ~20 px; direction barely reads. Doors, red ring and hook carry "wrong press", and the confusion is the topic; passes with fix 5.
(b) Yes as boarded (the 1.6 s ghost misses 1 s and spoils the hesitation). Fix 3 meets it and turns line 3 into an erase.
(c) Lines 1, 2, 4 yes. "Stop and think" stretches "ambiguity"; "before the doors do" claims speed NN/g never states. Fix 6.

## Critic projection (board v2)
Critic, 16 Dec 2026. PROJECTED: STORY 8, LOOK 8, MOTION 7, SOUND 8, CLARITY 7 = 38/50. REVISE (bar 44).
v1 changes: 1, 3, 4, 5 landed. 2 PARTLY: nothing new 9.4-11.2 s (1.8 s), 12.8-14.3 (1.5), 16.4-18.3 (1.9); ~13.5 moves/10 s vs 17. 6 PARTLY: "even in a hurry" claims speed NN/g never states. Script is 52 words, not 45: line 3 (3.9 s) runs into line 4 at 11.2 with no breath.
New fault: plate x 70-470 overlaps the tile columns x 20-108 / 432-520 at y 330-610.

FIX (4):
1. Plate centre y 52 % (C1; y 334-664). Tiles 72 px: two at y 262-334 (x 16-88 / 452-524), one at y 668-712 x 30-102. Hook y 90-240. Nothing touches the plate. -> Art director. +2
2. Fill the gaps: 10.3 third door tick + "?" jolt; 13.5 bag tile slides 40 px towards the gap; 17.2 tiles bow, amber pool shrinks. 17+ moves/10 s. -> Motion. +2
3. CLOSE in ink #17150F (steel on steel ~1.2:1). Vermilion "opens" on a paper pill #ECE7DD (~2.8:1 on #3d3833). Bag tile cream, not kraft (no extra hue). -> Art director. +1
4. Line 5 "Now nobody has to guess." (48 words). Erase pinned to the voiced "alone" (~8.5 s, not 7.6). -> Scriptwriter, Motion. +1
All four: ~44. Re-project before build.

## v2.1 (builder, 16 Dec): takes the v2 critic's four changes (projected ~44 with all four)
1. Plate centre y 52 % (y 334-664); tiles 72 px: two at y 262-334 (x 16-88, x 452-524), one at y 668-712 (x 30-102); hook y 90-240; nothing touches the plate.
2. Gaps filled: 10.3 s third door tick + "?" jolt; 13.5 s bag tile slides 40 px towards the gap; 17.2 s tiles bow, amber pool shrinks.
3. CLOSE written in ink #17150F; "opens" sits on a paper pill #ECE7DD; bag tile cream.
4. Line 5 = "Now nobody has to guess." (48 words); the erase lands on the spoken "alone" (~8.5 s, pin from the voice run).
Next: a 5 s silent LOOK SAMPLE of 0-5 s (client 16 Dec 21:08 IST: samples before any full draft), then the full build on his OK.
