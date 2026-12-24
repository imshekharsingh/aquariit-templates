# showreel-112-photogap (main web reel Nº 94, post Tue 5 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the thin strip under a photo is room for the tails of letters, because an image stands on a text line. Fix: display: block.
  Topic: the study's Tue 5 Jan entry (back swipe) is a new-look trial. This is a finish fault nearly every builder has met, with a reason few know and a one-line fix.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/112-photogap.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: none.

## LOCKED
- the November look; the red strip and the letters on the same line; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN img: inline by default and has no baseline, so its bottom edge sits on the text baseline (vertical-align: baseline). Measured in Chromium 24 Dec at 16 px text: 4 px under the image in Inter, Arial, serif and Bricolage; 0 with display: block. The strip in the reel is drawn larger than life; the readout gives the real 4 px.
DO NOT SAY: that it is always 4 px (it grows with the text size; the caption says "at normal text size").
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 57 words, 21.17 s, 2.69 w/s (voice pack 236ba60e144f, af_heart .86)
SCRIPT: Why is there a gap underneath your photo? The browser treats a photo like a letter, and stands it on the text line. / The space below is for the tails of g and y. / Here's the fix: make the photo a block. / Now there's no text line, and the gap closes. / Works on pictures, videos and icons.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a red strip breathes under a photo
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the letters, the tails, the leaving line and the closing card act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the card closes
10. Facts: PASS: MDN img and vertical-align, measured in Chromium
11. Post data: PASS: captions.json showreel-112-photogap, channel web, postOn 2027-01-05 14:00, hidden true until the finish render; series Nº 94
12. Review file: PASS: this file
13. After the render: pending
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)
PREFLIGHT-ALL: FAIL RENDER-SIZE-BULK 7.0s solid near-white cores over 120 px (Output QA fails at 150) for 0.5 s+ at render size: 4.5-12.5 s (largest 674 px at 7.0 s); fix: darken pale cards, knobs and discs (x0.85) or shrink them (+3 more)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 256 px at 1080 wide, 2.9x the median word (50 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.37
- LAB ticks: 0.09 high-band ticks a second against 1.65 picture actions a second; 20 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +12 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit +11.5 dB over the median level - OVER the rule (at most about 6 dB)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -37 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 330 deg, saturation 9 %))
- OWNERCHECK N7 PASS: median move 0.33 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hits +11.5 dB over the bed (rule at most 6.5) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.09 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: FAIL 1a6b62bb PREFLIGHT RENDER-SIZE-BULK 7.0s solid near-white cores over 120 px (Output QA fails at 150) for 0.5 s+ at render size: 4.5-12.5 s (largest 674 px at 7.0 s); fix: darken pale cards, knobs and discs (x0.85) or shrink them (+3 more)
UI CLEAN: FAIL 
SCRIPT CLEAR: PASS (showreel-112-photogap; 2026-12-24T06:22Z)
HERO IDLE: PASS (showreel-112-photogap; 2026-12-24T06:22Z)
HERO ACTS: PASS (showreel-112-photogap; 2026-12-24T06:22Z)
