# showreel-125-darkhalf (main web reel Nº 88, post Wed 30 Dec 14:00 IST)

## REEL CARD (studio-handover)
IDEA: the page is painted dark, but the date, the list, the tick box and the scroll bar are drawn by the browser, which thinks the page is light; color-scheme: dark tells it.
  Takes the day of showreel-92-kbcover once the client approves it; coordinator, 27 Dec, after the saves reading.
CLIENT'S WORDS: 27 Dec 10:47 IST "Based on the audits, are we reworking our reels by any chance?"
- Scene: scripts/explainer/125-darkhalf.html, house look web-nov-classic, amber accent.
TRIED AND REJECTED: none. Kept away from Nº 19 and Nº 44 (the flash while a page loads): no phone, no loading, a standing page.

## LOCKED
- the November look; opens on the fixed page for 0.4 s, rewinds, all four parts white by 1 s (coordinator, 27 Dec), then the white parts (test result-first, second reel); real recorded sounds, no music

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (27 Dec): Chromium 159, a page with a dark background: date field, text field, select, checkbox, button, textarea and scroll bar are all white; with :root { color-scheme: dark } all of them are dark. MDN browser-compat-data 8.1.14: Chrome 81, Edge 81, Firefox 96, Safari 13.
DO NOT SAY: that it recolours parts you styled yourself.
SCOUT: DONE 27 Dec

## SCRIPT
SCRIPT: TIMED 27 Dec 54 words, 20.73 s, 2.60 w/s (voice pack b9ecda3c6e39, af_heart .86)
SCRIPT: Why is half of your dark page; still white? You painted the background. But the date, the list and the tick box are drawn by the browser, and it thinks your page is light. Here's the fix: color scheme, dark. Now the browser draws them dark too. Works on fields, lists and scroll bars.

## GATE (18 items)
1. Topic: PASS: a fix every dark page needs; forms are saved 12 and dark mode is asked for often
2. Frame 0: PASS: a dark booking page; its parts turn white one by one, all by 1 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: a rewind, white parts one by one, each marked as it is named, then wiped dark
6. Subtitles: PASS: scene captions word by word from line 2, 34 px
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .86
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: tell the browser it is dark
10. Facts: PASS: MDN color-scheme; both states seen in Chromium 159, 27 Dec
11. Post data: PASS: captions.json showreel-125-darkhalf, channel web, postOn 2026-12-30 14:00, hidden true until the finish render; series Nº 88
12. Review file: PASS: this file
13. After the render: PASS: rendered with the new opening as a preview (run 52085089433), sound gate -14 LUFS, every word heard; every frame compared with a clean capture, no wrong patch; promoted to v/showreel-125-darkhalf.mp4
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: the same cabin page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 27 Dec): 24 stills across the reel opened
WAIVED: BULK RENDER-SIZE-BULK TEXT-SIZE RENDER-SIZE-SPREAD SPREAD DEMO LOOK (BULK for this reel only: coordinator's decision of 27 Dec, not the client's approval: the white fields are the fault the reel is about; client 27 Dec leaves look choices to the studio. Others: owner chat 23 Dec, client 09:00 IST: November look, design/nov-look.md)

## LAB lines (2026-12-28, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 90 px at 1080 wide, 1.7x the median word (43 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 3.2 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.47
- LAB ticks: 0.48 high-band ticks a second against 2.61 picture actions a second; 28 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +11 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -17.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +11.0 dB, mostly the voice)
- LAB effects against voice: -9.1 dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 218 deg, saturation 28 %))
- OWNERCHECK N7 PASS: median move 0.38 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +11 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 PASS: 28 % of actions have a hit, 0.48 high ticks a second (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS 91991df7 voice b9ecda3c6e39 (showreel-125-darkhalf; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-28T12:46Z, 120 s)
UI CLEAN: PASS (showreel-125-darkhalf; 2026-12-28T12:44Z)
SCRIPT CLEAR: PASS (showreel-125-darkhalf; 2026-12-28T12:44Z)
HERO IDLE: PASS (showreel-125-darkhalf; 2026-12-28T12:45Z)
HERO ACTS: PASS (showreel-125-darkhalf; 2026-12-28T12:45Z)
