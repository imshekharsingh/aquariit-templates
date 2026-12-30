# showreel-142-whichcancel (main web reel no number, post Mon 11 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the button Cancel under the question 'Cancel this booking?' only closes the question; every press leaves you with more hotel, until the buttons say what they do
CLIENT'S WORDS: 28 Dec 20:27 IST "Approval will be provided, let's work on real things those make a difference."
- Scene: scripts/explainer/142-whichcancel.html, one real object, modelled and lit in 3D (scripts/blender/webobjects.py), standing behind a phone whose page is live; it rises and drops. Built by /mnt/project-files/web-send/build (gen.py).
TRIED AND REJECTED: explaining the joke ('That only closed the question': two readers left there); one press only; an ending without the money back; 14 s and 11.5 s versions

## LOCKED
- the camera never moves; real recorded sounds, no music
- the three presses with the hotel growing each time, the sign pushing the title out, 'With breakfast included.', the whole tower going dark and dropping

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-29: studio decides (design/posting-plan.md 1; coordinator passed the rough film 29 Dec 17:07 IST); the client approves the finished reel in the app

## SCOUT
SCOUT (29 Dec): Microsoft, Windows UX guide, Confirmations: 'Never use OK and Cancel for confirmations', its own bad example is a reservation. Nielsen Norman Group, Confirmation Dialogs: response options that say what will happen. Both opened 29 Dec.
DO NOT SAY: that all apps do this, or name a real booking app; Hotel Marina is invented.
SCOUT: DONE 29 Dec

## SCRIPT
SCRIPT: TIMED 29 Dec 30 words, 15.18 s, 1.98 w/s (local voice, same model and settings as the cloud)
SCRIPT: Cancel this hotel. Which button? You still have a hotel. With breakfast included. Cancel it. Please, just cancel it! Every button should say what it does. And finally, it's gone.

CALM: the plan in the config is measured with the real cloud voice (pack 708ae5bf98bd): PASS. The checker's own estimate assumes a faster voice and gives shorter rests.

## GATE (18 items)
1. Topic: PASS: everybody has stood in front of Cancel and OK and not known which one cancels
2. Frame 0: PASS: a phone asks 'Cancel this booking?' with Cancel and OK, a finger can't decide, a small lit hotel stands behind it; title 'Cancel this hotel. Which button?'
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the finger presses Cancel three times and the hotel grows each time; the buttons get names; one press and the tower goes dark and drops behind the phone
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart 0.9
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: Every button should say what it does. And finally, it's gone.
10. Facts: PASS: Microsoft Windows UX guide (Confirmations); NN/g Confirmation Dialogs
11. Post data: PASS: captions.json showreel-142-whichcancel, channel web, postOn 2027-01-11 14:00, hidden true until the finish render; series no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52524475300), 16.5 s, sound gate -14.0 LUFS, true peak -3.0 dBTP; pictures looked at by its builder and the coordinator, nobody has listened to it; promoted to v/showreel-142-whichcancel.mp4 (run 52528940179), cover (run 52529200258)
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same object from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (setup)

STILLS CHECK: APPROVED (builder, 29 Dec): 24 stills across the reel opened

## LAB lines (2026-12-29, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 236 px at 1080 wide, 4.2x the median word (53 px) - inside the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.9 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.32
- LAB ticks: 0.24 high-band ticks a second against 1.09 picture actions a second; 46 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +9 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -5.6 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +0.2 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 224 deg, saturation 56 %))
- OWNERCHECK N7 PASS: median move 0.40 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +9 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 46 % of actions have a hit, 0.24 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 3c7a0c85 voice 708ae5bf98bd (showreel-142-whichcancel; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-29T12:21Z, 112 s)
UI CLEAN: FAIL SIZES 6 text sizes in the hero UI (36/37/42/48/50/52 px); EDGES #dev pieces start 30 / 56 / 91 / 622 px in; GAPS #dev gaps 125 / 0 / 0 / 0 px@1080; EDGES #dev pieces start 56 / 91 / 622 px in
SCRIPT CLEAR: PASS (showreel-142-whichcancel; 2026-12-29T12:20Z)
HERO IDLE: PASS (showreel-142-whichcancel; 2026-12-29T12:20Z)
HERO ACTS: FAIL HERO ACTS 74 %
