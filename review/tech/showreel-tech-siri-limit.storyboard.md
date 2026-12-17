# Storyboard v1: showreel-tech-siri-limit (Tech, LAYERS format L4; post Fri 18 Dec 2026)

IDEA: Siri on your Mac "stops" mid-answer this week. It isn't broken: since the 27.3 release, big asks that go to Apple's servers draw on a daily allowance per device; it pauses when used up, small asks still run on the chip, it refills around midnight, and every device has its own.
TOPIC TEST: news people meet this week (AI story: rules-tech TOPIC MIX, last 2 tech reels were not AI); one real product people own (a MacBook, iPhone as second device); helps a usage/buying decision (spread big asks across devices, or whether an iCloud+ plan is worth it). Global, no region.
FACTS (primary): Apple Support 127901 "Learn about iCloud+ with Apple Intelligence and Siri AI", published 14 Dec 2026, read 17 Dec 2026:
- "Some Apple Intelligence and Siri AI features rely on powerful server-side models and have daily usage limits."
- "Each device has its own daily usage limit per feature category."
- "If you reach your limit, advanced requests are paused until your limit resets or you upgrade to an eligible iCloud+ plan." Simple requests like setting a timer still work.
- "Your limit resets around midnight in your current time zone" (exceptions: travel, Family Sharing, signed-out devices).
- iCloud+ table: 2 TB "Up to 5X Standard Device Limit" (200 GB 2X, 6 TB 10X, 12 TB 20X).
- Categories include third-party apps using Apple Foundation Models in Private Cloud Compute (the server side = Private Cloud Compute).
NOT on screen: the leaked token counts (20 Siri / 10 image etc.: not from Apple). No exact Apple UI copy, no Apple logo, no Siri orb art: our own drawn MacBook, our own grey panel. "Siri", "Mac", "iPhone", "iCloud+" as text only.
PROTAGONIST: "your ask", one light capsule (rounded 120x34 css, warm-white #f1ece4, mono text "plan Saturday") that leaves the answer panel and travels: Mac screen -> chip -> fibre up -> server -> gauge -> waits -> back down at midnight.

## World (540 x 960 css, one continuous camera, one tall column)
- Ground: graphite (look per board option), soft key from top, grain. Everything stacked on one vertical spine: Mac (y 560-900) -> its chip (inside, y 700) -> a fibre line up (x 270) -> server rack "Private Cloud Compute" (y -600 to -200, above the Mac) -> the allowance gauges on the rack's face.
- L0 MAC: our drawn MacBook, 3/4 front, lid 400 css wide; on screen a dark Siri-style panel (our own: rounded 340x200, grey text rows typing an answer).
- L1 CHIP: the lid lowers transparent, camera dives through the keyboard deck to a silicon die (220 css square, cores grid, a "on-device" block).
- L2 FIBRE: one thin glass line from the chip straight up; light pulses climb it (camera rides up with the ask).
- L3 SERVER: one rack, 6 units, front panels, small status LEDs; on its face one gauge per device: "Mac" and "iPhone" (vertical, 40x260 css, cells of light), label 22 css.

## Frame table (voice ~2.3 w/s, 54 words, ~23.5 s; voice.at planned 0.2 / 4.2 / 8.6 / 12.9 / 17.6; re-timed on the real voice)
| # | time | voice | on screen | transition out |
|---|------|-------|-----------|----------------|
| 1 | 0.0-4.0 | "You asked Siri on your Mac, and it paused till midnight." | FINISHED at 0.0: the Mac panel mid-answer, rows typing; at 0.35 s typing stops on a half word, a grey pill slides up inside the panel "Paused until your limit resets" (our wording), the half row blinks once; hook top-left by 0.3 s: "You asked. Siri paused." (giant word "paused." 130 px+) | the ask capsule lifts off the panel (2.4 s), drops into the screen's lower edge; the camera dives with it through the deck (0.9 s, log, blur) |
| 2 | 4.0-8.4 | "It's not broken. Big asks leave your Mac for Apple's servers." | L1 chip: a small "set timer" capsule goes into the on-device block and comes back with a tick (small ask stays); "your ask" doesn't fit the block (bumps, overshoot) and turns up into the fibre; label "Private Cloud Compute" appears as the rack slides down into the top of frame | the camera rides up the fibre with the ask (track, 1.2 s), Mac shrinks below |
| 3 | 8.4-12.7 | "Since this week's update, each device gets a daily allowance there." | L3 server: the "27.3" release tag (K2) flies from the top edge onto the rack face and unfolds into two gauges, "Mac" and "iPhone", both full; Mac gauge cells drain one per earlier ask (a fast run of 5 cells, sound ticks) | camera pushes onto the Mac gauge (0.6 s) |
| 4 | 12.7-17.4 | "Use it up, and big asks wait. A timer still works, right on the chip." | Mac gauge last cell goes out; a soft gate (two bars) closes on the fibre top; "your ask" waits on the gate, bobbing; down below (picture-in-frame inset) the timer capsule ticks in the chip again | the rack's clock LED rolls 23:59 -> 00:00 (row flip) |
| 5 | 17.4-23.5 | "It refills around midnight. And your iPhone has its own." | 00:00: the Mac gauge refills bottom-up in a bright run (payoff moves most), gate opens, the ask drops down the fibre, camera pulls all the way back out to the Mac: the answer finishes typing, "Done"; iPhone gauge glows beside, small quiet line "iCloud+ 2 TB: up to 5x" | loop: panel resets toward frame 1 |

Hook: "You asked. Siri paused." (second person, the action you did, the wrong result; 4 words; no jargon before 3 s: "Private Cloud Compute" arrives at ~6.5 s).
Roles: last 3 tech reels and their side jobs: azure-outage (departure board tiles = victims; rack drives = the cause), usb-cable (pins/conductors = structure), tap-pay (card/terminal = second party). Here: timer capsule = the small ask that still works (contrast), iPhone gauge = a second device with its OWN allowance (the send-worthy fact), clock LED = the reset, gate = the pause. No decorative tiles.
Code acts: no code; the one "setting" token is the "27.3" release tag, which flies onto the rack and unfolds into the gauges (K2 PT.act).
Kit pieces: K1 scene light: the ask capsule is the light source; it lights the chip die, the fibre and the rack faces as it passes; one brightest spot = what the voice names. K2 code that acts: the 27.3 tag acting on the rack. K3 colour: PC.use set per look option (none within 30 deg of azure-outage #4682cc/#151a36), edge polish on the Mac lid and rack.
Direction:
1. movement: typing stops hard, pill eases up with a 6 % overshoot; light: the half word; camera: still with 1 %/s push; sound: a soft dead click on the stop.
2. movement: capsule bump with squash and recoil; light: the on-device block, then the fibre entrance; camera: dive then still; sound: tick on the timer, low thud on the bump.
3. movement: tag flies on an arc and unfolds (anticipation pull-back 4 %); light: the Mac gauge; camera: track up, settle; sound: 5 quick ticks as cells drain.
4. movement: last cell fades out over .25 s, gate bars slide shut with follow-through; light: the waiting capsule; camera: still; sound: gate clunk, minor pad.
5. movement: refill run bottom-up, gate springs open, capsule falls with gravity ease; light: the refilling gauge, then the finished answer; camera: long pull-back 1.4 s; sound: bright rising run, major resolve, "Done" chime.
Colour story: frame family graphite (option-dependent), content warm-white capsules + cool steel rack, problem accent amber (paused pill, empty cell, gate), fix accent mint (refill, Done) from 17.4 s only.
Motion and sound: one event every ~0.5 s (L3 E1): typing, pill, capsule bump, timer tick, fibre pulses, tag unfold, cell drain, gate, clock flip, refill. Bed -6 dB under voice; no ticks under the numbers/midnight words.
Checks: frame 0 finished mid-fault, hook by 0.3 s, text 36 px+ at 1080 as drawn, caption band clear, SPREAD, no dark outlines, real MacBook proportions (lid 0.69 ratio), no Apple logo, flicker on the dive and the track up (0.9 s+, blur).
Caption first line: "Siri paused till midnight? iOS 27.3 added a daily AI limit per device." Comment question: "Has Siri paused on you yet? Yes or no."

## Projection (critic, board v1, 17 Dec ~21:15 IST)
STORY 6, LOOK 7, MOTION 7, SOUND 7, CLARITY 6 = 33/50. REVISE. Overclaims: "this week's update" / 27.3 as the cause (page: limits "starting with the 2027 software releases"; 27.3 = more access with iCloud+), "right on the chip" (no primary line), iOS in a Mac caption, "till midnight" without "around". 58 words. Inset in frame 4 breaks one camera; drain ticks under key words; frames 3 and 5 crowded; capsule text under 36 px; Mac one angle, no parallax.
CHANGES 1-12 (critic): line 3 "Now each device...", K2 token = "daily · per device" tag, 27.3 only on the iCloud+ line; line 4 without "on the chip"; caption without iOS/27.3; 50-53 words; frame 0 pill already half up; tilt instead of inset; "iPhone has its own" on the rack, pull-back under silence, iCloud+ line on the end card only; ticks between words / on "use it up"; frame 3 max 3 pieces; capsule text 18 css+; 20-30 deg Mac turn + parallax plan. With all 12: 40 (42 with a source for on-device).

## Board v1.1 (builder, all 12 changes applied)
Script, 50 words (~22 s at 2.3 w/s): (1) "You asked Siri on your Mac, and it just paused." (2) "It's not broken. Big asks leave your Mac for Apple's servers." (3) "Now each device gets a daily allowance there." (4) "Use it up, and big asks wait. A timer still works." (5) "It refills around midnight. And your iPhone has its own."
- Frame 0: typing already stopped on a half word, the amber pill already half up (lands at 0.25 s); hook "You asked. Siri paused." on screen at 0.0.
- Frame 2: the timer capsule goes into the Mac and comes back ticked: no "on-device" label, no chip claim in words (the die is picture only, unlabelled).
- Frame 3 (max 3 pieces): rack + "daily · per device" tag (K2 token, flies and unfolds into the two gauges) + gauges. No clock yet.
- Frame 4: gate closes; camera TILTS down the fibre to the Mac where the timer ticks, and back up (one camera, no inset); clock LED appears on the rack only here, 23:59.
- Frame 5: clock flips 00:00, Mac gauge refills, gate opens; "And your iPhone has its own" spoken with the camera still on the rack, iPhone gauge glows on "own"; then the 1.4 s pull-back to the Mac (answer finishes, Done) under no voice. End card quiet line: "27.3: iCloud+ 2 TB gives up to 5x".
- Sound: 5 drain ticks moved onto "Use it up" (frame 4 start) and gaps; none under "daily allowance".
- Capsule 150x44 css, text 20 css (40 px at 1080).
- Mac turns 25 deg (3/4 -> front) during the dive; parallax: ground grain 0.3x, fibre/rack 1x, foreground dust motes and a soft lens bloom 1.4x.
Caption first line: "Siri paused on your Mac? Big AI asks now have a daily limit per device." Comment question: "Has Siri paused on you yet? Yes or no."
PROJECTED with changes: 40/50 (critic). GO (board lessons: built scenes land 6-8 under the board; samples first, client judges look).
