# showreel-c3-hydroplane: STORYBOARD v2.1 (21 Dec 2026, Turns Out day-ahead build, posts Tue 22 Dec 20:00 IST)
First reel of the Turns Out phenomenon test (20 Dec verdict: 4 phenomenon reels in 7 days from the Tue 22 slot, judged Tue 29 Dec on sends +
saves per 1,000 reached; hydroplaning is topic 1).
v2 = critic round 1 (9/20) fixes: cause chain rebuilt on the DMV hydroplaning lines only (the brake is the wrong reflex, not the cause; "hold
the wheel steady" dropped); hero reframed to a low rear chase view (car visibly turned off its lane, brake lights = what you did, a 28 css px
lit water band under each rear tyre); every line timed on the real voice; one change per spoken word in the fix; text sizes, y, read times;
term "hydroplaning" only after the turn (source pill); keep frame >= 2 s; send pill 3.5 s+.

## v2.1 (critic round 2: 14/20; these lines WIN over the v2 tables below where they differ)
1. Fidelity (S9): frame 0 = the car nearly straight in its lane, FLOATING (yaw wobble <= 3 deg, tires on the water bands, 3 px bob, spray):
   hydroplaning, not a skid. Only the brake (lights on in the breath, 7.1-8.0) causes the skid, which starts ON the word "skid" (V.at) and holds
   0.7 s after it. In the gap 11.45-12.05 the moment REWINDS in place (0.55 s reverse scrub, lights go off as the brake is undone, the car is back
   to its pre-brake floating pose): the picture never shows easing off curing a skid without steering. Then the fix on its words: "Ease off the
   gas" = speed falls (dashes, trees, rain slow, spray shrinks); "slowly" = the water bands slide out, the tires settle 28 px onto the road and
   PV.draw traces the teal contact patches (draw ends <= 0.1 s before its GRASP); "brake" = the dark tail lights get a teal "off" ring
   (PR.restyle of the lens colour one step darker + ring), on the word.
2. Turn drawn in 3D (S4): yaw is drawn, not rotated: the rear face narrows (cos yaw), a flank strip widens on the far side, the car offsets
   along the lane lines; flat roll <= 2 deg. Skid yaw 24 deg. The water bands get a clear value step: band #ffffff 85 % with an ink #15191c top
   edge line, on a road darkened locally under the car (#7f898b), so they read at 360 px without the card.
3. Hook -> title change in the 3.6-4.0 gap (not on "water"); the "water" tick + label alone on "water". Hook word "puddle" -> "Hit standing
   water. Now you're sliding." is 6 words; keep "Hit a puddle." (plain words read faster) and keep "standing water" in the voice.
4. Ending (C1, C8, C9): the source pill leaves by 15.8. At 16.1 the WHOLE formula is on screen in the caption band (two lines: "Tires on
   water?" / "Ease off, don't brake."), each word highlighted as it is spoken (complete for 4.2 s). Send pill 16.4 under the title (title card
   y 112-168, send pill y 184-222). Marks after 17.6: "brakes off" 17.7, "tread on road" 18.05 (labels 20 px css = 40 at 1080, K13b in frame).
5. Captions (C4): chunks of 4 words or fewer, one line, max width 80 % of the frame, centred left of x 85 %.

## Idea in one line
You drove into standing water and the car started sliding: the rear tires are riding on a sheet of water, not the road. Your reflex is to
brake; turns out that can throw you into a skid. Ease off the gas slowly, don't touch the brake, and the tires come back down onto the road.

## Topic test, safety, fact
- Topic (core 1, posting-plan 1): something the viewer did themselves on a real street (drove into standing water in the rain, then reached for
  the brake). Phenomenon with a built-in send reason (safety: who drives you home in the rain). Fresh: no rain / tire / skid topic in
  captions.json, c3-queue or review/c3 (last five: lift buttons, glass door, fuel arrow, parking signs, vending tags).
- Safety: no people, hands or faces; an invented car (no badge, no brand, plate blank). Advice only as the source gives it.
- Fact (read 21 Dec 2026 via WebFetch): California DMV, California Driver's Handbook, "Safe driving"
  (dmv.ca.gov/portal/handbook/california-driver-handbook/safe-driving/), section Hydroplaning: "Hydroplaning is a vehicle riding on water because
  the tires lose all contact with the road." "A slight change of direction, applying the brakes, or a gust of wind could throw the vehicle into
  a skid." "Steer around standing water, if possible." If it starts: "Slow down gradually." "Do not use the brakes. Sudden braking may cause you
  to lose control of your vehicle." Voice claims, one to one: riding on water, not road (definition); braking can throw you into a skid
  (applying the brakes ... could throw the vehicle into a skid); ease off the gas slowly (slow down gradually); don't touch the brake (do not
  use the brakes). Nothing about steering is claimed (the DMV skid section's "turn the steering wheel in the direction of the skid" is a
  different situation; we stay out of it).

## Hook (core 2)
`Hook:` "Hit a puddle. Now you're *sliding.*" (6 words; Inter Tight 700, 30 px css = 60 at 1080, white card y 112-176, "sliding." vermilion).
Up 0.25-3.6 s (3.35 s; needs 2.5 s), then it becomes the FIXED TITLE "Tires on water, not road" (5 words, 26 px css = 52 at 1080, same card)
on line 2's "water" (~5.6 s) to the end. Second person, the action, the wrong result, no jargon.
`Opening count:` at 1.5 s = 3 things: the car (rear view, turned 12 deg off its lane, rear tires on bright water bands, spray), the lane lines
it has left, the hook card. Rain is the air.

## Script v2 (44 words, speed .85; real-voice spans from voicecheck run 50736497962: 3.22 / 3.10 / 3.44 / 3.36 / 2.48-2.96 s, 2.4-3.0 w/s)
1. "You hit standing water, and the car started sliding." (0.2 -> 3.42) = the hook; live captions OFF for line 1
2. "Your tires are riding on water, not road." (4.0 -> 7.1)
   breath 0.9 s: the brake lights flare on by themselves (your reflex), the car twitches
3. "Turns out, braking here can throw you into a skid." (8.0 -> 11.45)
4. "Ease off the gas slowly, and don't touch the brake." (12.05 -> 15.4)
5. "Tires on water? Ease off, don't brake." (16.1 -> ~18.9) = the formula; last word ~18.9, DUR 20.3 (last word 1.4 s before the end)
Pauses 0.6-0.9 s (all <= 1.0). Overall ~2.2 w/s across the reel.

## World (540 x 960 css, low rear chase view on a wet road in the rain, still camera, 1 % breathe; house look c3-mist-vermilion)
- Back (y 0-330): misty daylight street: pale sky #f3f6f6, a far row of sage tree / lamp silhouettes (#82a8a0 at 25-40 %) that slide slowly
  outward from the vanishing point (we are moving); rain streaks over everything at a constant speed (white 45 %, 1.5 px, 14 deg).
- ROAD (y 330-960): wet asphalt in perspective, vanishing point (270, 330): #a9b6b6 at the horizon -> #7f898b near the camera (light, not mud),
  two white lane lines converging to the VP, their dashes rushing toward the camera; mirror sheen of the brake lights on the wet road.
- HERO (centre (270, 540), ~330 x 220 css, the middle half of the frame): the rear of a small white hatchback (body #ffffff -> #d3dcdc, sage
  shade #82a8a0 on the lower panel, glass ink #15191c -> #2b3134 with a sky reflection, blank plate #f4f6f7, bumper ink), two tail lights
  (off = #d0401c mixed 55 % with ink; ON = #ef5a32 with a bloom on the body and the wet road), two rear tires (ink, tread grooves at the
  bottom). Contact shadow on the road. The fault pose: rotated 12 deg clockwise about its centre and shifted 30 px right of the lane centre, a
  12 px strip of its left flank visible (it is turned).
- WATER: under each rear tire a lit water band 28 px tall (white 70 % -> sage), the tire sits ON it (tire bottom 28 px above its dark road
  reflection, ink edge line on the band's top); a rooster-tail spray fan rises behind each tire (white droplets, 40-60 px tall).
- Caption band y 740 (77 %), one centred line, Inter Tight 600 22 px css (44 at 1080) on a white pill; the formula (line 5) IS the caption band
  line (bigger: 26 px css, 700), no second caption. Send pill y 192-232 under the title, 20 px css (40 at 1080), 16.4 s -> end (3.9 s).
- Source pill "California Driver Handbook · hydroplaning" 18 px css (36 at 1080) bottom-left of the title card, PP.pin, from 12.2 s.

## Frames (no cut, no fade, no pan: the car changes in its spot)
| # | Time | Voice | Hero spot | What arrives / transforms (one change per word) | Out |
|---|------|-------|-----------|---------------------------|-----|
| 1 | 0.0-3.42 | 1 | car on the water | 0.0 FINISHED: car turned 12 deg off its lane, tires on the water bands, spray fans, lane dashes rushing, rain; 0.25 hook card; on "water" the spray bursts higher; on "sliding" the car drifts a further 3 deg and 10 px right (follow-through settle) | hook holds |
| 2 | 4.0-7.1 | 2 | the left rear tire | "tires": light runs along both water bands (0.4 s); "riding": the tires bob 3 px on the water (floating); "water": a teal dashed tick grows across the gap under the left tire (tread -> road, 28 px) with label "water" (20 px css) AND the hook card becomes the fixed title; "not road": a hollow vermilion outline of the missing contact patch blinks on the road under the tire | tick + label hold to 11.6 |
| 3 | 7.1-8.0 | breath | tail lights | the brake lights FLARE on (your reflex): bloom over the body + a red sheen on the wet road; car twitches 1 deg | lights stay on |
| 4 | 8.0-11.45 | 3 | the car | "braking": lights pulse brighter; "skid": the car slews to 22 deg and 40 px right in 0.5 s (overshoot, settle), spray kicks; GRASP 10.4-11.2 holding the skid pose (rain, spray, dashes keep moving) | - |
| 5 | 12.05-15.4 | 4 | the car | IN PLACE (PR.restyle): "Ease off the gas": the lane dashes, trees and rain slow (speed falls over 1.5 s) and the spray fans shrink; "slowly": the car rotates back to 0 deg and slides into its lane (0.6 s, eased); "brake": the brake lights go OFF (0.35 s), the red sheen leaves the road | lights off |
| 6 | 15.4-16.1 | gap | the tires | the water bands slide out from under the tires and the tires settle 28 px down onto the road (0.35 s, 2 px bounce); K11 PV.draw: two teal contact patches traced under the tires (0.55 s, ends 16.0) | GRASP 15.95-16.6 |
| 7 | 16.1-20.3 | 5 | the car, straight, on the road | formula line word by word in the caption band; 16.4 send pill under the title; 17.0 / 17.35 PR.mark teacher marks on the held car: "brakes off" (tail light), "tread on road" (left tire patch); keep frame from 17.6: nothing new enters; car rolls on slowly (dashes slow), rain continues | rest |

## Pace (rule 11)
| time | kind | eye takes in | hero | Moves: | Around the hero: | voice |
|---|---|---|---|---|---|---|
| 0.0-1.1 | GRASP (fault) | car turned off its lane, on water | car holds its pose | spray burst, hook lands | rain, dashes rush, trees slide | talking |
| 1.1-3.6 | FLOW | it keeps sliding | car | drift 3 deg + settle, spray kick | rain, dashes, trees | talking |
| 3.6-4.0 | FLOW | - | car | water bands shimmer | rain, dashes | gap |
| 4.0-6.4 | FLOW | water under the tires | the tires | light runs the bands, bob, tick grows, label pops, title change | rain, dashes | talking |
| 6.4-7.1 | GRASP (cause) | the gap with "water" | tires hold | outline blinks | rain, spray, dashes | talking |
| 7.1-8.0 | breath + reflex | brake lights | car | lights flare, twitch | rain, dashes | pause |
| 8.0-10.4 | FLOW | braking = skid | car | pulse, slew + overshoot, spray kick | rain, dashes | talking |
| 10.4-11.2 | GRASP (turn) | the skid pose | car holds | none on the hero | rain, spray, dashes | talking |
| 11.2-12.05 | FLOW | - | car | tick + label fade, source pill pins | rain, dashes | gap |
| 12.05-15.4 | FLOW | the fix, word by word | car | dashes slow, spray shrinks, car straightens, lights off | rain slows | talking |
| 15.4-15.95 | FLOW, draw .55 s | tires down, grip | tires | settle + bounce, PV.draw patches | rain | gap |
| 15.95-16.6 | GRASP (fix) | tires on the road | car holds | none on the hero | rain, slow dashes, wet sheen | formula starts |
| 16.6-20.3 | keep frame + formula | the formula, the send line | car holds, rolling slowly | words land, send pill, 2 marks (by 17.6) | rain, slow dashes, sheen ripple | formula, then 1.4 s rain |
Read time: hook 6 words 0.25-5.6 (needs 2.5 s); title 5 words 5.6-20.3; "water" label 1 word 6.0-11.6; formula 6 words 16.1-20.3 (needs 2.5 s);
send pill 9 words 16.4-20.3 (needs 3.5 s); marks 2-3 words each 17.0-20.3.

Send line: "Tires on water? Ease off, don't brake." (6 words, spoken + on screen) over the car back in its lane, tires on the road, held 4 s; send
pill "Send to whoever drives you home in the rain." (9 words); caption's last lines: the same recipient, then "Ever felt a car slide in the
rain? One word: yes or no".

## Roles (7a)
- the brake lights = what YOU did (the reflex), and the thing the fix switches off on "brake";
- the water bands + "water" tick + empty patch outline = the cause made visible (tires on water, not road);
- the lane lines = where the car should be (the skid is measured against them; the fix brings the car back between them);
- lane dashes / trees / rain speed = speed (rushing while you slide, slowing as you ease off);
- the spray fans = how much water the tires are fighting (big -> small);
- the teal contact patches = the result (grip is back);
- the source pill = the claim's source, one line.
No decorative tiles, no icons, no figures.

## Code acts (7b): no code. The brake lights ACT (flare on as the reflex, throw the car into the skid, go off on "brake"); the water acts on the
tires (lifts them, then slides out and lets them down).

## Kit pieces (rule 9) and today's audit (21 Dec 09:00)
- K1 scene light: the tail lights are the light while braking (bloom on the body and a red sheen on the wet road); then the patches' teal bloom.
- K3 colour: PC.use = house look c3-mist-vermilion; PALETTE MATCH (qa.palette.look).
- K4 form light: body, bumper and tires lit as forms from the top (sky light).
- K11 VFX hero draw: PV.draw on the two contact patches at 15.45 s (one draw, trace .55 s); PV.drop on the send pill.
- K12 clean UI: hook/title card, caption band, pills from pu- type classes (Inter 600-700, >= 36 px at 1080).
- K13 in-place fix (REQUIRED from 21 Dec): PR.restyle on the tail lights (off on "brake"), PR.mark teacher marks "brakes off" / "tread on road"
  on the held car (K13b labels in frame).
- K14 parts: PP.pin for the source pill inside the title card.
- `Ref patterns:` Ref 49 in-place fix (one hero, fixed on the voice, teacher marks, formula); core 2 fixed title from the hook; design-study
  20 Dec keep frame (last 4 s = one readable frame: the straight car, patches, formula, marks); design-study 21 Dec "name who to send it to".

## Direction per beat (rule 10: movement, light, sound, camera)
1. movement: spray bursts, drift + settle (eio .5 s, 1 deg overshoot); light: brightest = the water bands under the tires; sound: rain bed,
   wet tire hiss, one water slosh on "water"; camera: still, 1 % breathe.
2. movement: light run (.4 s), bob (sine 3 px), tick grows (.3 s), label pops (back ease), title cross-change (.35 s); light: the left tire's
   band; sound: soft tick on "water", low slosh; camera: 3 % push toward the left rear tire from 4.0, eased back by 8.0.
3. movement: lights flare (.15 s attack), twitch 1 deg; light: the tail lights; sound: a short low thud; camera: still.
4. movement: slew with anticipation (-1 deg) then overshoot, settle .3 s; light: tail lights + red road sheen; sound: spray whoosh, a low
   tire scrub (no squeal); camera: still (the car moves, not the camera).
5. movement: speed falls (ease-out 1.5 s), straighten (eio .6 s, small overshoot), lights off (.35 s); light: the lights fade, sky light takes
   over; sound: rain thins, a soft release click on "brake"; camera: still.
6. movement: settle (.35 s, 2 px bounce), PV.draw; light: the patches' teal bloom on the road; sound: soft tap, PV swish + spark; camera: still.
7. movement: words land, pill drops, marks draw (.3 s each); light: the patches; sound: resolve chord, rain; camera: still.

## Colour story (house look c3-mist-vermilion, no wait)
Mist sky #f3f6f6 / #e6eded, road #a9b6b6 -> #7f898b, car body #ffffff -> #d3dcdc with sage shade #82a8a0, glass and tires ink #15191c ->
#2b3134, hero vermilion #ef5a32 / #d0401c ONLY on the brake lights, their road sheen, the hook word and the empty patch outline (<= 2 % of
the frame except the 0.35 s flare bloom), accent teal #16806f on the tick, the patches and the marks, text #15191c. Red leaves on "brake",
teal arrives on the settle: never both at full strength.

## Motion and sound plan
Motion floor targets (still share <= .15, median move <= .55 s, 2.5+ actions/s): rain streaks at constant speed over the whole frame (big
area), lane dashes and tree silhouettes moving (big area), spray particles, the wet sheen rippling; the car's own actions per line (bob,
drift, flare, slew, straighten, lights off, settle). PS.on({ g: .3 }); hand cues x .5; 80-120 ms clear of effects around "water", "skid",
"brake" and the last word; effects under 6.5 dB over the bed (N14 stems).

## Checks it must meet
Frame 0 finished and mid-fault; hook by 0.5 s; text 36 px+ at 1080; one fix; caption band clear of the tires (tires end y ~650); 20.3 s;
last word 1.4 s before the end; nothing touches at rest; no drawn people or hands.
