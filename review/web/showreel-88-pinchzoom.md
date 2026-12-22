# showreel-88-pinchzoom (web, post Wed 23 Dec 20:00 IST)

## REEL CARD (studio-handover)
IDEA: you pinch a restaurant's menu page to read the tiny prices and it snaps back; the page's viewport tag says user-scalable=no and
  maximum-scale=1. Delete both and the pinch zooms right down to the prices.
CLIENT'S WORDS: 22 Dec 15:29 IST "You can pickup web trial and web for tomorrow" (go after the morning's rework); 22 Dec: the main object must act
  through the whole story (F29).
- New scene (storyboard-first rule 2), kit shell from the 86 rework head: scripts/explainer/88-pinchzoom.html. Board v1 14/20 -> v2 18/20.
- House look web-ink-vermilion (design/house-looks.json; core 9: no look-board wait).
TRIED AND REJECTED: a still in-place fix (client 22 Dec: static); naming which browsers obey the tag (no primary source read).
STEP: scene built, UI CLEAN PASS, HERO ACTS 89 % (no voice yet).
NEXT: voice pack, local draft, critic, BAR, cloud draft, finish render, unhide for Wed 23 Dec 20:00 IST.

## CLIENT
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
OWNER CHAT CALL 2026-12-22: studio decides (design/posting-plan.md 1, client 20 Dec 11:54 IST); no Good asked

## SCOUT
SCOUT (22 Dec): topic = you pinch a menu page to zoom and it snaps back (a fault you did with your own fingers).
FACTS: CONFIRMED MDN meta name=viewport (mdn/content files/en-us/web/html/reference/elements/meta/name/viewport/index.md, read 22 Dec 2026):
  user-scalable "A boolean indicating if the user can zoom the web page"; maximum-scale "Defines the maximum amount to zoom in"; warning:
  "Disabling zooming capabilities by setting user-scalable to a value of no prevents people experiencing low vision conditions from being able to
  read and understand page content."
DO NOT SAY: which browsers obey or ignore the tag (iPhone Safari has let people zoom anyway for years: not claimed, not sourced here).
SCOUT: DONE 22 Dec

SCRIPT: TIMED 22 Dec 50 words, 19.35 s, 2.58 w/s (voice pack 30d39d6b6c29, voice-only run 51036731527, af_heart speeds .85-.9: voice.at 0.3 / 3.35 / 6.35 / 8.95 / 12.35 / 16.75 / 17.95; heard 0.34-19.69 s; lines 2-3 merged into "It just snaps back, still too tiny." for PACE)

## REVIEW (items; evidence from the local draft)
1. Topic: PASS: a fault you did with your own fingers on your own phone (pinch a menu, it snaps back); one fix; real HTML (MDN meta name=viewport)
2. Frame 0: PASS: AUTO SUBJECT FILL: 45% at frame 0; HOOK BUG: first at 0.30 s, second at 1.90 s: ok; the menu mid-pinch, its print pulled in by the two fingers and sliding back; title "You pinched. It won't zoom." from 0.0 s; 3 things in 0-3 s (menu, fingers, title)
3. Safe zone: PASS: AUTO SAFE ZONE: ok; title top 128 css, page card 216-712, captions at y 79.5 %, formula y 720 (23 px bold), send pill y 756
4. No overlap: PASS: AUTO OVERLAP: none; UI CLEAN PASS; the menu print is a picture (img), fingers may sit on it; footer fades out before the code card rises; "Zoom blocked" pill on the menu's bottom edge, clear of the header band
5. Motion: PASS: HERO ACTS 100 % (draft-local): stretch/snap x4, clamp bite, two yanks, strain pulses under the clamp, springs free, zoom 2.4x, pan, keep-frame drift; CALM PLAN PASS
6. Subtitles: PASS: live captions word by word (PL.captions); the formula holds as a fixed line after the captions stop
7. Voice: PASS: AUTO voice fits on the real voice (PACE PASS 2.60 w/s overall, every sentence under 4.1 w/s; ENDING 1.5 s after the last word); script timed (SCRIPT: TIMED line)
8. Sound: PASS: hand cues on every story beat (swish, thud, snaps, pops, shimmer, whoosh, resolve), effect cues +20 ms for N14
9. Payoff: PASS: "Delete both": the two settings strike, fly into the brackets and carry them off; the menu springs free; the pinch zooms it 2.4x and pans to the prices; "340" underlined in mint
10. Facts: PASS: MDN meta name=viewport (mdn/content, read 22 Dec 2026): user-scalable, maximum-scale, the low-vision warning; no browser named
11. Post data: PASS: captions.json showreel-88-pinchzoom, channel web, postOn 2026-12-23 20:00, hidden true until the finish render
12. Review file: PASS: this file, reel card at the top
13. After the render: PENDING
14. Cuts: PASS: AUTO FLOW: cuts 0; one page, still camera; the zoom happens inside the page
15. Dead runs: PASS: AUTO FLOW: dead runs none; the menu acts on every voice line (HERO ACTS); fingers, trace, clamp, strain and threads between
16. Continuity: PASS: AUTO FLOW: continuity 87% (median step 1.0, 0 declared transitions); one page from 0 to the end; the code card rises into the page's own bottom band in place of "Book a table"
17. Strobes: PASS: AUTO FLOW: strobes 0; snaps ease out with a small overshoot
18. Element sound (web): PASS: AUTO ELEMENT SOUND: 57 of 58 animated elements have a cue (98%): ok (no cue: .pt-tok, the typed fix rides the k3 typewriter cue)

## LOCKED
- house look web-ink-vermilion: vermilion only on the block (clamp, settings, tag pill edge); mint only for the fix (client pick B, 19 Dec).
- the code acts: the two settings fly into the clamp and carry it off; the line retypes width=device-width (client 17 Dec).
- the main object acts on every voice line (client 22 Dec, F29).
- text measured as drawn stays 36 px+ at 1080 (the menu print is a picture, readable once zoomed).

STILLS CHECK: APPROVED (day-ahead web build thread, 22 Dec): stills of the local draft on the real voice opened 0.5-20.3 s at full size; title clear of the card, the menu readable as a menu at 0.5 s, fingers on the print, "Zoom blocked" pill on the bottom edge clear of the header (moved after this look), code card rises only after the footer is gone (fixed after this look: 8.13-8.2 s the code text crossed "Book a table"), strikes and tokens leave with the brackets, zoom to the prices with 340 underlined, formula + send pill clear of the card
PREMIUM: animation 8/10 (the menu acts on every line: rubber-band refusals, clamp, strain, spring free, zoom + pan, keep drift), cleanliness 7/10 (UI CLEAN PASS; the zoomed keep frame crops item names at the left edge, real zoom), premium 7/10 (one finished page, in-place fix, keep frame; critic pending)
LOCAL DRAFT: PASS 97ab7747 voice 30d39d6b6c29 (showreel-88-pinchzoom; preflight-all + draft checks at 540x960 30 fps, real voice; 2026-12-22T11:04Z, 143 s)
UI CLEAN: PASS (showreel-88-pinchzoom; 2026-12-22T11:02Z)
SCRIPT CLEAR: PASS (showreel-88-pinchzoom; 2026-12-22T11:02Z)
HERO IDLE: PASS (showreel-88-pinchzoom; 2026-12-22T11:02Z)
HERO ACTS: PASS (showreel-88-pinchzoom; 2026-12-22T11:02Z)

## CRITIC ROUND D1 (22 Dec, local draft 37256807)
Independent critic session (built no part of this reel). Hand-off read: LOCAL DRAFT: PASS 37256807 (no separate GATE line; the local draft line stands in for it).
Watched at 360 px wide twice (sound on, then off), then full-size frames at 0.0/0.5/2.0/5.2/6.0/7.2/9.0/10.4/11.5/13.2/14.0/15.5/17.0/18.5/20.5 s and 30 fps / 8-10 fps strips over 0-3.6, 8.0-8.5, 9.4-12.6, 12.8-15.2 and 15.0-20.8 s; ear.py with words + cues.
CLIENT NOTES: 0 of 0 hold (posting plan: no Good asked)
MOTION FLOOR: MISS (still share 0.18, floor 0.15; 2.42 picture actions a second, floor 2.5; median move 0.33 s ok) -> MOTION 6 at most (grade sheet "Motion floor").
DRAFT REVIEW (critic, 22 Dec): GRADE: STORY 7, LOOK 7, MOTION 6, SOUND 7, CLARITY 7 = 34/50 (sheet 18 Dec; vs its card; weakest: MOTION, 15.6-20.8 s, the keep frame only drifts for 5 s and the floor is missed, fix 1); PREMIUM: animation 6/10, cleanliness 6/10, premium 6/10; REF PATTERNS: 5 of 5 on screen; LOCKED: 3 of 4 hold
- STORY 7: topic, finished frame 0, 5-word title, breath before the turn, formula and send pill all land; but the hook "stretch" is a ~1.5x magnification (card: 1.06-1.07), so at 0.0-0.4 and 1.4-2.2 s the prices are readable while the voice says "it won't zoom" (S4 N), and the fault looks like the payoff.
- LOOK 7: one page, house look held, paper menu with light and shadow; doubled "width=device-width" over the menu centre 13.7-14.5 s (L7 N); the keep frame crops every dish name to fragments ("aneer", "khani", "g") 15.5-20.8 s (L9 N, reads as broken, not as zoom).
- MOTION 6: floor missed; L1-L5 the menu acts on every line (stretch/snap, fault ring, clamp bite, two yanks, spring free, zoom, pan); L6 only a 1 % drift plus two marks 15.6-20.8 s; the two "tries to grow" yanks 9.4-9.6 s and ~11.0 s jump the whole menu to its hook magnification for ~0.2 s and read as a jolt, not a strain.
- SOUND 7: -14.0 LUFS, -2.8 dBTP, no masked key word or last word, 0 effects lost in mono, sync median -8 ms; effects at 9.0 s and 11.1 s sit +3/+4 dB on the voice level; high ticks 0.05/s (N5 warn).
- CLARITY 7: one focus per beat, captions on their words, fix shown working; the formula "Let people pinch. Leave zoom alone." is 22 css (44 px), barely bigger than the send pill under it, so the line meant to be sent is not the biggest thing on the keep frame (C2 N); the 13.2-13.4 s token "user-scalable=no" crosses the clamp and the menu's top edge (C8 N).
- HERO ACTS (normal speed): yes on L1-L5, the menu changes on every line and its acts read as the story (refusal, clamp, release, zoom); L6 the menu does not act (drift only). Retell: "A menu won't zoom because its viewport tag blocks it; delete the two settings and the pinch zooms to the prices."
- LOCKED: house look vermilion/mint: MISS (the page's "Dinner menu · 7 to 11 pm" line turns mint 14.1-~17 s, PR.restyle at A.zoom; mint is only for the fix); code acts + retypes width=device-width: hold; menu acts on every line: hold (keep frame drift only, see fix 1); text 36 px+: hold (marks and send pill 18 css = 36 px, formula 44 px).
- SEEN ONLY FRAME BY FRAME: 8.13-8.17 s FLICKER warn (the tag pill darts across the menu in ~0.3 s; at full speed it reads as a fast travel, not a flash).
FIX (6 items):
1. 15.6-20.8 s: the viewer sees a frozen zoomed crop for 5 s -> make the menu keep acting on L6: a slow pinch-out from 2.4x to ~1.8x so the whole "Butter paneer .... 340" row (name + price) is in view by 17.2 s, then the underline and marks; drop the end hold to ~1.3 s after the last word. Brings still share under 0.15 and actions over 2.5 (re-read the LAB lines). -> Motion designer
2. 0.0-2.4 s: the hook shows the menu zoomed and readable while "it won't zoom" is said -> cap the stretch at ~1.1x (card: 1.06-1.07) and let the finger dots travel well past the stalled print, so the refusal is the gap between fingers and page; the prices stay unreadable until 14.6 s. -> Motion designer
3. 13.7-14.5 s: two copies of "width=device-width" (a pill over the menu centre and the line typing in the card) -> keep one: the card line retypes in place, or the pill flies from the card INTO the menu and the card line stays empty until it returns; never both on screen. -> Motion designer
4. 9.4-9.6 s and ~11.0 s: the menu jumps to hook size for ~0.2 s and snaps back (reads as a jolt) -> keep the yanks at the card's 0.94 -> 1.04/1.06 with a 0.25 s ease up and a visible pull back, so the clamp is seen to stop it. -> Motion designer
5. 17.4-20.8 s: the formula is the same visual weight as the send pill -> formula to 28-30 css (56-60 px at 1080), pill stays 18 css, 12 px more gap between them. -> Art director
6. 14.1-~17 s: "Dinner menu · 7 to 11 pm" turns mint -> leave it #c9c8d6 (LOCKED: mint only for the fix); also hold the flying "user-scalable=no" token 13.2-13.4 s off the clamp's top edge by 8 px. -> Art director
POSTING-PLAN GATE: topic PASS; opening PASS with fix 2 (fault in frame 0, title by 0.0 s, 3 things); nothing broken at phone size FAIL (fix 3 doubled text on the hero, fix 1 cropped names on the answer frame); ending PASS with fix 5 (formula + send pill on the held hero).
CRITIC: NOT READY 34/50
PREFLIGHT-ALL: PASS 97ab7747 (showreel-88-pinchzoom, 44 s)

## LAB lines (2026-12-22, report only: never NOT READY by themselves)
- LAB keyword jump: largest word 80 px at 1080 wide, 3.0x the median word (33 px) - under the rule (180+ px, 4-10x); references median 165 px and 4.8x (OCR word boxes at the key moments, read the strips to confirm)
- LAB still gap: longest stretch with no new action in the picture 1.8 s - OVER the rule (1.5 s); references about 2.3 s; still share 0.23
- LAB ticks: 0.05 high-band ticks a second against 2.49 picture actions a second; 29 % of actions have a hit within 80 ms (the lab does not tell a tick on a small change from any other hit: read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)
- LAB sound timing: median hit offset +13 ms against its frame (sound LATE; rule: on the frame or up to about 20 ms before; references median -41 ms)
- LAB hits over bed: median hit -11.9 dB over the median level - inside the rule (at most about 6 dB) (the mixer's stems; the full mix at the cues reads +5.4 dB, mostly the voice)
- LAB effects against voice: not measured (speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log)
- LAB bed under voice: -12 dB (estimate) - inside the rule (8-14 dB under); references about -12 dB
- LAB ground hue: not measured (no previous reel of the channel to compare (this ground is hue 232 deg, saturation 44 %))
- OWNERCHECK N7 PASS: median move 0.30 s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)
- OWNERCHECK N14 PASS: median hit offset +13 ms, level inside the rule (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)
- OWNERCHECK N5 WARN: 0.05 high ticks a second (rule 0.15 or more) (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)

BUILDER FIXES after D1 (22 Dec, local draft 97ab7747): 1 keep frame pinches out 2.4x -> 1.9x over ul+.3..ul+2.9 until the whole "Butter paneer .... 340" row (and MAINS/DESSERTS) reads, end hold ~1.3 s after "alone"; 2 opening print follows the fingers only to ~1.2x and drags sideways (prices stay small while "won't zoom" is said); the frame stretch stays 1.07; 3 "width=device-width" types into the card only after its token has gone into the menu (one copy at a time); 4 fight yanks inside the print 1.1/1.12 (was 1.3/1.36); 5 formula 23 px bold (send pill 18 px 500; 27 px broke the safe zone); 6 "Dinner menu" brightens to #f4f2ee on the zoom, no mint. Not changed: the flying user-scalable token near the clamp edge at 13.2 s (in motion it leaves with the bracket). HERO ACTS 100 %, FLOW continuity 87 %.

## CRITIC + BAR, fixed draft 97ab7747 (craft thread, 22 Dec 2026 ~16:45 IST)
Watched the real-voice local draft 97ab7747 (one frame a second, all 21, plus 2, 9, 16, 20 s at half size and 0.5 / 9 / 20 s on the bar sheet). D1 fixes are in: the keep frame pinches out until MAINS/DESSERTS and the 340 row read at phone size; the opening pinch drags and snaps back. The menu acts on every line (pinch tries and snaps back, red brackets lock it on "phone to block", the two values strike and leave, the pinch zooms to the prices, "both deleted" lands on the keep frame); the title flips "It won't zoom." to "Now it zooms." in place. Beside 82-signpad and Ref 49: same page-card craft, one hero, one hot colour on the fault, clean end. Phone-speed note only (not blocking): the Kulfi row is half under the viewport card on the keep frame; it reads as more menu below.
BAR: HOLDS vs 82-signpad + ref-49 (reviewer: craft thread "Make every reel element look premium", not the builder, 2026-12-22): picture Y, hierarchy Y, finish Y, start Y, end Y, acts Y; sheet review/web/showreel-88-pinchzoom.bar.jpg
CRITIC: READY (craft thread, 2026-12-22, local draft 97ab7747: HERO ACTS 100 %; D1 34/50 faults fixed)
