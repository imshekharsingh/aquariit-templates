# showreel-160-pizzapile (main web reel no number, post Tue 12 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a Pay button that shows nothing gets tapped again, and every tap is an order: one pizza becomes five boxes and $60. Switched off after the first tap it says Paying, and one box comes.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/160-pizzapile.html; phone, table, each box and the opening lid are pictures from scripts/blender/pizzapile.py; the app is drawn by the scene.
TRIED AND REJECTED: a doorbell panel with one long name (the popcorn fault again, few people have met it); boxes low and cut off at the right (five couldn't be counted).

## LOCKED
- the pile grows with each tap and all five boxes stay countable; the total stays clear of the pile; the open box and the pile run close to the edge on purpose (qa.edges_ok); recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (30 Dec): MDN disabled: a disabled button can't be clicked; the submit event still sends the form when the handler switches the button off. Stripe idempotent requests: the same key makes a repeated request safe.
DO NOT SAY: that a page alone can stop every double order (the server has to ignore a second copy too, the caption says so).
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 30 Dec 44 words, 16.9 s, 2.60 w/s (af_heart .87)
SCRIPT: Why did one pizza turn into five? You tap Pay, nothing happens, so you tap again. But every one of those taps was an order. Here's the fix: switch the button off after the first tap. Now it says paying, and one pizza comes.

## GATE (18 items)
1. Topic: PASS: almost everybody has tapped a dead button twice; not told before (checked against the posted films and the playbook, 30 Dec)
2. Frame 0: PASS: a tap on Pay, a pizza box in the picture
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: five boxes land, the retelling with the count to $60, the button switches off, one box lands and opens
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: switch the button off after the first tap
10. Facts: PASS: MDN disabled; Stripe idempotent requests
11. Post data: PASS: captions.json showreel-160-pizzapile, channel web, postOn 2027-01-12 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: run 52718592248: 44 of 44 words heard, -14.0 LUFS, true peak -2.9; pictures and words looked through (every-second sheet, four full frames, every frame against a clean copy; coordinator 30 Dec 15:25 IST)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same table from 0 to the end; the boxes slide away before the retelling and before the fix
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 30 Dec): 18 stills across the reel opened

## LAB lines (2026-12-30, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 90 px at 1080 wide, 1.6x the median word (59 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.37
- LAB ticks: 0.43 high-band ticks a second against 1.55 picture actions a second; 56 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +28 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.8 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +4.0 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -35 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 216 deg, saturation 17 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +28 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 56 % of actions have a hit, 0.43 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 4358536c voice d5ae43157900 (showreel-160-pizzapile; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-30T05:57Z, 108 s)
UI CLEAN: FAIL HEAVY 3 of 4 hero UI texts at 700+; COVERED 4 text(s) of #dev ("Pizza tonight", "1 Margherita$12") sit under another card at rest; WEIGHTS 600/700/900 in the hero UI; COVERED 11 text(s) of #dev ("You ordered", "1 Margherita$12") sit under another card at rest
SCRIPT CLEAR: FAIL REPEAT
HERO IDLE: PASS (showreel-160-pizzapile; 2026-12-30T05:56Z)
HERO ACTS: PASS (showreel-160-pizzapile; 2026-12-30T05:56Z)
