# showreel-166-gnomepopup (main web reel no number, post Sat 2 Jan 14:00 IST)

## REEL CARD (studio-handover)
IDEA: a size popup in a shop: the list ends, the finger moves the page behind it, the boots leave and a garden gnome arrives. One line on the popup keeps the page still.
CLIENT'S WORDS: 30 Dec 07:18 IST "But if audit suggests any expectation we will rework web reels, right?"; 29 Dec 10:23 IST "Even if next post needs to be reworked, we do it"
- Scene: scripts/explainer/166-gnomepopup.html; the product photos are pictures from scripts/blender/bootsgnome.py; page, popup, list and thumb are drawn by the scene.
TRIED AND REJECTED: three sizes with empty space under them (nothing to scroll); a story about boots that never named the fix; code over the sizes before the list had stopped.

## LOCKED
- the boots leave and the red hat rises in the first second

## CLIENT
CLIENT NOTES: 0 of 0 hold (no client notes on this reel)
OWNER CHAT CALL 2026-12-27: studio decides (design/posting-plan.md 1); the client approves the finished reel in the app

## SCOUT
SCOUT (31 Dec): MDN overscroll-behavior: contain stops scroll chaining, on scroll containers. The same popup ran in Chromium (touch) and WebKitGTK 2.52 (wheel): without the line the page moved once the list was at its end, with it 0 px.
DO NOT SAY: that it helps when the popup has nothing to scroll, or for a swipe beside the popup (both limits are in the caption).
SCOUT: DONE 30 Dec

## SCRIPT
SCRIPT: TIMED 31 Dec 46 words, 20.1 s, 2.29 w/s (af_heart .9)
SCRIPT: Why does the page move behind your popup? Your list ends, so your finger grabs the page. Close it, and your customer gets a gnome. Here's the fix: overscroll behavior, contain. Now the list stops, and the page stays put. Works on menus, sheets and chats.

## GATE (18 items)
1. Topic: PASS: popups are among our most saved subjects (18-overscroll 44, 13-popup 34 saves per 1,000); a new film and story, not a re-upload
2. Frame 0: PASS: the page is already sliding behind the popup
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: the page leaves twice, the list runs to its end, the popup closes on a gnome, the list stops twice, the page goes on to the gnome in boots
6. Subtitles: PASS: scene captions word by word from line 2, 42 px, in the title's place once it has gone
7. Voice: PASS: AUTO PREFLIGHT voice: fits; af_heart .87
8. Sound: PASS: real recorded sounds, no music
9. Payoff: PASS: the list stops, the boots stay, the code stands under them to the end
10. Facts: PASS: MDN, plus both browser engines on the layout shown
11. Post data: PASS: captions.json showreel-166-gnomepopup, channel web, postOn 2027-01-02 14:00, hidden true until the render; series label only, no number
12. Review file: PASS: this file
13. After the render: PASS: rendered (run 52937489449), 20.9 s, sha256 28f6ba191e5da8bf; every word heard by the listening check; the coordinator looked at one frame a second, nobody has listened to it; promoted to v/showreel-166-gnomepopup.mp4 on 31 Dec
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: one phone and one shop page from 0 to the end
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound (web): PASS: every animated element has a cue (buildCues)

STILLS CHECK: APPROVED (builder, 31 Dec): 18 stills across the reel opened
PREFLIGHT-ALL: PASS a7c98815 (showreel-166-gnomepopup, 28 s)

## LAB lines (2026-12-31, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 74 px at 1080 wide, 1.8x the median word (46 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.29
- LAB ticks: 0.29 high-band ticks a second against 2.12 picture actions a second; 4 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset -83 ms against its frame (sound early by more than 45 ms; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -14.7 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +8.0 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -36 dB (estimate) - more than 14 dB under the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 210 deg, saturation 42 %))
- OWNERCHECK N7 PASS: median move 0.43 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 FAIL: hit offset -83 ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice) (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: only 4 % of picture actions have a hit within 80 ms (rule 20 % or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

LOCAL DRAFT: PASS a7c98815 voice bb8caec01d6d (showreel-166-gnomepopup; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-31T04:46Z, 95 s)
UI CLEAN: FAIL HEAVY 16 of 17 hero UI texts at 700+; RIM #dev edge 18 px at 1080; CUT 3 piece(s) of #dev (div.pr, div.pr) sliced by its edge; CUT 2 piece(s) of #dev (div.pr, div.sz) sliced by its edge; COVERED 2 text(s) of #dev (".popup {
SCRIPT CLEAR: PASS (showreel-166-gnomepopup; 2026-12-31T04:45Z)
HERO IDLE: PASS (showreel-166-gnomepopup; 2026-12-31T04:45Z)
HERO ACTS: FAIL HERO STANDS 13.3-16.8 s
