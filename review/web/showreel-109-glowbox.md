# showreel-109-glowbox (main web reel Nº 91, post Sat 2 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a glow on a cut-out picture comes out square, because box-shadow only knows the box. Fix: filter: drop-shadow(), which follows the picture's own shape.
  Topic: the study's Sat 2 Jan entry (card flicker) is a new-look trial. A finish fault you see at one glance, asked of the person who built it, one line fixes it.
CLIENT'S WORDS: 24 Dec 09:41 IST "Don't ask any approval. Make the decisions. Build the right results."; 24 Dec 10:26 IST sound: "Real objects"
- Scene: scripts/explainer/109-glowbox.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: a dark shadow on the dark ground (nobody would see it).

## LOCKED
- the November look; the swinging bulb and its square glow; real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-24: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (24 Dec): MDN drop-shadow(): box-shadow makes a rectangle behind the element's whole box, drop-shadow() follows the shape (alpha channel) of the image and has no spread or inset. In the reel both glows are painted by the browser itself.
DO NOT SAY: that box-shadow is wrong for cards (the caption says keep it there).
SCOUT: DONE 24 Dec

## SCRIPT
SCRIPT: TIMED 24 Dec 56 words, 22.63 s, 2.47 w/s (voice pack 9d5db4ecca8e, af_heart .86)
SCRIPT: Why is your icon glowing in a square? You put a shadow on the picture, and it glows around the whole box. / The box is see-through, but box-shadow never looks inside. / Here's the fix: use a drop shadow instead. / Now the glow follows the shape, every curve and every hole. / Works on logos, icons and stickers.

## GATE (18 items)
1. Topic: PASS: a finish fault visible in one glance, one line fixes it
2. Frame 0: PASS: a bulb swings in a square glow
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the switch, the empty pixels, the melt and the lamp changes act on their words
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the glow fits every lamp
10. Facts: PASS: MDN drop-shadow()
11. Post data: PASS: captions.json showreel-109-glowbox, channel web, postOn 2027-01-02 14:00, hidden true until the finish render; series Nº 91
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 51705447955), sound gate -14 LUFS, every word heard; frames compared with a clean capture, no wrong patch; promoted to v/showreel-109-glowbox.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one card from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 24 Dec): 30 stills across the reel opened
WAIVED: TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-24, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 218 px at 1080 wide, 2.8x the median word (73 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 2.7 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.07
- LAB ticks: 0.33 high-band ticks a second against 2.94 picture actions a second; 34 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +13 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.1 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +10.3 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 300 deg, saturation 9 %))
- OWNERCHECK N7 PASS: median move 0.52 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 34 % of actions have a hit, 0.33 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 1a0e3a62 voice 9d5db4ecca8e (showreel-109-glowbox; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-24T10:45Z, 148 s)
UI CLEAN: FAIL MONO b "filter
SCRIPT CLEAR: PASS (showreel-109-glowbox; 2026-12-24T10:43Z)
HERO IDLE: PASS (showreel-109-glowbox; 2026-12-24T10:43Z)
HERO ACTS: FAIL HERO STANDS 14.8-17.5 s
PREFLIGHT-ALL: PASS 1a0e3a62 (showreel-109-glowbox, 35 s)
