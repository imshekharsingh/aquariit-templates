# showreel-tech-airplane-lock (tech; nightly Tech build 18 Dec 2026, thread "Tech reel nightly build"; posts Sat 19 Dec 14:00 IST after the client's Good)

The reel card (studio-handover skill):
IDEA: On a locked Pixel anyone can still tap Airplane mode, so a stolen phone goes quiet and your remote lock can't reach it; Google's December update adds one switch (Lock Quick Settings connectivity) that makes Wi-Fi, Bluetooth, mobile data and Airplane mode ask you to unlock first. Hero: the phone's Quick Settings tiles.
CLIENT'S WORDS: standing direction only (house look, tech news topics, no hands, liveliness, VFX hero draw).
STEP: scene built in the house look tech-light-studio; voice check running.
NEXT: voice timing -> local draft -> Draft -> critic grade -> app -> client Good / Not yet.
TRIED AND REJECTED: board v1 (critic 19 of 30: hook had no action, the 0.5 s still read as a setting, 55 words too fast, end frame crowded).

## SCOUT
FACTS: Google's December 2026 Pixel update changelog (Pixel Community thread 479958812; support.google.com is blocked from the build container, so read through 9to5Google's copy, 2 Dec 2026): "Require unlock to change Wi-Fi, Bluetooth, Airplane mode, or mobile data tiles"; setting Settings > Display & touch > Lock screen > "Lock Quick Settings connectivity" (9to5Google and Gadget Hacks agree). Google blog (Android theft protection): a thief may keep a stolen phone disconnected; Remote Lock and Find My Device are how owners act.
DO NOT SAY: that the phone can't be found (Find Hub can locate some offline Pixels); any theft numbers; that it is on by default; Google or Pixel logos.
SCOUT: DONE 18 Dec

## SCRIPT
SCRIPT: Your Pixel's locked, but a thief can still tap Airplane mode. / Cut off like that, it goes quiet. Your remote lock can't reach it. / December's Pixel update adds one switch. / Now Wi-Fi, Bluetooth, mobile data and Airplane mode ask you to unlock first. / It's in your lock screen settings. Turn it on tonight, before you need it.
SCRIPT: TIMED 18 Dec 2026 57 words, 23.0 s, 2.5 w/s (real voice, voice-only run 50330676651; Voice check 50326017530 on the first script, lines alone 3.92 / 3.62 / 2.96 / 5.30 / 3.22 s; local draft PACE then asked for longer short lines), speed 0.9, voice.at 0.2 / 4.75 / 7.0 / 9.3 / 12.9 / 18.9 / 21.3, dur 25 s.

## CLIENT
CURRENT DRAFT: none yet

## GATE (design/mandatory.md; builder, 18 Dec 2026)
1. Topic: PASS: this month's tech news (Google's December 2026 Pixel update, covered again 18 Dec), one real product people own (a Pixel), a theft risk felt in 1 s (Airplane mode turned on from a locked phone); not done before on any channel
2. Frame 0: PASS: SUBJECT FILL: 70% at frame 0; HOOK: clear of the subject; the locked phone with the shade half down and a stranger's press ring on Airplane, hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none; TEXT CLEAR ok (local preflight)
5. Motion: PASS: AUTO STATIC STRETCH: none (least change 0.4 at 20.5 s, median 2.7); one camera: phone -> link -> owner card -> phone
6. Subtitles: PASS: AUTO SUBTITLES: at least 52 px, at most 6 words a line; kit word captions, key words in the two accents
7. Voice: PASS: AUTO PREFLIGHT voice: 7 timed sentences, 57 words, voice ends about 23.7 s (reel 25 s, must end by 24.4 s), 2.9 words/s while speaking, 2.4 overall: fits (Voice check 50326017530, speed 0.9); real voice 23.2 s
8. Sound: PASS: one cue per event (hit, flip tick, bars swish, whooshes, lift pop, bump thuds, settings swish, draw shimmer, toggle click, lock ticks, denied hit, land resolve, end pop); at most 3 a second; bed ducked under the voice; loudness read on the draft
9. Payoff: PASS: the 4 tiles lock, Airplane now asks to unlock, the link stays green and "Lock phone" lands: "Lock sent"
10. Facts: PASS: Google's changelog line (via 9to5Google), setting path (9to5Google, Gadget Hacks), Google blog on theft protection; nothing beyond them
11. Post data: PASS: captions.json showreel-tech-airplane-lock, channel tech, postOn 2026-12-19 14:00, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 59% (median step 0.6, 0 declared transitions; tech calm line 55%+)
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound: PASS: AUTO ELEMENT SOUND: 94 of 97 animated elements have a cue (97%): ok

References used (design/references.md): none
PREMIUM: animation 7/10 (t 12.4 s the orb carries the locks from the toggle to the tiles), cleanliness 7/10 (t 11.3 s the drawn settings row on the dark page), premium 7/10 (t 0.3 s the Airplane tile flips on a locked phone) (builder, local stills; the critic grades the draft)

## LOCKED
- facts only inside Google's line; no "can't be found", no logos, our own UI.
- house look tech-light-studio on the deep ground (client Good 18 Dec on siri-limit draft 4).
- one tall world, one camera; frame 0 finished mid-fault; hook by 0.3 s.
- text measured as drawn stays 36 px+ at 1080.

## LAB lines (2026-12-18, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 152 px at 1080 wide, 1.9x the median word (64 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.5 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.24
- LAB ticks: 0.12 high-band ticks a second against 2.89 picture actions a second; 7 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +47 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +10.7 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -17 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 235 deg, saturation 38 %))
- OWNERCHECK N7 PASS: median move 0.37 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 WARN: hit offset +47 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice); hits +10.7 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 7 % of picture actions have a hit within 80 ms (rule 20 % or more); 0.12 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: FAIL 3ef9d2cb PREFLIGHT OQA-HARMONY - (H1 98 %, H2 p99 0.16 / 2.1 %, H3 1.5 %, H4 0.65, H5 0.028, H6 0.03; H7 WARN 0.015 at 275 deg / 0.026 at 276 deg (C 0.010+ each, 120+ deg apart; report only); 50 samples: H2 chroma over the cap: p99 0.160 (at most 0.15), (+8 more)
PREFLIGHT-ALL: FAIL OQA-HARMONY - (H1 98 %, H2 p99 0.16 / 2.1 %, H3 1.5 %, H4 0.65, H5 0.028, H6 0.03; H7 WARN 0.015 at 275 deg / 0.026 at 276 deg (C 0.010+ each, 120+ deg apart; report only); 50 samples: H2 chroma over the cap: p99 0.160 (at most 0.15), (+8 more)
