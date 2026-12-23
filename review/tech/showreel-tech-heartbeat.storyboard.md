# Storyboard v3: showreel-tech-heartbeat (Tech in 20 Sec, series episode Nº 5; board written 23 Dec 2026; no post date, captions hidden)

IDEA: "Why does your watch flash green?" Everyone has seen that green flash under a watch. It is the watch reading your heartbeat through your
skin: green light goes into the wrist hundreds of times a second, blood soaks up green, every beat pushes more blood through, so less light comes
back, and a sensor counts the dips. Money part: a budget band measures heart rate the same way (with light, PPG), so a pricey watch JUST for
heart rate is a SKIP; for the other features, BUY (DEPENDS stamp). Formula: "Only want your heart rate? Skip the pricey watch. Want the other features? Then buy."
CLIENT (23 Dec 10:33 IST): topics felt boring and too premium ("sub-premium" life); any topic is fine IF the story is real, goes into detail and
the animation is strong. Answer: an inside view (into the wrist) nobody has seen, opened from a thing everyone HAS seen (the green flash).
TOPIC TEST: everyday device (watch or budget band), non-techie question in their words, surprise (it watches your blood dim the light), inside
view, a money verdict for a normal buyer. Enlightens, not a trick. Global. Not power/battery. Non-AI.
SERIES (posting order set by the Tech rethink thread, 23 Dec: this is Nº 5) (series spec; the name "Pay or Skip" was dropped by Prashant 23 Dec ~11:50 IST, channel stays Tech in 20 Sec): tag "Nº 5" (no name) top-left all reel; DEPENDS stamp (split) lands ~0.2 s, one soft
thud; send line; end card heading "NEXT" + "Nº 6: is refurbished a worse phone?" (series rule: end cards <= 6 words; POS.install({ next }), no `name`); caption question / verdict / send line / "Buy or skip? Comment one word.";
no handle shown. Built ONLY from scripts/kit/payorskip.js once episode 1 is final (POS.install/stamp/mark/end), used unchanged.
LENGTH: ~35.5 s (series 30-35 s; Tech cap 40). 15 s cut: "Your watch is watching your blood dim a light." + SKIP (for heart rate alone).

## FACTS (primary, read 23 Dec 2026; re-open on build day)
- Apple Support "Monitor your heart rate with Apple Watch" (support.apple.com/en-au/120277): "uses what is known as photoplethysmography"; blood
  is red because it reflects red light and absorbs green light; "green LED lights paired with light-sensitive photodiodes"; "When your heart
  beats, the blood flow in your wrist, and the green light absorption, is greater"; "flashing its LED lights hundreds of times per second";
  30-210 BPM; "Even under ideal conditions, Apple Watch may not be able to get a reliable heart rate reading every time for everybody"; first
  tip: a good fit. (Infrared during sleep, every 5 s on Series 12 / Ultra 4: true, NOT used, too many facts.)
- Google Fitbit Help (support.google.com/googlehealth/answer/14237938): optical sensors, rapidly flashing green LEDs, light-sensitive photodiodes
  detect blood volume changes in the wrist; wear it a finger's width above the wrist bone, snug but not constricting.
- Xiaomi Smart Band 11 page (mi.com/sa-en/product/xiaomi-smart-band-11): "dual-LED, dual-PD" heart rate sensor, PPG; "This product is not a
  medical device." = a budget band uses the same method (PPG). We do NOT say it is as accurate, and we do not quote its accuracy claim.
NOT on screen or in voice: any medical use (no "detects heart problems", no diagnosis, no ECG/AFib), "as accurate as", "we tested/found", a band
price or brand name in voice, any Apple logo or Apple UI (our own drawn watch and band, no logo), blood shown as gore (vessels are dark shapes,
the story is the LIGHT dimming), "trick/hack" wording.
SOURCE PILL (in the verdict card): "Apple, Google, Xiaomi pages".


## Script v5 (~74 words, 6 sentence groups; speed .9; ~36 s; real-voice timing at the voice check)
Plain-words pass (rethink thread 23 Dec, after Prashant: samples sound robotic, words not simple, "each statement feels like a puzzle"): read aloud;
everyday words; each sentence follows from the one before; no "it" reaching back past one sentence; one fact per sentence; both halves of the
verdict; no "photodiode" or "PPG" in the voice ("a light sensor"). Voice choice is another thread's call: not changed here.
1. "Why does your watch flash green? It's reading your heartbeat."
2. "Flip it over. Green lights flash into your wrist, hundreds of times a second."
3. "Blood soaks up green light. Each heartbeat pushes more blood through, so less light comes back. [0.4 s breath] A light sensor counts those dips: seventy-two."
4. "A cheap band does this the same way, with light."
5. "Heart rate only? Skip the pricey watch. Want more? Buy it."   [the one short buying line; DEPENDS stamp lands on "Buy it"]
6. "Send this to someone buying a watch for heart rate."
Read-aloud check (builder, 23 Dec): S1 "It's" = the watch (same pair of sentences); S3 one idea per sentence, "those dips" points to the line
before; S4 "this" = heart rate (the 72 just said); S5 both halves, no accuracy claim ("same way" = same method, never "just as well").
Hook text (0.0-2.8 s, word for word what the voice says, one idea): "Why does your watch" / "flash green?" (second line in the lime accent).
Fixed title from 2.8 s: "How your watch reads heart rate"
Voice watch-outs: "seventy-two" spelled out; "reading" is fine (not the past-tense heteronym); "dips" not "drops".
CAPTION (hidden until a post date): "Why does your watch flash green? It's measuring your heartbeat with light. / For heart rate alone, a budget band
uses the same method: skip the upgrade. / Tip: fit matters (Apple, Google); Google says snug, a finger's width above the wrist bone. / Send this to someone
buying a watch just for heart rate. / Buy or skip? Comment one word." (no medical words; "Apple says readings may not be reliable for everyone" if room.)

## World (540 x 960 css, one camera journey: lift, flip, dive, rise; house look tech-graphite-cobalt, no board wait)
- Ground graphite (#16171a/#101113/#08090a), cobalt lift pool behind the hero, rim #c8d7ff, ink #efece2. The watch's LED light = house accent
  lime #9be15a (the only green; it IS the subject). Blood/vessels = deep graphite shapes with a soft rim (no red, no gore: the story is the LIGHT
  dimming). Skin layers = surface #1f2024 bands. The budget band's LEDs glow pale rim #c8d7ff (its maker says LED + PD, not the colour).
- HERO = the watch (our own drawing: rounded square case, dark glass, graphite band, sensor dome on the back with 4 LED dots + 2 photodiode
  windows, no logo). Hero in every beat.
- WRIST SECTION (beats 2-3, SIDE view): a horizontal slice; the watch sits on top in profile, dome down. Skin band, two capillaries, one larger
  vessel. 4 thin beams go down, scatter, a share returns up into the photodiodes as a glow. Each beat (0.83 s = 72 BPM) the vessel swells
  1.00 -> 1.15 and the returning glow DIMS from 1.0 to 0.45 (>= 50 %).
- TRACE + METER (beat 3, its own space, right of the section, x 330-500, y 520-640): a small "light back" brightness meter (pu-line bar) that
  drops on each beat, and the trace it writes (PV.draw), one dip per beat; dots stamp on dips "1, 2, 3" (3 beats in 2.5 s), then the trace
  folds up into the watch face as "72" when the camera rises.
- BAND (beat 4): a slimmer budget band (our own pill tracker, graphite, no brand) slides in beside the watch; its underside lights pale; both
  LIGHTS pulse (no trace, meter or number on the band, never two traces side by side: that would read as "same reading"); chip
  "same method: light" between them.
- VERDICT CARD (K12 pu-card, keep frame from ~28 s): title "Pricey watch for heart rate?", no stamp on the card (the series DEPENDS stamp lands on the WATCH itself), rows
  "Heart rate only: skip" / "Want more: buy" (the "same method: light" chip from beat 4 carries the how), source pill inside "Apple, Google, Xiaomi pages" (PP.pin); send pill
  under it. No extra-feature chips (not in our facts).
- Series tag "Nº 5" top-left from frame 0 (POS.install); end card ~1.5 s "Nº 6: is refurbished a worse phone?" (POS.end).

## Frame table (every row names what the HERO does)
| # | time | voice | hero acts | around it | out |
|---|------|-------|-----------|-----------|-----|
| 1 | 0.0-4.2 | S1 | FINISHED at 0.0: the watch is lifted a little off a wrist (forearm a soft graphite shape), tilted 20 deg so its underside FLASHES green onto the skin, the flash already pulsing at 72 BPM. On "flash green" the green PULSES brighter (lime light pool on the skin); on "heartbeat" the watch DIPS onto the wrist in time with a beat; on "Through your skin" it SETTLES flat and the green leaks from its edge. | hook 0.0-2.8; tag; title from 2.8. 0-3 s: watch+wrist, hook, tag = 3. | the watch starts to lift and roll |
| 2 | 4.4-9.8 | S2 | FLIP + DIVE: on "Turn it over" the watch FLIPS (rotateX 180 in 0.6 s, overshoot) to show its dome; on "green lights" the 4 LEDs FIRE (staggered 60 ms, a soft shimmer, no strobe: brightness .8-1.0, slow); on "into your wrist" the camera DIVES (PB.into, 0.8 s) and the watch turns to profile and SETTLES on the wrist section, beams going down. | section builds layer by layer, chip "hundreds a second" by the dome. | camera holds on the section |
| 3 | 10.0-20.6 | S3 | GRASP 1 (10.0-12.4, "Blood soaks up green"): beams reach the vessel and END dark in it. FLOW (12.4-16.2): on "Each beat" the vessel SWELLS and the returning glow DIMS to .45, 0.83 s per beat; the watch BOBS 4 px on each beat; the meter drops with each one. Breath 0.4 s. GRASP 2 (16.6-20.6, "counts the dips"): the trace draws beside the section, dots 1-2-3 stamp on the dips in 2.5 s; the camera RISES 19.0-19.8 (PB.travel) to a top view of the watch face (no flip: the profile watch turns face-up inside the rise), then 19.8-20.4 the trace folds into the face as "72", landing on "seventy-two", and the watch PULSES with it. | section, beats, meter, trace. Brightest spot: beam into the vessel (3a), dimming glow + meter (3b), the trace then "72" (3c). | band enters from the right |
| 4 | 20.8-26.0 | S4 | HAND-OVER: on "pricey watch" the watch STEPS FORWARD (1.06); on "budget band" it STEPS ASIDE (x -60 px, scale .92) and turns to the band as the band slides in; on "same way" both TILT up 25 deg together so their lit undersides show at the edge (0.5 s), both lights pulse (no traces); GRASP 3 (24.6-26.0): "same method: light" chip lands between them. | band, chip, traces. | card rises under both |
| 5 | 26.2-28.6 | S5 | FORMULA: the verdict card rises; rows land on their device (PR.restyle); on "Skip" row 1 checks and the watch gives a small "no" sway while the band BOBS once; on "Then buy" row 2 checks, the watch STEPS FORWARD and the DEPENDS stamp lands ON THE WATCH (over its face, 0.2 s, soft thud; the only verdict label in the reel). | card, stamp on the watch. | send line |
| 6 | S6 (~2.8 s) | S6 | SHORT KEEP: watch (stamped) + band alive (slow sway, both lights pulsing). Send pill "Send this to someone buying a watch for heart rate." lands on the voice. End card 0.3 s after the last spoken word, held 1.9 s (POS.end); the reel ends there (~1.5 s tail is the end card itself, no idle hold). Times re-set from the real voice; S5 is now longer (~5 s), so S5/S6 shift ~+2.5 s and the reel lands ~36 s. | send pill, end card. | loops to frame 0 |

## Pace map (core 5)
| beat | time | GRASP/FLOW | eye takes in | hero | moves / around the hero | voice |
|---|---|---|---|---|---|---|
| 1 | 0.0-1.2 | GRASP | the green flash under a watch + hook | flash pulses | hook lands | talking |
| 1 | 1.2-4.2 | FLOW | "it's reading your heartbeat" | dips, settles | title at 2.8 | talking |
| 2 | 4.4-6.4 | FLOW | flip, lights fire | flips | chip | talking |
| 2 | 6.4-9.8 | FLOW | into the wrist | turns to profile, settles | dive, layers build | talking |
| 3 | 10.0-12.4 | GRASP | blood soaks up green | steady, beams on | beam ends dark | talking |
| 3 | 12.4-16.2 | FLOW | beat = less light back | bobs per beat | swell, dim to .45, meter x4 | talking + breath |
| 3 | 16.6-20.6 | GRASP | dips counted = 72 | rises to top view, pulses on 72 | trace, dots, rise, fold | talking |
| 4 | 20.8-24.6 | FLOW | a band does it too | steps forward, aside, tilts | band slides in | talking |
| 4 | 24.6-26.0 | GRASP | same method | both pulse | chip | talking |
| 5 | 26.2-28.6 | GRASP | skip, for heart rate alone | "no" sway | card, stamp | formula |
| 6 | S6 | short keep | the whole answer | stamped, breathes | send pill, end card | send line, then end card |
HERO ACTS target >= 85 %, no still stretch > 1.5 s before the send line.

## Colour story
Graphite frame; dark watch glass with a rim; the ONLY bright colour is the green light (it IS the subject): flashing at frame 0 (the thing they've
seen), flooding on the flip, dimming on each beat (the answer), returning in beat 4 beside the band's pale light (same method). Cobalt only as the
pool and rims. Brightest spot follows the voice.

## Sound plan (no hit > ~6 dB over the bed; at most 3 element sounds in any second)
Bed -6 dB under the voice. ONE heartbeat layer: a soft low thump (.05) on the 0.83 s grid, locked to the flash in S1 and the vessel swell in S3 (it IS
the subject). A thump that falls within +-0.15 s of the start of "green", "skin", "soaks", "beat", "dips" or "seventy-two" is DROPPED (the
picture still pulses); no thumps at all 16.6-20.6 while the dot ticks run (<= 3 sounds a second). Flip whoosh .08; LED shimmer .04; dive whoosh .07;
dot ticks .07 on the 3 dips (no extra chime); rise whoosh .06 into "72"; band slide .07; tilt pair .06; DEPENDS stamp thud (series) on "Then buy";
send pill tick .06; series end-card signature. Nothing on the last word.

## Kit pieces / Ref patterns
Series: scripts/kit/payorskip.js (POS.install tag, POS.stamp SKIP, POS.mark, POS.end) from episode 1, unchanged.
K12 clean UI (pu-card, pu-line, PU.stack) face, card, meter, chips; K14 PP.pin source pill; K13 PR.restyle rows + PR.mark keep frame; K11 PV.draw
(trace) + PV.drop (chips); PB.into / PB.travel (dive and rise, no cuts); K4 form light; K1 scene light; K0(d) hero-idle + HERO ACTS; PALETTE MATCH.
Ref patterns: Ref 49 in-place fix with the objects acting; 22 Dec verdict card; 21 Dec send line names a person; 20 Dec keep frame.

## Motion proof (core 12) = key moment
Beat 3, 12.4-18.0 s: vessel swells, glow dims to .45, meter drops, trace draws with dots 1-2-3 in sync at 0.83 s. Built first in the reel's own
scene at real finish; judged at full size and in motion (phone size: does "more blood = less light" read with sound off?).

## Checks it must meet
Frame 0 finished (green flash under the watch, hook by 0.5 s, held to 2.8 s); <= 3 things 0-3 s; title from 2.8 s; text >= 36 px at 1080
(18 css); captions one line in the band at 742 css; nothing medical, no accuracy claim; source pill inside the card; LED shimmer checked at 60 fps
for flicker; UI CLEAN, PALETTE MATCH, HERO IDLE, HERO ACTS, SCRIPT CLEAR, LOCAL DRAFT, full-size look, BAR, 60 fps check before the finish render.

## Board critic round 1 (23 Dec, independent critic): STORY 7, CLARITY 6, SOUND 7 = 20/30 (proj. 34/50) -> REVISE. What v2 did:
(1) hook = the green flash everyone has seen, text and voice one idea ("Why does your watch flash green?"); (2) verdict now only what the facts
hold: SKIP for heart rate alone, card rows = same method on both, no "not the light" claim; (3) band light pale (maker says LED + PD, no colour),
"this" replaced by "a pricey watch just for heart rate"; (4) GPS/apps/calls chips dropped; (5) side view, its own trace + meter, dim to .45,
true 72 BPM (0.83 s, 3 dips in 2.5 s); (6) fit beat cut, tip moved to the caption; (7) one heartbeat layer at 0.83 s, no fold chime.
Nice-to-haves: shimmer slow and soft (60 fps check); send line names a person.

## Board critic round 2 (23 Dec, independent critic, v2 scored fresh): STORY 8, CLARITY 7, SOUND 7 = 22/30 (proj. 38/50) -> REVISE. What v3 did:
(1) no traces on the band, no side-by-side traces: only both lights pulse + "same method: light" chip (no "same reading" claim); (2) rise
19.0-19.8, then "72" folds in 19.8-20.4 with no flip; the pair flip at 23.5 is a tilt (the watch flips once, at 4.4 s); (3) thumps dropped near
key-word starts and none 16.6-20.6 under the dot ticks; (4) voice line 1 = the hook text word for word. Nice-to-haves done: send line "someone
buying a watch just for heart rate"; empty price tag dropped.

## Board critic round 3 (23 Dec, independent critic, v3 scored fresh): STORY 8, CLARITY 8, SOUND 7 = 23/30 (proj. 39/50) -> BUILD (same scale
as the AirPods board, 23/30 = BUILD). Must-fixes applied in this file: end card after the last word (85 words, ~35.5 s, real timing at the voice
check); caption fit tip credits Google only for "a finger's width". Nice-to-haves applied: title "How your watch reads heart rate"; keep frame
without the extra mark or the ticking 72. Projection sits 1 under 40: the motion proof (beat 3) must earn LOOK/MOTION 8+ at full size, or the
board goes back, before the rest is built.
STATE 23 Dec ~11:30 IST: board done, animation HELD until episode 1 (fast charging) passes review and scripts/kit/payorskip.js is on main.

## Series review (Tech rethink thread, 23 Dec ~10:44 IST): BUILD (~39-40), same condition (beat 3 motion proof LOOK/MOTION 8+ at full size first).
Applied: send line "Send this to someone buying a watch for heart rate." Rules for the build: if the voice check runs past ~35 s, cut "Through
your skin." from S1 (the dive shows it) rather than speeding up; S4 keeps "the same way", never "just as well".

## Plain-words pass (23 Dec ~12:50 IST, rethink thread rule): script v4 above. Verdict now gives both halves (Skip if only heart rate / Buy if
you'll use the other features) with the series DEPENDS stamp; "Through your skin." cut (the dive shows it); "sensor" -> "a light sensor".

## Series rules (rethink thread, 23 Dec ~14:45 IST): (1) BUY/SKIP/DEPENDS once, at the verdict, stamped ON the product: the DEPENDS stamp now lands
on the watch, the card keeps its two rows with no stamp; no labels mid-story (none were). (2) New things after the halfway point: passes (rise to
72, band, shared light, verdict). Keep frame trimmed: send line, then the end card, no idle hold.

## Series update (rethink thread, 23 Dec ~15:15 IST): Nº 1 (charging) failed review at 35/50 (viewers leave once it turns into shopping); order will
change, so the episode tag "Nº n" and the NEXT card text are VARIABLES (POS.install({ n, next })), set when the order is reassigned. Script v5:
buying advice is ONE short line at the end (S5 "Heart rate only? Skip the pricey watch. Want more? Buy it."); beat 4 is only the shared-light
reveal (band slides in, both tilt, both lights pulse, "same method: light" chip; no price talk, no feature list), ~2.5 s, then straight to the
verdict. Card rows stay short: "Heart rate only: skip" / "Want more: buy". Reel ~33 s.
